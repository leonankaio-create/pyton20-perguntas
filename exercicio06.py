# Exercício 06 - Classificação da temperatura

temperatura = float(input("Digite a temperatura em °C: "))

if temperatura < 18:
    print("O clima está frio.")
elif temperatura <= 28:
    print("O clima está agradável.")
else:
    print("O clima está quente.")