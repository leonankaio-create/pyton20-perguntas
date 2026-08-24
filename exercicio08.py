# Exercício 08 - Cálculo de aumento salarial

salario = float(input("Digite o salário do funcionário: "))

if salario <= 2000:
    percentual = 15
elif salario <= 4000:
    percentual = 10
else:
    percentual = 5

aumento = salario * percentual / 100
novo_salario = salario + aumento

print("Percentual de aumento:", percentual, "%")
print("Valor do aumento: R$", aumento)
print("Novo salário: R$", novo_salario)