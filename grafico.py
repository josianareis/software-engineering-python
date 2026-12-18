
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# configurando o estilo do gráfico
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle(
    "Aprendendo do início com Daniel & Fecaf",
    fontsize=18,
    fontweight="bold"
)

# a linha abaixo faz a leitura do arquivo
df = pd.read_csv('alunos_escola_cursos_aprendendo_do_inicio_com_daniel.csv')

# aqui começo criando um gráfico de pizza
modalidade_counts = df['Modalidade'].value_counts()
axes[0, 0].pie(
    modalidade_counts,
    labels=modalidade_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#000080", "#00ffff", "#DC143C"],
    textprops={"fontsize": 11}

)
axes[0, 0].set_title(
    "Distribuição por modalidade (Grafico de Pizza)",
    fontsize=14,
    fontweight="bold"
)

# grafico de barras (Top 10 estados)
top_10_estados = df["Estado"].value_counts().head(10).sort_values()
axes[0, 1].barh(top_10_estados.index, top_10_estados.values, color="#191970")
axes[0, 1].set_title(
    "Top 10 Estados (Grafico de barras)",
    fontsize=14,
    fontweight="bold"
)

# grafico de colunas - alunos por região
regiao_counts = df["Regiao"].value_counts()
axes[1, 0].bar(regiao_counts.index, regiao_counts.values, color="#b22222")
axes[1, 0].set_title(
    "Alunos por Região (Gráfico de Colunas)",
    fontsize=14,
    fontweight="bold"
)

axes[1, 0].set_xlabel("Região")
axes[1, 0].set_ylabel("Quantidade de Alunos")

for reg in axes[1, 0].patches:
    axes[1, 0].annotate(
        f"{int(reg.get_height()):,}".replace(",", "."),
        (reg.get_x() + reg.get_width() / 2.0, reg.get_height()),
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold"
    )


# abaixo é a representação do gráfico
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
nome_arquivo = 'dashboard_curso.png'
plt.savefig(nome_arquivo, dpi=300)
print("Grafico gerado com sucesso!")
plt.show()


# formatando a saída das informações do gráfico de barras
axes[0, 1].set_xlabel("Quantidade de Alunos")
for index, value in enumerate(top_10_estados.values):
    axes[0, 1].text(
        value - 1500,
        index,
        f"{value:,}".replace(",", "."),
        va="center",
        color="white",
        fontweight="bold",
        fontsize=9,

    )
