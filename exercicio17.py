# Exercício 17 - Cálculo de energia elétrica

consumo = float(input("Digite o consumo de energia em kWh: "))

print("Escolha o tipo de instalação:")
print("1 - Residencial")
print("2 - Comercial")
print("3 - Industrial")

tipo = int(input("Digite a opção: "))

if tipo == 1:
    valor_kwh = 0.60
elif tipo == 2:
    valor_kwh = 0.80
elif tipo == 3:
    valor_kwh = 1.00
else:
    print("Tipo de instalação inválido.")
    valor_kwh = 0

if valor_kwh > 0:
    valor_total = consumo * valor_kwh

    print("Consumo:", consumo, "kWh")
    print("Valor da conta: R$", valor_total)