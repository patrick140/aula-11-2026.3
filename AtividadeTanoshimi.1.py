def Cardapio(produtos):
    #Criação da formatação do cardapio
    #Este print mostrara o caracter "-" 45 vezes
    print("-" * 45)
    #Este print mostrara os titulos "PRODUTO" e "PREÇO" com espaçamento apropiado
    # via ":<25(ou a quantidade de espaço necessario)".
    print(f"{'PRODUTO':<25}{'PREÇO':>20}")
    print("-" * 45)
    
    #Primeiro loop for para PERCORER CADA ITEM DA LISTA.
    for item in produtos:
        #Segundo Loop for para PERCORRER CADA CHAVE DOS DICIONARIOS.
        for nome in item:
                #variavel para salvar o preço de cada produto (item[nome] chamara
                #cada chave do dicionario, logo chamara cada preço/valor alocado
                #a chave).
                preco = item[nome]
                #Print de cada item e seu preço (Seguindo formatação do "menu")
                print(f"{nome:<25} R${preco:>15.2f}")
    
    print("-" * 45)
    #Comando "len(<objeto>)" voltara a quantidade de items em um objeto (neste caso
    #Voltara a quantidade de itens na lista vulgo a quantidade de itens no menu)
    print(f"Total de itens: {len(produtos)}")
    print("-" * 45)

def calcular_total(cardapio):
    Cardapio(cardapio)
    produtos = {}
    total_parcial = 0.0
    total_itens = 0
    while True:
        produto = input("Digite o item para adicionar a conta: ")
        qnt_parcial = int(input("Digite a quantidade: "))
        for item in cardapio:
                if produto in item:
                    total_parcial = total_parcial + (item[produto] * qnt_parcial)
                    total_itens = total_itens + qnt_parcial
                    produtos.update({produto:qnt_parcial})
                else:
                    print("Item não esta no cardapio!")
        controlador = int(input("Deseja adicionar mais um item? Digite 1 para sim e 0 para fechar a conta: "))
        if controlador == 0:
            break
    print("\n" * 3)
    for item in produtos:
         print(f"Produto: {item} Quantidade: {produtos[item]}")
    return total_parcial, total_itens


# ------------------- TESTES -------------------

# Cardápio (mesmo formato do código anterior)
cardapio_lista = []

cardapio_lista.append({
    "Arroz": 24.90,  
})
cardapio_lista.append({
    "Feijão": 8.50,  
})
cardapio_lista.append({
     "Feijão": 8.50,
    "Macarrão": 5.75,
    "Café": 18.99,
    "Açúcar": 4.30 })



cardapio_lista_clear = [{}]
for item in cardapio_lista:
    cardapio_lista_clear[0].update(item)



cardapio_lista = cardapio_lista_clear


# Chamada da função
total = calcular_total(cardapio_lista)

print("-" * 45)
print(f"TOTAL A PAGAR: R${total[0]:>15.2f} TOTAL DE ITENS: {total[1]:>5}")
print("-" * 45)