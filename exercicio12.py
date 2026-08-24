# Exercício 12 - Idade e direito ao voto

ano_nascimento = int(input("Digite o ano de nascimento: "))

ano_atual = 2026
idade = ano_atual - ano_nascimento

print("Sua idade é:", idade)

if idade >= 18:
    print("Você pode votar.")
elif idade >= 16:
    print("O voto é opcional.")
else:
    print("Você ainda não pode votar.")