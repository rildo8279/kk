quantidade_vendas = 0
faturamento_total = 0

opcao = "0"

while opcao != "3":

    print("\n================================")
    print("SISTEMA DE SUPERMERCADO")
    print("================================")
    print("1 - Registrar venda")
    print("2 - Consultar faturamento")
    print("3 - Encerrar sistema")
    print("================================")

    opcao = input("Escolha uma opcao: ")

    match opcao:

        case "1":

            nome_cliente = input("Nome do cliente: ")
            while not nome_cliente.isalpha():
                print("nome inavalido")
                nome_cliente = input("digite novamente? ")
            idade_cliente = int(input("Idade do cliente: "))
            cadastro = input("Possui cadastro? (sim/nao): ")

            quantidade_produtos = int(input("Quantidade de produtos diferentes: "))

            total_compra = 0

            for i in range(quantidade_produtos):

                print("\nProduto", i + 1)

                nome_produto = input("Nome do produto: ")
                estoque = input("Disponivel em estoque? (sim/nao): ")

                if estoque == "sim":

                    preco = float(input("Preco unitario: R$ "))
                    quantidade = int(input("Quantidade de unidades: "))

                    while preco <= 0:
                        print("Preco deve ser maior que zero!")
                        preco = float(input("Digite novamente o preco: R$ "))

                    while quantidade <= 0:
                        print("Quantidade deve ser maior que zero!")
                        quantidade = int(input("Digite novamente a quantidade: "))

                    subtotal = preco * quantidade
                    total_compra = total_compra + subtotal

                else:
                    print("Produto indisponivel. Pulando produto.")

            if total_compra == 0:

                print("Venda cancelada. Nenhum produto disponivel.")

            else:
                if total_compra >= 200:
                    desconto = 10

                elif total_compra >= 100:
                    desconto = 5

                else:
                    desconto = 0

                if cadastro == "sim" or idade_cliente >= 60:
                    desconto = desconto + 5

                valor_desconto = total_compra * desconto / 100
                valor_final = total_compra - valor_desconto

                print("\n================================")
                print("RESUMO DA COMPRA")
                print("================================")

                print("Cliente:", nome_cliente)
                print("Valor original: R$", total_compra)
                print("Desconto:", desconto, "%")
                print("Valor final: R$", valor_final)

                print("================================")
                print("Venda registrada com sucesso!")

                quantidade_vendas = quantidade_vendas + 1
                faturamento_total = faturamento_total + valor_final

        case "2":

            print("\n================================")
            print("FATURAMENTO DO DIA")
            print("================================")

            if quantidade_vendas == 0:

                print("Ainda nao existem vendas registradas.")

            else:

                media = faturamento_total / quantidade_vendas

                print("Quantidade de vendas:", quantidade_vendas)
                print("Faturamento total: R$", faturamento_total)
                print("Media por venda: R$", media)

            print("================================")

        case "3":

            print("\n================================")
            print("FECHAMENTO DO EXPEDIENTE")
            print("================================")

            print("Total de vendas:", quantidade_vendas)
            print("Faturamento final: R$", faturamento_total)

            print("================================")
            print("Sistema encerrado com sucesso!")

        case _:

            print("Opcao invalida! Tente novamente.")
