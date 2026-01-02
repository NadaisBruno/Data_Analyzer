# DATA ANALYZER

Aplicação desenvolvida em Python para análise exploratória de ficheiros CSV,
no qual o utilizador escolhe uma coluna onde obtém informações estatísticas e visuais sobre os dados dessa coluna 

## Funcionalidades

    - Upload do CSV e escolha da coluna a analisar
    - Analisa a quantidade de valores validos com a respetiva percentagem
    - Calculo da quantidade de valores vazios com a respetiva percentagem com
      avisos ao utilizador quando os valores em falta são elevados
    - Calculo da quantidade de valores únicos
    - Analise consoante o tipo de dados da coluna(numerica, texto ou datas)
    - Calculo da média, máximo e mínimo
    - Visualização de graficos adequados ao tipo de dados
    - Exportação do resumo de analise em formatos CSV e JSON

## O que aprendi 
    - Leitura e análise de ficheiros CSV com Pandas
    - Criação de interfaces interativas com Streamlit
    - Exportação de dados em formato JSON e CSV
    - Comunicar de forma clara os resultados ao utilizador
    - Distinção entre tipo lógico de uma coluna(numérica,texto,data) e o 'dtype' real utizado
      pelo Pandas e usar essa distinção na análise e visualização dos dados

## Tecnologias Utilizadas
    - Python >+ 3.10
    - Pandas
    - Streamlit
    - Plotly