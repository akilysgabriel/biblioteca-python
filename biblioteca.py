import os

opcao = 0
livros = []

# Verifica se o arquivo "livros.txt" existe.
# Se existir, carrega os livros salvos para a lista.
if os.path.exists("livros.txt"):
    with open("livros.txt", "r") as arquivo:
        livros = [linha.strip() for linha in arquivo.readlines()]

def cadastrar_livro():
    nomelivro = input("Digite o nome do livro: ")
    if nomelivro.lower() in (livro.lower() for livro in livros):
        print("Livro já cadastrado.\n")

    else:
        livros.append(nomelivro)

        livros.sort()

        # Salva o livro no arquivo.
        with open("livros.txt", "a") as arquivo:
            arquivo.write(nomelivro + "\n")

        print(f"Livro '{nomelivro}' cadastrado com sucesso!\n")

def listar_livros(lista):
    if len(lista) == 0:
        print("Nenhum livro cadastrado.\n")

    else:
        print("Livros cadastrados:")

        for livro in lista:
            print(f"- {livro}")

        print()

def pesquisar_livro(lista, pesquisa):
    if len(lista) == 0:
        return False
    else:
       

        # Começamos considerando que o livro não foi encontrado.
        encontrado = False

        # Percorre todos os livros procurando o desejado.
        for livro in lista:

            if pesquisa == livro.lower():
                encontrado = True
                break

        # Verifica se o livro foi encontrado.
        if not encontrado:
            print("Livro não encontrado.\n")

    return encontrado

def remover_livro(lista):
    if len(lista) == 0:
            print("Nenhum livro cadastrado para remover.\n")

    else:
        remover = input("Digite o nome do livro que deseja remover: ").lower()

        # Começamos considerando que o livro não foi encontrado.
        encontrado = False

        # Percorre todos os livros procurando o desejado.
        for livro in lista:

            if remover == livro.lower():

                # Remove o livro da lista.
                lista.remove(livro)

                encontrado = True

                print(f"Livro '{livro}' removido com sucesso\n")

                break

        # Verifica se o livro foi encontrado.
        if not encontrado:
            print("Livro não encontrado.\n")

        else:
            # Atualiza o arquivo com a lista após a remoção.
            with open("livros.txt", "w") as arquivo:
                for livro in lista:
                    arquivo.write(livro + "\n")

def sair():
    print("Sair\n")
  
while opcao != 5:

    print("------Bem vindo á Biblioteca!------")
    print("Escolha uma das opções abaixo:")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Pesquisar Livro")
    print("4 - Remover Livro")
    print("5 - Sair")

    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        cadastrar_livro()

    elif opcao == 2:
        listar_livros(livros)

    elif opcao == 3:
        pesquisa = input("Digite o nome do livro que deseja pesquisar: ").lower()
        resultado = pesquisar_livro(livros, pesquisa)

        if resultado:
            print("O livro existe na biblioteca.\n")
        else:
            print("O livro não existe na biblioteca.\n")

    elif opcao == 4:
        remover_livro(livros)

    elif opcao == 5:
        sair()