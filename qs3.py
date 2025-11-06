
nota1 = 7.5
nota2 = 8.0
nota3 = 6.5






soma_notas = nota1 + nota2 + nota3


quantidadeP =3


media = soma_notas / quantidadeP



print("--- Boletim do Aluno ---")


print(f"Nota 1: {nota1:.2f}")
print(f"Nota 2: {nota2:.2f}")
print(f"Nota 3: {nota3:.2f}")
print("--------------------------")


print(f"Média Final: {media:.2f}")


if media >= 7.0:
    print("Situação: APROVADO!")
else:
    print("Situação: Em Análise")
print("--------------------------")