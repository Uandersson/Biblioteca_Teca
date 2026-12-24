from app.Cadastro_Livro.Cadastro_livro import *
from app.Cadastro_Usuario.Cadastro_usuario import *
import json

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []
        self.emprestimos = []
        self.proximo_ID = 1
        self.proximo_ID_user = 1
        self.carregar_livro()
        self.carregar_user()


    def cadastrar_livro(self, livro):
        livro.id = self.proximo_ID
        self.livros.append(livro)
        self.proximo_ID += 1
        self.salvar_livro() 


    def cadastrar_usuario(self, usuario):
        usuario.id = self.proximo_ID_user
        self.usuarios.append(usuario)
        self.proximo_ID_user += 1
        self.salvar_user() 


    def carregar_livro(self):
        try:    
            with open("biblioteca.json", "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
            for item in dados:
                livro = Livro(item["Titulo"], item["Autor"], item["Ano"], item["Paginas"], item["Id"])
                self.livros.append(livro)
            self.proximo_ID = len(self.livros) + 1
        except FileNotFoundError:
            pass


    def carregar_user(self):
        try:
            with open("usuarios.json", "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
            for i in dados:
                usuario = Usuario(i["Nome"], i["Idade"], i["E-mail"], i["Telefone"], i["Endereco"], i["Id"])
                self.usuarios.append(usuario)
            self.proximo_ID_user = len(self.usuarios) + 1
        except FileNotFoundError:
            pass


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


    def salvar_user(self):
        user_dict = []
        for i in self.usuarios:
            user_dict.append(i.user_dict())
        with open("usuarios.json", "w", encoding="utf-8") as arquivo:
            json.dump(user_dict, arquivo, indent=4)
