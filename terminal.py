import os

class Terminal: 

    @staticmethod
    def limpar():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def exibir_cabecalho(nome_jogador: str, mensagem: str = ''):
        
        Terminal.limpar()
        print("=" * 50)
        print(f" BATALHA NAVAL ".center(50, "█"))
        print(f" Jogador: {nome_jogador} ".center(50, "░"))
        print("=" * 50)

        if mensagem:
            print(f"\n > : {mensagem}")
            print("-" * 50)

    @staticmethod
    def exibir_separador(texto: str):
        print(f"\n {texto} ".center(50, "─"))