# Desafio 02 | ENEM 2023: desempenho e desigualdades educacionais

Análise exploratória de uma amostra nacional de 1.000 inscrições reais do ENEM 2023, desenvolvida em Python para a Trilha de Ciência de Dados.

## Integrantes

> Flávio Henrique Lima Carneiro dos Santos e Giovanna Nunes Beserra.

## Objetivo e contexto

Investigar associações entre desempenho nas provas objetivas e condições socioeconômicas e educacionais. O estudo pode apoiar gestores educacionais na formulação de diagnósticos sobre desigualdades de aprendizagem, sem atribuir causalidade às diferenças observadas.

## Dados

- Fonte: [INEP — Microdados do ENEM](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem), [ZIP de 2023](https://download.inep.gov.br/microdados/microdados_enem_2023.zip).
- Amostra aleatória uniforme sem reposição: 1.000 de 3.933.955 registros, semente 42, algoritmo reservoir sampling.
- Base original: 1.000 linhas e 76 colunas, preservadas byte a byte conforme arquivo recebido; não é o CSV nacional integral. Hash SHA-256 verificado contra `dados/proveniencia_enem.json`.
- 0 duplicatas; 677 participantes com presença e notas nas quatro provas objetivas; 323 fora das análises de desempenho. A base original mantém todas as inscrições.
- Indicador de desempenho: média aritmética das quatro provas objetivas, com pesos iguais e sem redação. Não é uma nota final oficial do ENEM.
- Códigos interpretados conforme o dicionário do ENEM 2023, incluído no ZIP oficial. O notebook contém um dicionário resumido das variáveis utilizadas.

## Perguntas e principais resultados

| Pergunta | Resultado |
|---|---|
| 1. Como a renda familiar se relaciona com as notas? | A média cresceu entre as cinco faixas agrupadas: 480,12 pontos até R$ 1.320 e 593,46 acima de R$ 10.560, diferença de 113,34 pontos. |
| 2. Qual área apresenta maior e menor média? | Matemática: 535,22; Natureza: 498,21. Matemática também teve maior desvio-padrão (128,14). |
| 3. Como a escolaridade dos responsáveis se relaciona com as notas? | Pai/responsável com superior completo ou mais: 565,04, contra 493,90 abaixo do médio completo. Mãe/responsável: 562,89 contra 489,70. |
| 4. Como o desempenho varia com acesso domiciliar à internet? | Com acesso: 524,51 (n=617); sem acesso: 467,85 (n=60). Diferença de 56,67 pontos, calculada antes do arredondamento. |
| 5. Há diferença de média entre concluintes de escolas públicas e privadas? | Pública: 499,73 (n=207); privada: 582,12 (n=58). Diferença de 82,39 pontos; teste t de Welch com p = 4,265266 × 10⁻¹². |

![Desempenho por faixa de renda](imagens/01_renda.png)

## Teste de hipótese

- H0: médias do indicador iguais entre os dois grupos de concluintes presentes em 2023.
- H1: médias diferentes (teste bilateral).
- Nível de significância: 5%.
- Welch: t = 7,9933; graus de liberdade = 89,79; p = 4,265266 × 10⁻¹².
- IC de 95% para privada menos pública: [61,91; 102,86] pontos; d de Cohen = 1,203.
- Decisão: rejeitar H0, sob as premissas do teste. A diferença é estatisticamente significativa, mas não demonstra que o tipo de escola causa maior nota.

![Comparação entre escolas](imagens/06_escolas.png)

A composição de renda difere substancialmente entre os grupos: até R$ 2.640 mensais encontram-se 74,9% dos participantes da escola pública e 15,5% dos da privada, no recorte escolar. Isso reforça a necessidade de considerar fatores de confusão.

## Estrutura do repositório

```text
.
├── dados/
│   ├── enem_1000_original.csv
│   ├── enem_tratado.csv
│   └── proveniencia_enem.json
├── imagens/                     # 8 gráficos PNG
├── desafio02_enem.ipynb         # Notebook executado, código e resultados
├── extrair_amostra_enem.py      # Amostragem reproduzível a partir do ZIP oficial
├── requirements.txt
├── .gitignore
└── README.md


## Limitações e reflexão

A amostra representa inscrições selecionadas, não apenas participantes presentes. A análise de notas usa casos completos, o que pode introduzir viés de seleção. O teste escolar usa apenas 265 concluintes com quatro provas completas e tipo de escola declarado; a inferência pressupõe independência, embora participantes possam compartilhar escolas. A renda e outros fatores de contexto não foram controlados causalmente. O estudo não mede a dificuldade das áreas, não avalia escolas individualmente e não generaliza causalmente seus resultados. Python facilitou a auditoria das 76 colunas, os agrupamentos, a estatística descritiva, a visualização e o teste de hipótese em um fluxo reproduzível.

