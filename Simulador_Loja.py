import Mecanics
import time

#informações

potions=["Poção de Transformação","Poção de Encolhimento"]
varinhas=["Varinha Flamejante","Varinha Congelante"]

#sistemas base

dinheiro=200
carrinho=[]
stock_p1= 4
stock_p2= 7
stock_v1= 5
stock_v2= 8

#run code
print("\n", "-------------Sieja bien-viddo à La Guarida del Mago!-------------")
print("Ention qué quieres tu hoje?")
print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
escolha_main = input("Introduza aqui:")

while dinheiro != 1 and escolha_main != "4":

    if escolha_main == "1":
        time.sleep(1.3)
        print("\n","\n")
        print("Buena escolha!","\nEstas son as segintes opciones de Pociónes:")
        print("1-Poción de Transformacion ; 2-Poción de Encolhimento")
        escolha_potion=input("Introduza aqui:")

        if escolha_potion == "1":
            time.sleep(1.2)
            print()
            print("Aguarde")
            for _ in range(3):
                print(".",end="",flush=False)
                time.sleep(0.2)
            time.sleep(1)
            print("\n","Perfetcho! Iremos adicionar à su carro!","\n")

            print("Aguarde")
            for _ in range(5):
                print(".", end="", flush=False)
                time.sleep(0.95)
            print("","\n")
            print("Tchin-Tchin! Aqui está asu poção!")
            stock,dinheiro= Mecanics.potions(escolha_potion,dinheiro,carrinho,stock_p1,stock_p2)
            if stock == True:
                print(f"Dinheiro:{dinheiro}")
                time.sleep(7)
                print("\n","\nQuieres algo más?")
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main=input("Introduza aqui:")

            else:
                print("Ooops amigõn, ya no tenemos esta poción en stock.")
                print("Quieres algo más?")
                time.sleep(4)
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main = input("Introduza aqui:")

        else:
            time.sleep(1.2)
            print()
            print("Aguarde")
            for _ in range(3):
                print(".", end="", flush=False)
                time.sleep(0.2)
            time.sleep(1)
            print("\n", "Perfetcho! Iremos adicionar ó seu carrinho!", "\n")

            print("Aguarde")
            for _ in range(5):
                print(".", end="", flush=False)
                time.sleep(0.95)
            print("", "\n")
            print("Tchin-Tchin! Aqui está asu poção!")
            stock, dinheiro = Mecanics.potions(escolha_potion, dinheiro, carrinho, stock_p1, stock_p2)
            if stock == True:
                print(f"Dinheiro:{dinheiro}")
                time.sleep(7)
                print("\n", "\nQuieres algo más?")
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main = input("Introduza aqui:")

            else:
                print("Ooops amigõn, ya no tenemos esta poción en stock.")
                print("Quieres algo más?")
                time.sleep(4)
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main = input("Introduza aqui:")

    elif escolha_main == "2":
        time.sleep(1.2)
        print()
        time.sleep(1)
        print("Boa escolha!", "\nEstas son as segintes opciones de Varinas:")
        print("1-Varita llameante ; 2-Varita helada")
        escolha_wand = input("Introduza aqui:")

        if escolha_wand == "1":
            time.sleep(1.2)
            print()
            print("Aguarde")
            for _ in range(3):
                print(".",end="",flush=False)
                time.sleep(0.2)
            time.sleep(1)
            print("\n","Perfetcho! Iremos adicionar à su carro!","\n")

            print("Aguarde")
            for _ in range(5):
                print(".", end="", flush=False)
                time.sleep(0.95)
            print("","\n")
            print("Tchin-Tchin! Aqui está asu poção!")
            stock, dinheiro,stock_v1 = Mecanics.wand(escolha_wand, dinheiro, carrinho, stock_v1, stock_v2)
            if stock == True:
                print(f"Dinheiro:{dinheiro}")
                time.sleep(7)
                print("\n", "\nQuieres algo más?")
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main = input("Introduza aqui:")

            else:
                print("Ooops amigõn, ya no tenemos esta poción en stock.")
                print("Quieres algo más?")
                time.sleep(4)
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main = input("Introduza aqui:")

        else:
            time.sleep(1.2)
            print()
            print("Aguarde")
            for _ in range(3):
                print(".", end="", flush=False)
                time.sleep(0.2)
            time.sleep(1)
            print("\n", "Perfetcho! Iremos adicionar ó seu carrinho!", "\n")

            print("Aguarde")
            for _ in range(5):
                print(".", end="", flush=False)
                time.sleep(0.95)
            print("", "\n")
            print("Tchin-Tchin! Aqui está asu poção!")
            stock, dinheiro,stock_v2 = Mecanics.wand(escolha_wand, dinheiro, carrinho, stock_v1, stock_v2)
            if stock == True:
                print(f"Dinheiro:{dinheiro}")
                time.sleep(7)
                print("\n", "\nQuieres algo más?")
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main = input("Introduza aqui:")

            else:
                print("Ooops amigõn, ya no tenemos esta poción en stock.")
                print("Quieres algo más?")
                time.sleep(4)
                print("Opção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
                escolha_main = input("Introduza aqui:")


    elif escolha_main == "3":
        time.sleep(1)
        print()
        dinheiro,stock_p1,stock_p2,stock_v1,stock_v2 = Mecanics.restore(dinheiro,stock_p1,stock_p2,stock_v1,stock_v2)
        print("Aguarde")
        for _ in range(5):
            print(".", end="", flush=False)
            time.sleep(0.95)
        print("\nTu dinero y tu stock han sido repuestos!")
        print(f"Dinheiro= {dinheiro}\nStock Poção 1= {stock_p1}\nStock Poção 2= {stock_p2}\nStock Varinha 1= {stock_v1}\nStock Varinha 2= {stock_v2}")
        time.sleep(5)
        print("\nOpção 1- Poções ; Opção 2- Varinhas ; Opção 3- Restart ; Opção 4- Sair")
        escolha_main = input("Introduza aqui:")

Mecanics.finish(dinheiro,carrinho,stock_p1,stock_p2,stock_v1,stock_v2)