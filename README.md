# Software Engineering com Python

Projeto acadêmico de análise de dados, geração de relatórios e visualização com Python. Os dados usados nas atividades são fictícios.

## O que cada script faz

| Script                   | Função                                                                                                                             |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------- |
| `relatorio_do_curso.py`  | Analisa o CSV de alunos, apresenta estatísticas de idade, região e aprovação e exporta um resumo por região e tipo de deficiência. |
| `grafico.py`             | Gera um painel com gráficos de alunos por modalidade, estado e região.                                                             |
| `exportar_para_excel.py` | Cria ou atualiza a planilha `relatorio_funcionarios.xlsx` com registros fictícios.                                                 |
| `arquivo_txt.py`         | Solicita o nome do professor e a matéria e acrescenta o registro a um arquivo de texto.                                            |

## Como executar

Com o Python 3 instalado, abra o terminal na pasta do projeto e instale as bibliotecas:

```powershell
python -m pip install pandas openpyxl matplotlib seaborn
```

Execute o script que deseja testar. Para gerar o painel, por exemplo:

```powershell
python grafico.py
```

Os scripts de análise e visualização leem o CSV de alunos que está na mesma pasta. O script de Excel acrescenta registros à planilha a cada execução.

## Exemplo de dashboard

![Dashboard com a distribuição de alunos por modalidade, estado e região](dashboard_curso.png)
