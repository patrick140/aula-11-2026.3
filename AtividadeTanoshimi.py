def Cardapio(produtos):
    
    # Cabeçalho da tabela
    print("-" * 45)
    print(f"{'PRODUTO':<25}{'PREÇO':>20}")
    print("-" * 45)
    
    
    for item in produtos:
        for nome in item:
                preco = item[nome]
                print(f"{nome:<25} R${preco:>15.2f}")
    
    print("-" * 45)
    print(f"Total de itens: {len(produtos)}")
    print("-" * 45)


cardapio_lista = []

cardapio_lista.append({
    "Arroz": 24.90,
    "Feijão": 8.50,
    "Macarrão": 5.75,
    "Café": 18.99,
    "Açúcar": 4.30
})

Cardapio(cardapio_lista)