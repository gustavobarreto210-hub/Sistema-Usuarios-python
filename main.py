from crud import (
    cadastrar,
    listar,
    buscar,
    atualizar,
    deletar,
)

def exibir_menu():

    print("------- Sistema de Cadastro de Pessoas -------")
    print("- 1. Cadastrar pessoa                        -")
    print("- 2. Listar pessoas                          -")
    print("- 3. Buscar pessoa pelo nome                 -")
    print("- 4. Atualizar pessoa                        -")
    print("- 5. Deletar pessoa                          -")
    print("- 6. Sair                                    -")
    print("----------------------------------------------")


while True:

    exibir_menu()

    escolha = input("Escolha uma opção: ").strip()

    match escolha:

        case "1":
            cadastrar()

        case "2":
            listar()

        case "3":
            buscar()

        case "4":
            atualizar()

        case "5":
            deletar()

        case "6":
            print("Saindo do sistema...")
            break

        case _:
            print("Opção inválida. Tente novamente.")