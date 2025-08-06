print("\nOi! Seja bem-vind@ ao Help Shop\n")

lista = []
quanto = []
valor = []
sub = []

while True:
    ask1 = input("O que você comprou? ")
    if ask1.lower() == "fim":
        break
    lista.append(ask1)

    # Entrada de quantidade
    while True:
        ask2 = input("Quant@s? ")
        try:
            quantidade = int(ask2)
            break
        except ValueError:
            print("Só aceitamos números")

    quanto.append(quantidade)

    # Entrada de valor
    ask3 = input("E quanto foi? R$ ")
    preco = float(ask3)
    valor.append(preco)

    sub.append(quantidade * preco)

    total = sum(sub)
    contagem = len(lista)

    print("\nLISTA DE COMPRAS\n")

    x = contagem - 1
    while x >= 0:
        print(lista[x], quanto[x], "x", f"R$ {valor[x]:.2f}")
        x -= 1

    print(f"\nTOTAL ------------ R$ {total:.2f}\n")
