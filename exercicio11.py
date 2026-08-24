# Exercício 11 - Média de duas notas

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

print("Média:", media)

if media >= 6:
    print("Aluno aprovado.")
elif media >= 4:
    print("Aluno em recuperação.")
else:
    print("Aluno reprovado.")