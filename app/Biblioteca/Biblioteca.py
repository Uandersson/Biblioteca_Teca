from app.Cadastro_Livro.Cadastro_livro import *
import json

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []
        self.emprestimos = []
        self.proximo_ID = 1
        self.salvar_livro()

    def cadastrar_livro(self, livro):
        livro.id = self.proximo_ID
        self.livros.append(livro)
        self.proximo_ID += 1

    def carregar_livro(self):
        with open("biblioteca.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        for d in dados:
            livro = Livro(d["Titulo"])

    def listar_livros(self):
        for livro in self.livros:
            livro.informacao_livro()

    def buscar_livros(self):
        for item in self.livros:
            print(item.id, "=", item.titulo, "-" ,item.autor)

    def salvar_livro(self):
        livro_dict = []

        for i in self.livros:
            livro_dict.append(i.vira_dict())
        with open("biblioteca.json", "w", encoding="utf-8") as arquivo:
            json.dump(livro_dict, arquivo, indent=4)
