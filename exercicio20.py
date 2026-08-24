# Exercício 20 - Login com até três tentativas

usuario_correto = "admin"
senha_correta = "1234"

tentativas = 0
acesso = False

while tentativas < 3:
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("Login realizado com sucesso!")
        acesso = True
        break
    else:
        tentativas += 1
        print("Usuário ou senha incorretos.")
        print("Tentativas restantes:", 3 - tentativas)

if not acesso:
    print("Acesso bloqueado.")