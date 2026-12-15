#Declaração da função de exibir cardapio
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

#Criação das variaveis de controle do cardapio (Dicionario dentro de lista)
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

#Chamada da função, passando como valor do parametro a variavel LISTA
Cardapio(cardapio_lista)

