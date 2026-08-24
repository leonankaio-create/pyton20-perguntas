# Exercício 19 - Cálculo do IMC
# Classificação usada apenas para fins do exercício de programação.

peso = float(input("Digite o peso em kg: "))
altura = float(input("Digite a altura em metros: "))

imc = peso / (altura ** 2)

print("IMC:", round(imc, 2))

if imc < 18.5:
    print("Classificação: abaixo do peso.")
elif imc < 25:
    print("Classificação: peso normal.")
elif imc < 30:
    print("Classificação: sobrepeso.")
else:
    print("Classificação: obesidade.")