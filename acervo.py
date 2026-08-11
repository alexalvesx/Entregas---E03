# o acervo e uma lista, e cadaitem dela e um dicionario
acervo= [
    {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899},
    {"titulo": "Vidas Secas", "autor": "Graciliano Ramos", "ano": 1983},
    {"titulo": "Grande Sertao", "autor": "Guimaraes Rosa", "ano": 1956},
  
]

# len() devolve quantos itens a lista tem
print("Livros no acervo", len(acervo))

for livro in acervo:
    print(f'{livro["titulo"]} ({livro["ano"]}) - {livro["autor"]}')

procurado = input("Titulo: ")
encontrado = None  # None e a ausencia de valor: "ainda nãoachei nada"

for livro in acervo:
    if livro["titulo"] == procurado:
        encontrado = livro
        break  #achou: não precisa percorrer o resto

if encontrado:
    print(f'Autor: {encontrado["autor"]}')
else:
    print("Nao esta no acervo")

#repare: este livro entrou  no acervo SEM a chave "ano"
acervo.append({"titulo": "Iracema", "autor": "Jose de Alencar"})

# for livro in acervo:
#    print(livro["ano"])   # quebra ao chegar no ultimo

for livro in acervo:
    # .get () devolve o segundo valor quando a chave nao existe
    ano = livro.get("ano", "ano desconhecido")
    print(f'{livro["titulo"]}: {ano}')



