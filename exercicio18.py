# Exercício 18 - Aprovação de empréstimo

salario = float(input("Digite seu salário: R$ "))
parcela = float(input("Digite o valor da parcela: R$ "))

# A parcela não pode ultrapassar 30% do salário
limite = salario * 0.30

if parcela <= limite and salario >= 1500:
    print("Empréstimo aprovado.")
else:
    print("Empréstimo não aprovado.")
    print("A parcela máxima permitida seria: R$", limite)