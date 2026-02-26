import random
from tabuleiro import Tabuleiro
from navio import (
    Navio,
    Contratorpedeiro,
    Submarino,
    Cruzador,
    Encouracado,
    PortaAvioes,
)
from terminal import Terminal

class Jogador:

    def __init__(self, nome: str, humano: bool = False):
        self.nome = nome
        self.humano = humano
        self.tabuleiro = Tabuleiro()
        self.status_atual = "" 
        
        # Lista de navios padrão para cada jogador
        self.navios: list[Navio] = [
            PortaAvioes(),
            Encouracado(),
            Cruzador(),
            Submarino(),
            Contratorpedeiro(),
        ]

    def posicionar_navios(self):
        
        if self.humano:
            self._posicionamento_humano()
        else:
            self._posicionamento_computador()

    def _posicionamento_humano(self):
        print(f"\n{self.nome}, hora de posicionar sua frota!")

        for navio in self.navios:
            posicionado = False

            while not posicionado:
                
                Terminal.exibir_cabecalho(self.nome, f"Posicionando: {navio.nome}")
                self.tabuleiro.exibir(mostrar_navios=True)

                if self.status_atual:
                    print(f"\n📢 {self.status_atual}")
                    self.status_atual = ""

                print(f"\nNavio atual: {navio.nome} (Tamanho: {navio.tamanho})")
                
                coordenada = input("Digite a coordenada inicial (ex: A1): ").strip().upper()
                orientacao = input("Orientação ([H]orizontal ou [V]ertical): ").strip().lower()

                if orientacao not in ['h', 'v']:
                    self.status_atual = "Erro: Use 'h' para horizontal ou 'v' para vertical."
                    continue

                sucesso = self.tabuleiro.posicionar_navio(
                    navio, 
                    coordenada, 
                    horizontal=(orientacao == 'h')
                )

                if sucesso:
                    posicionado = True
                else:
                    self.status_atual = "Posição inválida, tamanho incorreto ou obstruído."

    def _posicionamento_computador(self):
        
        print(f"{self.name} está organizando a frota...")

        for navio in self.navios:
            posicionado = False

            while not posicionado:

                letra = chr(ord('A') + random.randint(0, self.tabuleiro.tamanho - 1))
                numero = random.randint(1, self.tabuleiro.tamanho)
                coordenada = f"{letra}{numero}"
                
                horizontal = random.choice([True, False])

                posicionado = self.tabuleiro.posicionar_navio(navio, coordenada, horizontal)

        print(f"Frota do {self.nome} está pronta para o combate!")

    def fazer_ataque(self, tabuleiro_oponente: Tabuleiro) -> str:
        if self.humano:
            return self._ataque_humano(tabuleiro_oponente)
        else:
            return self._ataque_ia(tabuleiro_oponente)

    def _ataque_humano(self, tabuleiro_oponente: Tabuleiro) -> str:

        while True:
            alvo = input("\n🎯 Coordenada do ataque (ex: B5): ").strip().upper()
            
            linha, coluna = tabuleiro_oponente._converter_coordenadas(alvo)
            
            if linha == -1:
                print("❌ Coordenada inválida!")
                continue
            
            if tabuleiro_oponente.disparos[linha][coluna] in ["X", "O"]:
                print("⚠️ Você já disparou nessa posição!")
                continue
                
            return alvo

    def _ataque_ia(self, tabuleiro_oponente: Tabuleiro) -> str:

        while True:
            letra = chr(ord('A') + random.randint(0, tabuleiro_oponente.tamanho - 1))
            numero = random.randint(1, tabuleiro_oponente.tamanho)
            coordenada = f"{letra}{numero}"
            
            linha, coluna = tabuleiro_oponente._converter_coordenadas(coordenada)
            if tabuleiro_oponente.disparos[linha][coluna] == "~":
                print(f"{self.nome} disparou em {coordenada}!")
                return coordenada