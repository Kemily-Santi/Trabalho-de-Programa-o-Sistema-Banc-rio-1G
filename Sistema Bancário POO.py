#SISTEMA BANCÁRIO
import os
import platform
from abc import ABC, abstractmethod

#Classe das contas individualmente
class ContaBancaria:
    def __init__(self, usuario, senha, saldo=50.0):
        self.usuario = usuario
        self._senha = senha   
        self._saldo = saldo  

    #Busca a senha para autenticação
    def autenticar(self, senha):
        return self._senha == senha

    @property
    def saldo(self):
        """Getter para o saldo."""
        return self._saldo

    #função de deposito
    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
        else:
            print("Valor de depósito inválido.")

    #funçao de saque
    def sacar(self, valor):
        if valor <= self._saldo and valor > 0:
            self._saldo -= valor
            return True
        return False

#Classe do banco que organiza as contas
class Banco:
    def __init__(self):
        self.contas = []

    #Função de criar conta
    def criar_conta(self, usuario, senha):
        conta = ContaBancaria(usuario, senha)
        self.contas.append(conta)
        return conta
    
    #busca a conta pelo usuario
    def buscar_conta(self, usuario):
        for conta in self.contas:
            if conta.usuario == usuario:
                return conta
        return None

    #Listagem de saldos
    def listar_saldos(self):
        print("=== LISTAGEM DE SALDOS ===")
        if not self.contas:
            print("Nenhuma conta foi cadastrada.")
        for conta in self.contas:
            print(f"Usuário: {conta.usuario} / Saldo: R${conta.saldo:.2f}")

#Classe abstrata para funcionar as operaçoes
class OperacaoFinanceira(ABC):
    """Classe abstrata para operações financeiras."""

    @abstractmethod
    def realizar_operacao(self, conta_origem, conta_destino=None, valor=0):
        pass

#Classe de transferencia
class Transferencia(OperacaoFinanceira):
    def realizar_operacao(self, conta_origem, conta_destino, valor):
        taxa_transferencia = valor * 0.02
        valor_total_T = valor + taxa_transferencia
        if valor_total_T <= conta_origem.saldo:
            conta_origem.sacar(valor_total_T)
            conta_destino.depositar(valor)
            print(f"Transferência realizada com sucesso! Taxa aplicada: R${taxa_transferencia:.2f}")
            return True
        print("Saldo insuficiente para transferência.")
        return False

#Classe de saque
class Saque(OperacaoFinanceira):
    def realizar_operacao(self, conta_origem, conta_destino=None, valor=0):
        taxa_saque = valor * 0.05
        valor_total_S = valor - taxa_saque
        if valor_total_S <= conta_origem.saldo:
            conta_origem.sacar(valor_total_S)
            print(f"Saque realizado com sucesso! Taxa aplicada: R${taxa_saque:.2f}")
            return True
        print("Saldo insuficiente para saque.")
        return False

#Classe de deposito
class Deposito(OperacaoFinanceira):
    def realizar_operacao(self, conta_origem, conta_destino=None, valor=0):
        taxa_deposito = valor * 0.08
        valor_total_D = valor - taxa_deposito
        conta_origem.depositar(valor_total_D)
        print(f"Depósito realizado com sucesso! Taxa aplicada: R${taxa_deposito:.2f}")
        return True

#Classe do sistema bancário
class SistemaBancario:
    def __init__(self):
        self.banco = Banco()

    #Função de limpar tela
    def limpar_tela(self):
        input("Pressione Enter para continuar...")
        if platform.system() == "Windows":
            os.system('cls')
        else:
            os.system('clear')

    #Menu principal
    def menu_principal(self):
        while True:
            print("=== SISTEMA BANCÁRIO ===")
            print("""
            [1] - Criar conta
            [2] - Login
            [3] - Sair do Banco
            [4] - Listagem de saldos
            """)
            
            opcao = input("Escolha uma opção: ")
            
            if opcao == "1":
                self.criar_conta()
            elif opcao == "2":
                self.login()
            elif opcao == "3":
                print("Saindo do Banco... Obrigado por escolher nosso sistema bancário!")
                break
            elif opcao == "4":
                self.banco.listar_saldos()
            else:
                print("Opção inválida. Tente novamente.")
                self.limpar_tela()

    #Função para criar conta
    def criar_conta(self):
        usuario = input("Nome de usuário: ")
        senha = input("Crie uma senha: ")
        conta = self.banco.criar_conta(usuario, senha)
        print(f"Conta criada com sucesso para {usuario}!")

    #Função para fazer login
    def login(self):
        print("=== LOGIN ===")
        usuario = input("Insira seu usuário: ")
        senha = input("Digite sua senha: ")

        conta = self.banco.buscar_conta(usuario)
        if conta and conta.autenticar(senha):
            print(f"Bem-vindo de volta, {usuario}!")
            self.menu_operacoes(conta)
        else:
            print("Usuário ou senha incorretos.")
            self.limpar_tela()

    #Menu da conta
    def menu_operacoes(self, conta):
        while True:
            print("=== MENU DE OPERAÇÕES ===")
            print(f"Saldo atual: R${conta.saldo:.2f}")
            print("""
            [1] - Transferência
            [2] - Saque
            [3] - Depósito
            [4] - Sair da conta
            """)
            
            opcao = input("Escolha uma opção: ")
            
            if opcao == "1":
                self.transferencia(conta)
            elif opcao == "2":
                self.saque(conta)
            elif opcao == "3":
                self.deposito(conta)
            elif opcao == "4":
                print("Voltando ao menu de login...")
                break
            else:
                print("Opção inválida. Tente novamente.")
                self.limpar_tela()

    #Função de transferencia
    def transferencia(self, conta_origem):
        destino = input("Digite o usuário destinatário: ")
        conta_destino = self.banco.buscar_conta(destino)
        
        if conta_destino:
            valor = float(input("Digite o valor a ser transferido: R$"))
            operacao = Transferencia()
            operacao.realizar_operacao(conta_origem, conta_destino, valor)
        else:
            print("Destinatário não encontrado.")
        self.limpar_tela()

    #Função de saque
    def saque(self, conta):
        valor = float(input("Quanto deseja sacar: R$"))
        operacao = Saque()
        operacao.realizar_operacao(conta, valor=valor)
        self.limpar_tela()

    #Função de deposito
    def deposito(self, conta):
        valor = float(input("Quanto deseja depositar: R$"))
        operacao = Deposito()
        operacao.realizar_operacao(conta, valor=valor)
        self.limpar_tela()


#Execução do sistema
sistema = SistemaBancario()
sistema.menu_principal()
