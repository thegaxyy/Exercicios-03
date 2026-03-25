caminho = input("Escolha o caminho, esquerda ou direita: ").lower()

if caminho == "esquerda":
    decisao = input("Você encontrou um rio. Atravessar ou voltar? ").lower()
    
    if decisao == "atravessar":
        print("Você chegou a uma vila segura!")
    else:
        print("Você permanece perdido.")

elif caminho == "direita":
    decisao = input("Você encontrou uma montanha. Subir ou voltar? ").lower()
    
    if decisao == "subir":
        print("Você encontrou um tesouro!")
    else:
        print("Você permanece perdido.")

else:
    print("Opção inválida.")