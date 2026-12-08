"""Extrai 1.000 registros reais do CSV nacional do ENEM 2023, sem alterar as linhas."""
import csv
import hashlib
import json
import random
import sys
import zipfile
from pathlib import Path

N = 1000
SEED = 42
URL = 'https://download.inep.gov.br/microdados/microdados_enem_2023.zip'
ROOT = Path(__file__).resolve().parent


def amostrar(stream):
    rng = random.Random(SEED)
    header = stream.readline()
    campos = header.decode('latin1').strip().split(';')
    if not {'NU_ANO', 'NU_NOTA_MT', 'TP_ESCOLA', 'Q006'}.issubset(campos):
        raise ValueError('Arquivo incompatível com o CSV principal do ENEM.')
    amostra = []
    total = 0
    # Reservoir sampling: cada registro tem igual probabilidade de seleção.
    for linha in stream:
        if not linha.strip():
            continue
        total += 1
        if total <= N:
            amostra.append((total, linha))
        else:
            j = rng.randrange(total)
            if j < N:
                amostra[j] = (total, linha)
    if total < N:
        raise ValueError('A fonte possui menos de 1.000 registros.')
    dados = header + b''.join(linha for _, linha in sorted(amostra))
    # Verifica a integridade estrutural e a edição antes de salvar.
    registros = list(csv.DictReader(dados.decode('latin1').splitlines(), delimiter=';'))
    if len(registros) != N or any(r.get('NU_ANO') != '2023' or None in r or None in r.values() for r in registros):
        raise ValueError('A validação da amostra falhou; confira o arquivo de origem.')
    return dados, total


def main():
    if len(sys.argv) > 2:
        raise SystemExit('Uso: python extrair_amostra_enem.py [arquivo ZIP ou CSV]')
    fonte = Path(sys.argv[1]) if len(sys.argv) == 2 else ROOT / 'microdados_enem_2023.zip'
    if not fonte.is_file():
        raise SystemExit(f'Arquivo não encontrado: {fonte}\nColoque o ZIP oficial na pasta do script ou informe seu caminho.')
    print('Lendo os registros e sorteando 1.000 linhas...')
    if zipfile.is_zipfile(fonte):
        with zipfile.ZipFile(fonte) as z:
            nomes = [n for n in z.namelist() if n.rsplit('/', 1)[-1].upper() == 'MICRODADOS_ENEM_2023.CSV']
            if len(nomes) != 1:
                raise ValueError('CSV principal não encontrado no ZIP.')
            with z.open(nomes[0]) as stream:
                dados, total = amostrar(stream)
    else:
        with fonte.open('rb') as stream:
            dados, total = amostrar(stream)
    saida = ROOT / 'enem_1000_original.csv'
    saida.write_bytes(dados)
    meta = {'fonte': URL, 'edicao': 2023, 'arquivo_origem': fonte.name, 'registros_fonte': total,
            'registros_amostra': N, 'semente': SEED, 'metodo': 'reservoir sampling uniforme sem reposicao; linhas preservadas',
            'sha256_amostra': hashlib.sha256(dados).hexdigest()}
    (ROOT / 'proveniencia_enem.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Concluído: {saida} ({N} registros de {total:,})')
    print('Envie o CSV e o arquivo proveniencia_enem.json.')

if __name__ == '__main__':
    main()
