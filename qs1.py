valorReais=100.00

taxaDolar= 5.60

taxaEuro=6.60

valorDolar=valorReais/taxaDolar

valorEuro=valorReais/taxaEuro

print(" ------ CONVERSOR DE MOEDAS  -------")
print(f"Valor em Reais: R$ {valorReais:.2f}")
print(f"Em Dólares: US$ {valorDolar:.2f}")
print(f"Em Euros: € {valorEuro:.2f}")