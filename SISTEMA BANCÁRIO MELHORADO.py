#SISTEMA BANCÁRIO
import os
import platform

clientes = []
senhas = []
saldo = []
indice = None

def limpar_tela():
	input("Pressione Enter para continuar...")
	if platform.system() == "Windows":
		os.system('cls')
	else:
		os.system('clear')

def criarConta():
		print("===CRIE SUA CONTA===")
		usuario = str(input("Nome de usuário: ")) 
		senha = str(input("Crie uma senha: ")) 
		clientes.append(usuario)
		senhas.append(senha)
		saldo.append(50.0) #Saldo fixo de R$50,00 reais. 
		print("Conta criada com sucesso!")
		limpar_tela()
		
def login():
	global indice
	print("===LOGIN===")
	nome_login = str(input ("Insira seu usuário: "))
	senha_login = str(input ("Digite sua senha: "))
	if nome_login in clientes:
		indice = clientes.index(nome_login)
		if senhas[indice] == senha_login:
			print(f"Bem-vindo de volta, {nome_login}")
			menu()
		else:
				print("Senha ou usuário incorretos")
	else:
		print("Usuario não existente")
		limpar_tela()
		
def listagem_de_saldos():
	print("===LISTAGEM DE SALDOS===")
	if not clientes:
		print(" Nenhuma conta foi cadastrada até o momento.")
		return
		
	for i, cliente in enumerate(clientes):
		print(f"Usuário: {cliente} / Saldo: R${saldo[i]:.2f}")
	
def transferencia():
    global indice
    print("===TRANSFERÊNCIA===")
    destino = str(input("Adicione o destinatário: "))

    if destino == clientes[indice]:
        print("Erro! Você não pode realizar uma transferência para si mesmo.")
        return

    if destino in clientes:
        indice_destino = clientes.index(destino)
        valor = float(input("Quantia a ser transferida: R$"))
        taxa_transferencia = valor * 0.02
        valor_total_T = valor + taxa_transferencia

        print(f"Atenção: será aplicada uma taxa de 2%. Total a ser debitado: R${valor_total_T:.2f}")
        confirmacao = input("Deseja continuar? (s/n): ").strip().lower()

        if confirmacao == "s":
            if valor_total_T <= saldo[indice]:
                saldo[indice] -= valor_total_T
                saldo[indice_destino] += valor
                print("Transferência realizada com sucesso!")
            else:
                print("Saldo insuficiente.")
        else:
            print("Operação cancelada.")
        limpar_tela()
    else:
        print("Destinatário não encontrado.")
        limpar_tela()

def saque():
    global indice
    print("=== SAQUE ===")
    valor_saque = float(input("Quanto deseja sacar: R$"))
    taxa_saque = valor_saque * 0.05
    valor_total_S = valor_saque + taxa_saque
    print(f"Atenção: será aplicada uma taxa de 5%. Total a ser debitado: R${valor_total_S:.2f}")
    
    confirmacao = input("Deseja continuar? (s/n): ").strip().lower()

    if confirmacao == "s":
        if valor_total_S <= saldo[indice]:
            saldo[indice] -= valor_total_S
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente.")
    else:
        print("Operação cancelada.")
	
def deposito():
    global indice
    print("===DEPÓSITO===")
    while True:
        valor_deposito = input("Quanto deseja depositar: R$")
        if valor_deposito.replace('.', '', 1).isdigit():
            valor_deposito = float(valor_deposito)
            break
        else:
            print("Valor inválido. Digite apenas números.")

    taxa_deposito = valor_deposito * 0.08
    valor_total_D = valor_deposito - taxa_deposito

    print(f"Atenção: será aplicada uma taxa de 8%. Valor a ser creditado: R${valor_total_D:.2f}")
    confirmacao = input("Deseja continuar? (s/n): ").strip().lower()

    if confirmacao == "s":
        saldo[indice] += valor_total_D
        print("Depósito realizado com sucesso!")
    else:
        print("Operação cancelada.")
        limpar_tela()

def menu():
	while True:
		print("=== MENU DE OPERAÇÕES ===")
		print(f"Saldo atual: R${saldo[indice]:.2f}")
		print("""
		[1] - Transferência
		[2] - Saque
		[3] - Depósito
		[4] - Sair da conta
		""")
		op = str(input("Escolha uma opção: "))
		if op == "1":
			transferencia()
			limpar_tela()
		elif op == "2":
			saque()
			limpar_tela()
		elif op == "3":
			deposito()
			limpar_tela()
		elif op == "4":
			print("Voltando ao menu de login...")
			limpar_tela()
			break
			
while True:
	print("===SISTEMA BANCÁRIO===")
	
	print("""
	[1] - Criar conta
	[2] - Login
	[3] - Sair do Banco
	[4] - Listagem de saldos
	""")

	opcoes = str(input("Escolha uma opção: "))
	
	if opcoes == "1":
		criarConta()
	elif opcoes == "2":
		login()
	elif opcoes == "3":
				print("Saindo do Banco... Obrigado por escolher nosso sistema bancário!")
				limpar_tela()
				break
	elif opcoes == "4":
		listagem_de_saldos()
	else:
				print("Invalido, escolha uma opção disponível")
				limpar_tela()