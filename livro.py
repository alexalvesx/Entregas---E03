# no dicionario voce acessa pelo NOME do campo, nao pela posicao
livro = {
    "titulo": "Dom Casmurro",
    "autor": "Machado de Assis",
    "ano": 1899,
}

print(livro["titulo"])
print(livro["ano"])

livro["ano"]= 1900
livro["editora"]= "Garnier"

print(livro)

#.item() entrega os dois de uma vez: a chave e o valor
for chave, valor in livro.items():
    print(f"{chave}: {valor}")

#o "in" pergunta se a CHAVE existe - nuca pelo valor
if "ano" in livro:
    print("tem ano")

if "paginas" not in livro:
    print("nao tem paginas")
    