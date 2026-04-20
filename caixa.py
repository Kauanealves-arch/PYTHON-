print(" Simulador de Caixa ")

# Produtos com preço fixo
produtos = {
    "arroz": 3.0,
    "feijao": 5.0,
    "macarrao": 2.0,
    "leite": 5.0,
    "pao": 5.0,
    "creme skala":11.0,
    "shampoo skala":12.0
}

carrinho = []
total = 0

while True:
    print("\nProdutos disponíveis:")
    for nome, preco in produtos.items():
        print(f"{nome} - R$ {preco}")

    escolha = input("\nDigite o produto (ou 'total'): ").lower()

    if escolha == "total":
        break

    if escolha in produtos:
        carrinho.append(escolha)
        total += produtos[escolha]
        print(f"{escolha} adicionado!")
    else:
        print("Produto inválido!")

# Mostrar lista de compras
print("\n=== Produtos Comprados ===")
for item in carrinho:
    print(f"- {item} - R$ {produtos[item]}")

print(f"\nTotal: R$ {total}")

# Pagamento
pagamento = float(input("Valor pago: R$ "))
troco = pagamento - total

if troco < 0:
    print("Dinheiro insuficiente!")
else:
    print(f"Troco: R$ {troco}")