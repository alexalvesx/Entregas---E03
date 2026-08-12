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
        pass

    elif opcao =="3":
        pass

    elif opcao =="0":
        print("Encerrando programa!")
        break #O 'break' que o laço 'while' e encerra o programa
    else:
        print("Opção válida! Digite novamente")
     

    
    



