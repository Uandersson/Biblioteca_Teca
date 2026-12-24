from app.Cadastro_Livro.Cadastro_livro import *
from app.Cadastro_Usuario.Cadastro_usuario import *
from app.Biblioteca.Biblioteca import *
from time import sleep

biblioteca = Biblioteca()
cadUsuario = Usuario()


def main():
    while True:
        print("=" * 30)
        print("1 - Cadastro Livro")
        print("2 - Biblioteca")
        print("3 - Cadastro Usuario")
        print("4 - Emprestimo")
        print("5 - Sair")
        print("=" * 30)

        Escolha = input("\nEscolha uma opção: ")
        sleep(0.5)
        if Escolha == "5":
            break

        if Escolha == "1":

            while True:
                print("\n==========CADASTRO DE LIVRO==========")
                print("1 - Cadastrar um Livro: ")
                print("2 - Informações do Livro: ")
                print("3 - Disponibilidade do Livro: ")
                print("4 - Sair: ")

                op_interna = input("\nEscolha uma opção: ")

                if op_interna == "1":
                    print("\n==========CADASTRAR==========\n")
                    Titulo = input("Digite o Titulo: ")
                    Autor = input("Digite o Autor: ")
                    Ano = input("Digite o Ano: ")
                    Pg = input("Digite as Páginas: ")

                    livro = Livro(Titulo, Autor, Ano, Pg)

                    biblioteca.cadastrar_livro(livro)

                    print("\n=====================================\n")

                elif op_interna == "2":
                    for item in biblioteca.livros:
                        print(item.titulo, "-", item.autor)

                elif op_interna == "3":
                    livro.consul_disponi()

                else:
                    break

        elif Escolha == "2":
            print("==Você acessou a biblioteca==")
            while True:
                print("==========BIBLIOTECA==========")
                print("1 - Listar Livros: ")
                print("2 - Buscar Livros: ")
                print("3 -Sair: ")

                op_interna = input("\nEscolha uma opção: ")
                sleep(0.5)

                if op_interna == "1":
                    biblioteca.listar_livros()

                elif op_interna == "2":
                    biblioteca.buscar_livros()

                else:
                    break

        elif Escolha == "3":

            while True:
                print("==========CADASTRO DE USUÁRIO==========")
                print("1 = Cadastrar Usuário: ")
                print("2 = Informação do Usuário: ")
                print("3 = Consultar Empréstimos: ")
                print("4 = Sair: ")

                op_interna = input("Escolha sua opção: ")

                if op_interna == "1":
                    print("\n==========CADASTRAR==========\n")
                    Nome = input("Digite seu nome: ")
                    Idade = input("Digite sua idade: ")
                    Email = input("Digite seu e-mail: ")
                    Telefone = input("Digite seu telefone: ")
                    Endereco = input("Digite seu endereço: ")

                    user = Usuario(Nome, Idade, Email, Telefone, Endereco)

                    biblioteca.cadastrar_usuario(user)

                    print("\n=====================================\n")

                elif op_interna == "2":
                    cadUsuario.informacao_usuario()


                elif op_interna == "3":
                    cadUsuario.consultar_emprestimo()

                else:
                    break


if __name__ == "__main__":
    main()
