 # 1. Abrir o arquivo de nomes.txt
with open("nomes.txt", "r", encoding="utf-8") as arquivo_nomes:

#2. Ler o documento 

    nomes = arquivo_nomes.readlines()
#3. percorrer arquivo

with open("nomes_padronizados.txt", "w", encoding="utf-8") as arquivo_saida:
    for nome in nomes:
        #4. Escrever a linha com nome convertido
        #STRIP -> remove os espaços em branco no início e no final da string
        #TITLE -> converte a primeira letra de cada palavra para maiúscula e as demais
        #UPPER -> converte todas as letras para maiúscula
       arquivo_saida.write(nome.strip().upper() + "\n")

       print("Arquivo Criado com sucesso!")