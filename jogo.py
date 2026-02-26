import time
from jogador import Jogador
from tabuleiro import Tabuleiro
from terminal import Terminal # Importando a nova classe
import network # network traduzido

class Jogo:

    def __init__(self, modo="pvc"):
        self.modo = modo
        self.jogador = Jogador("Jogador 1", humano=True)
        self.mensagem_status = "Bem-vindo ao combate!"
        
        if self.modo == "pvc":
            self.computador = Jogador("Computador", humano=False)
        else:
            self.tabuleiro_oponente = Tabuleiro()  

    def configurar(self):
        
        Terminal.limpar()
        print("\n--- Configurando o Jogo de Batalha Naval ---")

        self.jogador.posicionar_navios()
        
        if self.modo == "pvc":
            self.computador.posicionar_navios()

    def jogar_vs_computador(self):
        atacante = self.jogador
        
        while True:
            defensor = self.computador if atacante == self.jogador else self.jogador
            
            Terminal.exibir_cabecalho(atacante.nome, self.mensagem_status)
            self.exibir_tabuleiros(mostrar_navios_oponente=False)
            
            if atacante.humano:
                coordenada = atacante.fazer_ataque(defensor.tabuleiro)

            else:
                print(f"\n{atacante.nome} pensando...")

                time.sleep(1)
                coordenada = atacante.fazer_ataque(defensor.tabuleiro)

            resultado = defensor.tabuleiro.receber_ataque(coordenada)

            if resultado == "acertou":

                navio = defensor.tabuleiro.obter_navio_em(coordenada)

                if navio and navio.foi_afundado():
                    self.mensagem_status = f"🔥 BUM! {atacante.nome} AFUNDOU o {navio.nome}!"
                else:
                    self.mensagem_status = f"💥 FOGO! {atacante.nome} acertou um navio!"

            elif resultado == "errou":
                self.mensagem_status = f"🌊 ÁGUA! {atacante.nome} errou o tiro."

            elif resultado == "repetido":
                self.mensagem_status = "⚠️ Posição já atacada! Tente novamente."

                continue 

            if defensor.tabuleiro.todos_navios_afundados():
                Terminal.exibir_cabecalho(atacante.nome, f"🏆 VITÓRIA! {atacante.nome} VENCEU!")
                self.exibir_tabuleiros(mostrar_navios_oponente=True)
                break
            
            atacante = defensor
            time.sleep(1.5)

    def jogar_multiplayer(self, conexao, eh_host):
        print("\n--- Jogo Online Iniciado! ---")
        meu_turno = eh_host

        while True:
            self.exibir_tabuleiros(mostrar_navios_oponente=False)
            
            if meu_turno:
                print("\n--- SEU TURNO ---")
                coordenada = self.jogador.fazer_ataque(self.tabuleiro_oponente)
                
                print(f"Enviando ataque para {coordenada}...")
                network.enviar_dados(conexao, {"acao": "ataque", "coords": coordenada})

                print("Aguardando resposta do oponente...")
                resposta = network.receber_dados(conexao)
                
                if not resposta:
                    print("Oponente desconectou.")
                    break

                linha, coluna = self.tabuleiro_oponente._converter_coordenadas(coordenada)
                if resposta["resultado"] == "errou":
                    self.tabuleiro_oponente.disparos[linha][coluna] = "O"
                    print("ÁGUA!")
                else:
                    self.tabuleiro_oponente.disparos[linha][coluna] = "X"
                    if resposta["resultado"] == "afundou":
                        print(f"AFUNDOU! Você destruiu o {resposta.get('nome_navio', 'navio')} deles!")
                    else:
                        print("FOGO! Alvo atingido.")

                if resposta.get("vitoria"):
                    print("\n--- VITÓRIA! Você venceu a batalha! ---")
                    break

            else:
                print("\n--- TURNO DO OPONENTE ---")
                print("Aguardando o tiro inimigo...")
                dados_ataque = network.receber_dados(conexao)
                
                if not dados_ataque or dados_ataque.get("acao") != "ataque":
                    print("Erro de conexão com o oponente.")
                    break

                coord_inimiga = dados_ataque["coords"]
                print(f"Oponente atacou em {coord_inimiga}!")
                
                status = self.jogador.tabuleiro.receber_ataque(coord_inimiga)
                navio_alvo = self.jogador.tabuleiro.obter_navio_em(coord_inimiga)

                resposta = {"resultado": "errou"}
                if status == "acertou":
                    if navio_alvo.foi_afundado():
                        resposta = {"resultado": "afundou", "nome_navio": navio_alvo.nome}
                    else:
                        resposta = {"resultado": "acertou"}

                if self.jogador.tabuleiro.todos_navios_afundados():
                    resposta["vitoria"] = True
                    
                network.enviar_dados(conexao, resposta)

                if resposta.get("vitoria"):
                    self.exibir_tabuleiros(mostrar_navios_oponente=True)
                    print("\n--- DERROTA! Sua frota foi dizimada. ---")
                    break

            meu_turno = not meu_turno

    def exibir_tabuleiros(self, mostrar_navios_oponente=False):
    
        print("\n" + " SEU TABULEIRO ".center(45, "░"))
        self.jogador.tabuleiro.exibir(mostrar_navios=True)
        
        print("\n" + " TABULEIRO DO OPONENTE ".center(45, "░"))
        if self.modo == "pvc":
            self.computador.tabuleiro.exibir(mostrar_navios=mostrar_navios_oponente)
        else:
            self.tabuleiro_oponente.exibir(mostrar_navios=mostrar_navios_oponente)
        print("=" * 50)