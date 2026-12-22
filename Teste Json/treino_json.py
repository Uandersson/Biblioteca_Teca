import json

livro = {
    "Autor":"Fred jeison",
    "Titulo":"Diario de um Banana",
    "Paginas":"220"
    }

livro_json = json.dumps(livro)

livros_dict = json.loads(livro_json)

print (type(livros_dict))
print (type(livro_json))
print (type(livro))

#with open("livro.json", "w", encoding="utf-8") as arquivo:
    #json.dump(livro, arquivo, indent=4)



with open("livro.json", "r", encoding="utf-8") as arquivo:
    teste = json.load(arquivo)
    print("Tipo do livro_json:", type(teste))