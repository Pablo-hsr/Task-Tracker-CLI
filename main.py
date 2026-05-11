import os

def addTarefas():
    with open("tarefas.txt", "a") as f:
        f.write(input("qual tarefa deseja colocar na lista? ") + "\n")
        if f == "/exit".upper():
            return False

def listTarefa():
    with open("tarefas.txt", "r") as f:
        linhas = f.readlines()
        for i, linha in enumerate(linhas):
            print(f"{i + 1}. {linha.strip()}")

def removeTarefa():
    listTarefa()
    id = int(input('digite o ID para remover da lista: '))
    with open("tarefas.txt", "r") as f:
        linhas = f.readlines()
        if id <= len(linhas):
            linhas.pop(id - 1)
    with open("tarefas.txt", "w") as f:
        f.writelines(linhas)

while True:

    try:
        escolha = int(input("""---escolha um ID do Menu---                    

        1 - Adicionar tarefas
        2 - Ver a lista de tarefas
        3 - Remover tarefas da lista
        4 - Sair do Menu
        """))

        match escolha:
            case 1:
                addTarefas()
            case 2:
                listTarefa()
            case 3:
                removeTarefa()
            case 4:
                break
            case _:
                print("valor inexistente, tente novamente")
    except ValueError:
        print("valor incorreto, por favor digite um numero entre 1 a 4")
        
