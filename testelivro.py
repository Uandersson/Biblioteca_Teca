from app.Cadastro_Livro.Cadastro_livro import *
from app.Biblioteca.Biblioteca import *

firt_tentactive = Livro("fddedddd","fdd","fdd","fdd","fdd")
firt2_tentactive = Livro("fdddddddd","fdd","fdd","fdd","fdd")



bib = Biblioteca()

bib.cadastrar_livro(firt_tentactive)
bib.cadastrar_livro(firt2_tentactive)

bib.salvar_livro()