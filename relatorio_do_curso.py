import pandas as pd

# 1. carregar o arquivo
print("carregando arquivo csv...")
df = pd.read_csv('alunos_escola_cursos_aprendendo_do_inicio_com_daniel.csv')
# print(df)

print("Aprendendo do início com Daniel + UniFECAF")
print(f"Total de alunos: {len(df)}")

print("Resumo de idade:")
print(df['Idade'].describe())

print("-----Distribuição por região-----")
regiao_resumo = df["Regiao"].value_counts()
região_prec = df["Regiao"].value_counts(normalize=True) * 100

df_regiao = pd.DataFrame(
    {"Quantidade": regiao_resumo, "Percentual": região_prec.round(2)})
print(df_regiao)

# Alunos com deficiência
def_resumo = df["Tipo_Deficiencia"].value_counts()
def_perc = df["Tipo_Deficiencia"].value_counts(normalize=True) * 100

print("Distribuição por deficiência")

df_def = pd.DataFrame(
    {"Quantidade": def_resumo, "Percentual (%)": def_perc.round(2)}
)
print(df_def)

# dados relacionados a pessoas que possuem algum tipo de deficiência


df_pcd = df[df["Tipo_Deficiencia"] != "Nenhuma"]

cruzamento_regiao_pcd = pd.crosstab(
    df_pcd["Regiao"], df_pcd["Tipo_Deficiencia"], margins=True
)
print(cruzamento_regiao_pcd)

print("Situação dos ALunos")
aprovados = df[df["Nota_Final"] >= 6.0]
reprovados = df[df["Nota_Final"] < 6.0]

print(f"Alunos aprovados: {len(aprovados)}")
print(f"Alunos reprovados: {len(reprovados)}")
print(f"Total de alunos: {len(aprovados) + len(reprovados)}")

# a linha abaixo exporta os dados para CSV
cruzamento_regiao_pcd.to_csv("arquivo_PCD_por_regiao.csv", sep=";")

print("Arquivo CSV exportado com sucesso!")
