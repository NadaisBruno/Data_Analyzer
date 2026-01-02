import json
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.title("Data Analyser")
st.write("Carregue um CSV e escolha uma coluna.")

# ------------- Upload do ficheiro -----------------------------
uploaded_file = st.file_uploader("Escolher o ficheiro CSV", type=["csv"])
if uploaded_file is not None:
    st.success("Ficheiro carregado com sucesso")

    # --------------------bloco 1 --------------------------------

    # criar um dataframe Pandas
    df = pd.read_csv(uploaded_file, sep=None, engine="python")

    # lista com os nomes das colunas do CSV, por exemplo, data, produto, preco, etc
    colunas = list(df.columns)


    # o utilizador escolhe a coluna que deseja com st.selectbox
    coluna_escolhida = st.selectbox("Escolha uma coluna", colunas)

    # --------------------bloco2---------------------------------
    st.divider()
    # mensagem de confirmacao com o nome da coluna escolhida
    st.header("Análise da Coluna")
    st.write("Coluna selecionada", coluna_escolhida)
    # Mostrar tabela // o utilizador poder escolher o número de linhas que quer ver do dataframe com st.slider// value=5 significa que o default é 5
    input_utilizador_com_slider = st.slider("Numero de linhas a mostrar", min_value=2, max_value=20, value=5)
    tabela = df.head(input_utilizador_com_slider)  # mostramos as primeiras 5 linhas
    st.dataframe(tabela, width="stretch")  # criamos uma tabela interativa st.dataframe

    # ------------------bloco 3-------------------------------------------------
    st.divider()
    st.subheader("Informações Gerais")
    # aqui contamos quantos valores validos estao na coluna escolhida pelo utilizador(quantos dados utilizaveis tenho)
    total_valores_validos_coluna = int(df[coluna_escolhida].count())
    st.metric(label="Valores validos", value=int(total_valores_validos_coluna))
    # calcular as percentagens do total de valores validos
    percentagem_valores_validos = (total_valores_validos_coluna / len(df) * 100)
    st.metric(label="Percentagem de valores válidos", value=f"{percentagem_valores_validos:.2f}%")

    # aqui calculamos quantos valores vazios estao na coluna escolhida pelo utilizador
    valores_vazios_na_coluna = int(df[coluna_escolhida].isna().sum())
    percentagem_valores_vazios = valores_vazios_na_coluna / len(df) * 100
    st.metric(label="Valores vazios", value=int(valores_vazios_na_coluna))
    if percentagem_valores_vazios == 0:
        st.success("Sem valores em falta")
    elif percentagem_valores_vazios <= 20:
        st.info(f"Alguns valores estão em falta {percentagem_valores_vazios:.1f}%")
    else:
        st.warning(f"Muitos valores estão em falta {percentagem_valores_vazios:.1f}%")

    # Tenho agora um mini Data Profiler, porque para qualquer CSV:
    # escolhe a coluna, vê o tipo, vê quantos dados são utilizáveis, vê quantos dados estão em falta
    # Isto é literalmente a primeira fase de qualquer análise de dados real.

    # Proximo passo logico e saber quantos valores unicos existem porque:
    # - ajuda a detetar erros
    # - ajuda a perceber categorias
    # - é essencial para gráficos depois

    # Calcular valores unicos que estao na coluna escolhida pelo utilizador
    valores_unicos_na_coluna = int(df[coluna_escolhida].nunique())
    st.metric(label="Valores unicos", value=int(valores_unicos_na_coluna))

    # criamos a lógica para calcular a data em que o resumo do ficheiro foi criado
    formato = "%d-%m-%Y"
    data_analise_ficheiro = datetime.now().strftime(formato)

    # criar o dicionario // todos os valores do resumo tem de ser convertidos para python(int, float, str) para garantir compatibilidade com json.dumps
    resumo = {
        "nome do ficheiro": str(uploaded_file.name),
        "data do ficheiro": str(data_analise_ficheiro),
        "coluna escolhida": str(coluna_escolhida),
        "valores validos": int(total_valores_validos_coluna),
        "valores vazios": int(valores_vazios_na_coluna),
        "valores unicos": int(valores_unicos_na_coluna),
    }

    # Se a coluna escolhida pelo utilizador for numerica mostra as estatisticas
    # Calcular estatisticas(media, minimo, maximo)
    if pd.api.types.is_numeric_dtype(df[coluna_escolhida]):  # esta coluna contem numeros que podem ser analisados matematicamente
        st.markdown(f"Tipo de coluna: numérica ({df[coluna_escolhida].dtype})")  # dtype le o tipo real do Pandas(int64,float64,object,texto)
        st.subheader("Análise numérica")
        media = round(df[coluna_escolhida].mean(), 2)
        # adicionamos esta metrica ao resumo
        resumo["media"] = float(media)

        maximo = round(df[coluna_escolhida].max(), 2)
        resumo["maximo"] = float(maximo)

        minimo = round(df[coluna_escolhida].min(), 2)
        resumo["minimo"] = float(minimo)

        # criar uma tabela bonita para média, maximo e minimo com st.columns
        col_media, col_max, col_min = st.columns(3, gap="small", vertical_alignment="center", border=True)

        with col_media:
            st.header("Média")
            st.metric(label="", value=f"{media:.2f}")

        with col_max:
            st.header("Máximo")
            st.metric(label="", value=f"{maximo:.2f}")

        with col_min:
            st.header("Mínimo")
            st.metric(label="", value=f"{minimo:.2f}")

        # criamos o grafico com o plotly
        fig = px.histogram(df, x=coluna_escolhida, title=f"Distribuição da coluna: {coluna_escolhida}")
        # mostramos no streamlit com este comando especifico para o plotly
        st.plotly_chart(fig, width="stretch")


    # se a coluna escolhida pelo utilizador for de datas
    elif pd.api.types.is_datetime64_dtype(df[coluna_escolhida]):
        st.markdown(f"Tipo de coluna: data ({df[coluna_escolhida].dtype})")
        st.subheader("Análise Temporal")
        data_minima = df[coluna_escolhida].min()
        st.write("Data mínima", data_minima)

        data_maxima = df[coluna_escolhida].max()
        st.write("Data máxima", data_maxima)

    else:  # senao for numerica...
        # Calcular os valores mais frequentes da coluna escolhida
        # Permite perceber quais sao os valores mais comuns e detetar erros nos dados
        # value_counts() conta quantas vezes cada valor aparece
        # head(5) seleciona os 5 mais comuns
        valores_mais_frequentes = df[coluna_escolhida].value_counts().head(5)
        st.markdown(f"Tipo de coluna: Texto ({df[coluna_escolhida].dtype})")
        st.subheader("Distribuição de valores")
        st.write("Valores mais frequentes", valores_mais_frequentes)
        st.bar_chart(valores_mais_frequentes)  # aqui faz sentido colocar um

    # -----------------bloco 4(so para entender onde devo separar a ui para ficar mais intuitiva para o utilizador)-------------------------------------------
    st.divider()
    st.subheader("Resumo da Análise")
    st.write("Nome do ficheiro: ", uploaded_file.name)
    st.write("Coluna Escolhida: ", coluna_escolhida)
    st.write("Valores validos", total_valores_validos_coluna)
    st.write("Valores vazios", valores_vazios_na_coluna)
    st.write("Valores únicos", valores_unicos_na_coluna)
    st.json(resumo)

    # convertemos o resumo(dicionario) para json
    # ensure_ascii=false permite texto legivel(ç)//indent=2 adiciona espacos e quebras de linha
    json_resumo = json.dumps(resumo, ensure_ascii=False, indent=2)
    # label=o que o utilizador ve // data=conteudo do resumo // file_name= nome + extensao // mime=tipo de ficheiro // json descreve dados logo é application
    st.download_button(label="Download Json", data=json_resumo, file_name="resumo.json", mime="application/json")
    # Nota Importante: nao usamos o with open(...) porque estou a trabalhar com um aplicacao web(streamlit)
    # o st.download_button envia os dados da memória para o browser - é o browser que cria o ficheiro JSON

    # convertemos o resumo para CSV
    df_resumo = pd.DataFrame([resumo])
    csv_resumo = df_resumo.to_csv(index=False)  # index=false para evitar aparecer uma coluna extra com o nome index(por exemplo: index,media,minimo,maximo)
    # mime="text/csv" porque CSV é texto puro
    st.download_button(label="Download CSV", data=csv_resumo, file_name="resumo.csv", mime="text/csv")
