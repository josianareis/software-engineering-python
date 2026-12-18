import pandas as pd

import os  # Verifica as informações do sistema operacional

NOME_ARQUIVO = 'relatorio_funcionarios.xlsx'
NOME_PLANILHA = 'Funcionarios'

# 1. Dados que vão ser exportados (Novos Dados)
novos_funcionarios = [
    {"ID": 1005, "Nome": "Ana Silva", "Departamento": "Vendas", "Salário": 4200.00},
    {"ID": 1006, "Nome": "Carlos Souza",
        "Departamento": "Marketing", "Salário": 4500.00},
    {"ID": 1007, "Nome": "Mariana Costa",
        "Departamento": "Recursos Humanos", "Salário": 4800.00},
    {"ID": 1008, "Nome": "Roberto Lima", "Departamento": "TI", "Salário": 5200.00}
]

# 2. convertendo os dados em estrutura de tabela (DataFrame)
df_novos = pd.DataFrame(novos_funcionarios)

# 3. Verificar se a planilha já existe, se existir, ler os dados existentes e adicionar os novos dados
if os.path.exists(NOME_ARQUIVO):
    # Leitura do arquivo existente
    df_existentes = pd.read_excel(NOME_ARQUIVO, sheet_name=NOME_PLANILHA)

# concatenar (unir/juntar) os dados existentes com os novos dados
    df_final = pd.concat([df_existentes, df_novos], ignore_index=True)
    print("Planilha localizada e atualizada com sucesso!")

else:
    # Caso seja a primeira execução a planilha será criada
    df_final = df_novos

    print("Planilha criada com sucesso!")

# 3. Exportar os dados para o Excel
df_final.to_excel(NOME_ARQUIVO, sheet_name=NOME_PLANILHA, index=False)


print(f"Total de registros: {len(df_final)}")
