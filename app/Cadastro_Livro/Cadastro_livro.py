class Livro:
    def __init__(self, titulo, autor, ano, pg, ide=None):
        self.id = ide
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.paginas = pg
        self.disponibilidade = True

    # O "bool" ele serve para avisar que este método vai devolver um valor booleano (True ou False)
    def consul_disponi(self) -> bool:
        return self.disponibilidade

    def informacao_livro(self):
        print("\n===========DADOS DOS LIVROS===========")
        print(f"Id : {self.id}")
        print(f"Titulo : {self.titulo}")
        print(f"Autor : {self.autor}")
        print(f"Ano : {self.ano}")
        print(f"Páginas : {self.paginas}")
        print(f"Disponibilidade : {self.disponibilidade}")
        print("\n=====================================\n")

    def vira_dict(self):
        return {
            "Id":self.id,
            "Titulo":self.titulo,
            "Autor":self.autor,
            "Ano":self.ano,
            "Paginas":self.paginas,
            "Disponibilidade":self.disponibilidade
        }
