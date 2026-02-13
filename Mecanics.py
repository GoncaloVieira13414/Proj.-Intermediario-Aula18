import time

def potions(escolha_potion,dinheiro,carrinho,stock_p1,stock_p2):

    if escolha_potion == "1":
        if stock_p1 != 0:
            dinheiro -= 55
            carrinho += ["Poción de Transformacion"]
            stock_p1 -= 1
            a = True
            return a,dinheiro
        else:
            a = False
            return a,dinheiro

    else:
        if stock_p2 != 0:
            dinheiro -= 35
            carrinho += ["Poción de Encolhimento"]
            stock_p1 -= 1
            a = True
            return a, dinheiro
        else:
            a = False
            return a, dinheiro

def wand(escolha_wand,dinheiro,carrinho,stock_v1,stock_v2):
    if escolha_wand == "1":
        if stock_v1 != 0:
            dinheiro -= 85
            carrinho += ["Varita llameante"]
            stock_v1 -= 1
            a = True
            return a, dinheiro, stock_v1
        else:
            a = False
            return a, dinheiro,stock_v1

    else:
        if stock_v2 != 0:
            dinheiro -= 75
            carrinho += ["Varita helada"]
            stock_v2 -= 1
            a = True
            return a, dinheiro,stock_v2
        else:
            a = False
            return a, dinheiro,stock_v2

def restore(dinheiro,stock_p1,stock_p2,stock_v1,stock_v2):
    stock_p1=4
    stock_p2=7
    stock_v1=5
    stock_v2=8
    dinheiro=200
    return dinheiro,stock_p1,stock_p2,stock_v1,stock_v2

def finish(dinheiro,carrinho,stock_p1,stock_p2,stock_v1,stock_v2):
    time.sleep(2)
    print()
    print("Gracias por visitar nuestra loja!", "\nAquí está su resumen:\n")
    print("Aguarde")
    for _ in range(5):
        print(".", end="", flush=False)
        time.sleep(1)
    print()
    print("Stocks:",f"\nStock Poção 1= {stock_p1}\nStock Poção 2= {stock_p2}\nStock Varinha 1= {stock_v1}\nStock Varinha 2= {stock_v2}")
    time.sleep(5.75)
    print("\n\nProdutos:")
    print(f"\nDinheiro:{dinheiro}", f"\nCarrinho:{carrinho}")
    time.sleep(3.95)
    print("\nTengo una última pregunta para ti")
    for _ in range(3):
        print(".", end="", flush=False)
        time.sleep(0.95)
    print("\nQuieres comprar algo más?")
    time.sleep(8)
