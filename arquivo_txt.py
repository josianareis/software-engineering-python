
nome = input("Digite o nome do professor:")
matéria = input("Digite a matéria a ser lecionada:")


# EXPORTANDO ARQUIVO .TXT
with open('arquivo_exportado_de_texto.txt', 'a') as arquivo:
   # arquivo.write('Hoje é nossa segunda aula de Python!\n')
    arquivo.write(f"Professor: {nome} | Matéria: {matéria}\n")

print("Arquivo atualizado com sucesso!")
