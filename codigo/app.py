import database as db


def ler_texto(mensagem):
    texto = input(mensagem).strip()

    while texto == "":
        print("Este campo nao pode ficar vazio!")
        texto = input(mensagem).strip()

    return texto


def ler_preco():
    while True:
        try:
            preco = float(
                input("Digite o preco do produto: R$ ").replace(",", ".")
            )

            if preco > 0:
                return preco
            print("O preco deve ser maior que zero!")

        except ValueError:
            print("Digite um valor numerico valido!")


def ler_quantidade():
    while True:
        try:
            quantidade = int(input("Digite a quantidade: "))

            if quantidade > 0:
                return quantidade
            print("A quantidade deve ser maior que zero!")

        except ValueError:
            print("Digite uma quantidade valida!")


def escolher_pagamento():
    print("\n--- FORMAS DE PAGAMENTO ---")
    print("1 - Dinheiro")
    print("2 - Pix")
    print("3 - Cartao")

    while True:
        opcao = input("Escolha a forma de pagamento: ")

        if opcao == "1":
            return "Dinheiro"
        elif opcao == "2":
            return "Pix"
        elif opcao == "3":
            return "Cartao"
        else:
            print("Opcao invalida!")


def coletar_dados():
    print("\n--- DADOS DO CLIENTE ---")

    nome = ler_texto("Digite o nome do cliente: ")
    telefone = ler_texto("Digite o telefone: ")
    endereco = ler_texto("Digite o endereco: ")

    print("\n--- PRODUTOS ---")

    produto = ler_texto("Digite o nome do produto: ")
    preco = ler_preco()
    quantidade = ler_quantidade()

    subtotal = preco * quantidade
    pagamento = escolher_pagamento()

    return (
        nome,
        telefone,
        endereco,
        produto,
        preco,
        quantidade,
        subtotal,
        pagamento
    )


# CREATE - CADASTRAR PEDIDO
def cadastrar_pedido():
    print("\n--- CADASTRAR PEDIDO ---")

    dados = coletar_dados()
    db.cadastrar_pedido(dados)

    print("\nPedido cadastrado com sucesso!")


# READ - CONSULTAR PEDIDOS
def consultar_pedidos():
    pedidos = db.consultar_pedidos()

    print("\n--- PEDIDOS CADASTRADOS ---")

    if not pedidos:
        print("Nenhum pedido encontrado!")
        return

    for pedido in pedidos:
        print("-" * 40)
        print("ID:", pedido[0])
        print("Cliente:", pedido[1])
        print("Telefone:", pedido[2])
        print("Endereco:", pedido[3])
        print("Produto:", pedido[4])
        print("Preco: R$", round(pedido[5], 2))
        print("Quantidade:", pedido[6])
        print("Subtotal: R$", round(pedido[7], 2))
        print("Pagamento:", pedido[8])


# UPDATE - EDITAR PEDIDO
def editar_pedido():
    consultar_pedidos()

    try:
        id_pedido = int(input("\nDigite o ID do pedido: "))
    except ValueError:
        print("ID invalido!")
        return

    pedido_encontrado = any(
        pedido[0] == id_pedido
        for pedido in db.consultar_pedidos()
    )

    if not pedido_encontrado:
        print("Pedido nao encontrado!")
        return

    print("\n--- EDITAR PEDIDO ---")

    dados = coletar_dados()

    resultado = db.atualizar_pedido(id_pedido, dados)

    if resultado:
        print("Pedido atualizado com sucesso!")
    else:
        print("Nao foi possivel atualizar o pedido!")


# DELETE - EXCLUIR PEDIDO
def excluir_pedido():
    consultar_pedidos()

    try:
        id_pedido = int(input("\nDigite o ID do pedido: "))
    except ValueError:
        print("ID invalido!")
        return

    resultado = db.excluir_pedido(id_pedido)

    if resultado:
        print("Pedido excluido com sucesso!")
    else:
        print("Pedido nao encontrado!")


# MENU PRINCIPAL
def menu():
    db.criar_tabela()

    while True:
        print("\n" + "=" * 40)
        print("       SISTEMA DE DELIVERY")
        print("=" * 40)

        print("1 - Cadastrar pedido")
        print("2 - Consultar pedidos")
        print("3 - Editar pedido")
        print("4 - Excluir pedido")
        print("5 - Sair")

        opcao = input("\nEscolha uma opcao: ")

        if opcao == "1":
            cadastrar_pedido()

        elif opcao == "2":
            consultar_pedidos()

        elif opcao == "3":
            editar_pedido()

        elif opcao == "4":
            excluir_pedido()

        elif opcao == "5":
            print("Sistema encerrado!")
            break

        else:
            print("Opcao invalida!")


menu()