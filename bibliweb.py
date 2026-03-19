users = {}
books = {}

def create_user():
    name_user = input("Digite o nome de usuário: ")
    if name_user in users:
        print("Usuário já existe.")
    else:
        password = input("Digite a senha: ")
        email = input("Digite o email: ")
        users[name_user] = {
            "password": password,
            "email": email
        }
        print("Usuário criado com sucesso")

def login_user():
    name_user = input("Digite o nome de usuário: ")
    password = input("Digite a senha: ")
    if name_user in users and users[name_user]["password"] == password:
        print("Login bem-sucedido!")
    else:
        print("Nome de usuário ou senha incorretos.")

def add_book():
    title = input("Digite o título do livro: ")
    if title in books:
        print("Livro já existente!")
    else:
        author = input("Digite o autor do livro: ")
        year = input("Digite o ano de publicação: ")
        books[title] = {
            "author": author,
            "year": year
        }
        print("Livro adicionado com sucesso.")

def edt_book():
    title = input("Digite o título do livro a ser editado: ")
    if title in books:
        new_title = input("Digite o novo título (deixe em branco para não alterar): ")
        new_author = input("Digite o novo autor (deixe em branco para não alterar): ")
        new_year = input("Digite o novo ano (deixe em branco para não alterar): ")
        if new_title:
            books[new_title] = books.pop(title)
            title = new_title
        elif new_author:
            books[title]["author"] = new_author
        elif new_year:
            books[title]["year"] = new_year
        print("Livro editado com sucesso.")
    else:
        print("Livro não encontrado.")

def lst_book():
    if books:
        for title, info in books.items():
            print("Título: {}, Autor: {}, Ano: {}".format(title, info['author'], info['year']))
    else:
        print("Nenhum livro cadastrado!")

def del_book():
    title = input("Digite o título do livro a ser deletado: ")
    if title in books:
        books.pop(title)
        print("Livro deletado com sucesso.")
    else:
        print("Livro não encontrado")

while True:
    print("\nEscolha uma opção:")
    print("1 | Criar usuário")
    print("2 | Logar usuário")
    print("3 | Adicionar livro")
    print("4 | Editar livro")
    print("5 | Listar livro")
    print("6 | Deletar livro")
    print("7 | Sair")

    opc = input("Informe o número da opção: ")

    match opc:
        case "1":
            create_user()
        case "2":
            login_user()
        case "3":
            add_book()
        case "4":
            edt_book()
        case "5":
            lst_book()
        case "6":
            del_book()
        case "7":
            print("Saindo do sistema...")
            break
        case _:
            print("Opção inválida")