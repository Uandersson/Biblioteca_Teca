from app.Cadastro_Livro.Cadastro_livro import Livro

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []
        self.emprestimos = []
        self.proximo_ID = 1

    def cadastrar_livro(self, livro):
        livro.id = self.proximo_ID
        self.livros.append(livro)
        self.proximo_ID += 1

    def listar_livros(self):
        for livro in self.livros:
            livro.informacao_livro()

    def buscar_livros(self):
        for item in self.livros:
            print(item.id, "-", item.titulo)
