
usuario_correto = "admin"
senha_correta = "12345"


max_tentativas = 3


for tentativa in range(1, max_tentativas + 1):
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print(f"\nBem-vindo, {usuario}!")
        break  
    else:
        tentativas_restantes = max_tentativas - tentativa
        if tentativas_restantes > 0:
            print(f"Credenciais incorretas. Tentativas restantes: {tentativas_restantes}\n")
        else:
            print("\nTodas as tentativas falharam.\n")
            
            for i in range(3):
                print("Acesso bloqueado")
