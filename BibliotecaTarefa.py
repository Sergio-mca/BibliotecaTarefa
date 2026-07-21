# Dicionário para armazenar os livros
biblioteca = {}

# Lista para armazenar o histórico de empréstimos
historico_emprestimos = []

while True:
    print("\n===== BIBLIOTECA =====")
    print("1 - Adicionar livro")
    print("2 - Listar livros")
    print("3 - Remover livro")
    print("4 - Atualizar quantidade de livros")
    print("5 - Registrar empréstimo")
    print("6 - Exibir histórico de empréstimos")
    print("7 - Sair")

    opcao = input("Escolha uma opção: ")

    # Adicionar livro
    if opcao == "1":
        titulo = input("Título do livro: ")
        autor = input("Autor: ")
        quantidade = int(input("Quantidade de exemplares: "))

        biblioteca[titulo] = {
            "autor": autor,
            "quantidade": quantidade
        }

        print(f"Livro '{titulo}' adicionado com sucesso!")

    # Listar livros
    elif opcao == "2":
        if not biblioteca:
            print("Nenhum livro cadastrado.")
        else:
            print("\nLivros cadastrados:")
            for titulo in sorted(biblioteca):
                autor = biblioteca[titulo]["autor"]
                quantidade = biblioteca[titulo]["quantidade"]
                print(f"{titulo} - {autor} - {quantidade}")

    # Remover livro
    elif opcao == "3":
        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            del biblioteca[titulo]
            print(f"Livro '{titulo}' removido com sucesso!")
        else:
            print("Erro: livro não encontrado.")

    # Atualizar quantidade
    elif opcao == "4":
        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            nova_quantidade = int(input("Nova quantidade: "))
            biblioteca[titulo]["quantidade"] = nova_quantidade
            print(f"Quantidade do livro '{titulo}' atualizada com sucesso!")
        else:
            print("Erro: livro não encontrado.")

    # Registrar empréstimo
    elif opcao == "5":
        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            quantidade = int(input("Quantidade a emprestar: "))

            if biblioteca[titulo]["quantidade"] >= quantidade:
                biblioteca[titulo]["quantidade"] -= quantidade
                historico_emprestimos.append((titulo, quantidade))
                print("Empréstimo registrado com sucesso!")
            else:
                print("Erro: exemplares insuficientes.")
        else:
            print("Erro: livro não encontrado.")

    # Exibir histórico
    elif opcao == "6":
        if not historico_emprestimos:
            print("Nenhum empréstimo registrado.")
        else:
            print("\nHistórico de empréstimos:")
            for titulo, quantidade in historico_emprestimos:
                print(f"{titulo} - {quantidade} exemplar(es)")

    # Sair
    elif opcao == "7":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")