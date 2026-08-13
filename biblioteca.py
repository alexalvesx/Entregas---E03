acervo = [] # Acervo começa vazio

while True:
    # Mostrar opções de do menu
    print("------MENU DO ACERVO DA BIBLIOTECA -----")
    print("1 - Cadastrar Livro")
    print("2 - Consultar livro")
    print("3 - Listar Livro")
    print("0 - Sair")

    # Ler a opção do usuário
    opcao = input("opção escolhida: ")

    # Gaveta de opções
    if opcao == "1":
    # Códico de Cadastro
      #  pass # 'pass' significa nulo, apenas temporário nesse caso
        titulo = input("Título: ")
        autor = input("Autor: ")
        ano = int(input("Ano de publicação: "))

        livro = {"titulo": titulo, "autor": autor, "ano": ano}
        acervo.append(livro) # O método .append() serve para guardar itens dentro de uma lista
        print("Livro cadastrado com sucesso.")
    

    elif opcao =="2":
        procurado = input("Digite o título para busca: ")

        #Variável auxiliar para guardar o livro encontrado, como 'None' até ter certeza se ele existe
        encontrado = None

        #Percorre cada dicionário 'livro' dentro da lista acervo'
        for livro in acervo:
            # compara se o título do livro atual é exatamente ao digitado
            if livro ["titulo"] == procurado:
                encontrado = livro # Salva o dicionário do livro encontrado
                break # parar código quando achar livro

        # Se 'encontrado' recebeu um livro não é mais None
        if encontrado:
            # O .get() busca a chave "ano". Se por algum motivo ela não existir,
            # ele retorna o valor padrão "desconhecido" em vez de dar erro (KeyError).
            ano_livro = encontrado.get("ano", "desconhecido")

            print(f"Autor: {encontrado['autor']} | Ano: {ano_livro}")

        else:
            print("Não está no acervo")

    elif opcao =="3":
        # len(acervo) verifica se a lista está vazia
        if len(acervo) == 0:
            print("Acervo vazio")
        else:
            # Percorre a lista exibindo os dados de cada livro um por um
            for livro in acervo:
                # Usa .get() com segurança para evitar o erro KeyError
                ano_livro = livro.get("ano", "desconhecido")

                #Imprime no formato exato exigido: Titulo (ano) - Autor
                print(f"{livro['titulo']} ({ano_livro}) - {livro['autor']}")

            # len(acervo) devolve a quantidade total de itens cadastrados na lista
            print(f"Total: {len(acervo)} livros")

    elif opcao =="0":
        print("Encerrando programa!")
        break #O 'break' que o laço 'while' e encerra o programa
    else:
        print("Opção inválida! Digite novamente")   

    
# 1. O que impede você de criar um livro sem ano? NADA; o dicionário em Python aceita criar chaves incompletas sem validar,
#  a menos que o código force o uso de int().

# 2. O que impede alguém de escrever "ano": "mil oitocentos"? NADA; a menos que o código force o uso de int(),
# o dicionário aceita qualquer tipo de dado.

# 3. Se amanhã todo livro precisar de editora, em quantos lugares do seu código você tem que mexer? EM TODOS os lugares em que um livro é criado,
#  lido ou formatado no código.

     

    
    



