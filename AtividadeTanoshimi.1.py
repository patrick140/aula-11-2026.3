def calcular_total(escolhas, cardapio):
    
    # Variáveis acumuladoras
    total_parcial = 0.0
    total_itens = 0
    
    # Loop de soma dos valores
    for escolha in escolhas:
        nome = escolha["produto"]
        qtd = escolha["quantidade"]
        
        # Busca o preço no cardápio
        preco = cardapio[nome]
        
        # Acumula o valor e a quantidade
        total_parcial = total_parcial + (preco * qtd)
        total_itens = total_itens + qtd
    
    # Regra R5: se não houver consumo, retorna 0
    if total_parcial == 0:
        return 0.0
    
    # Regra R3: desconto de 10% se parcial >= 100
    if total_parcial >= 100:
        total_parcial = total_parcial - (total_parcial * 0.10)
    
    # Regra R4: taxa de serviço se mais de 5 itens
    if total_itens > 5:
        total_parcial = total_parcial + 5.00
    
    return total_parcial


# ------------------- TESTES -------------------

# Cardápio (mesmo formato do código anterior)
cardapio = {
    "Arroz": 24.90,
    "Feijão": 8.50,
    "Macarrão": 5.75,
    "Café": 18.99,
    "Açúcar": 4.30
}

# Escolhas da mesa
escolhas_mesa = [
    {"produto": "Arroz",    "quantidade": 2},
    {"produto": "Feijão",   "quantidade": 3},
    {"produto": "Café",     "quantidade": 1},
    {"produto": "Macarrão", "quantidade": 1},
]

# Chamada da função
total = calcular_total(escolhas_mesa, cardapio)

print("-" * 45)
print(f"TOTAL A PAGAR: R$ {total:>15.2f}")
print("-" * 45)