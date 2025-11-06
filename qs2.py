produto="Camiseta"

preco=50.00

desconto=20.00

valorDesc=preco*(desconto/100)
precoF=preco-valorDesc

print("=== Cálculo de Desconto ===")
print(f"Produto: {produto}")
print(f"Preço original: R$ {preco:.2f}")
print(f"Desconto: {desconto}%")
print(f"Valor do desconto: R$ {valorDesc:.2f}")
print(f"Preço final com desconto: R$ {precoF:.2f}")