# Exercício 14 - Classificação por idade

idade = int(input("Digite a idade: "))

if idade <= 11:
    print("Criança.")
elif idade <= 17:
    print("Adolescente.")
elif idade <= 59:
    print("Adulto.")
else:
    print("Idoso.")