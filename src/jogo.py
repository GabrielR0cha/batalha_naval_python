import time
from jogador import Jogador
from tabuleiro import Tabuleiro
from terminal import Terminal
import network

class Jogo:

    def __init__(self, modo="pvc"):
        self.modo = modo
        self.jogador = Jogador("Jogador 1", humano=True)
        self.mensagem_status = "Bem-vindo ao combate!"
        
        if self.modo == "pvc":
            self.computador = Jogador("Computador", humano=False)
        else:
            # Em PVP, o tabuleiro do oponente é uma representação local dos nossos disparos
            self.tabuleiro_oponente = Tabuleiro()  

    def configurar(self):
        Terminal.limpar()
        Terminal.exibir_cabecalho(self.jogador.nome, "CONFIGURANDO FROTA")
        self.jogador.posicionar_navios()
        
        if self.modo == "pvc":
            self.computador.posicionar_navios()

    def jogar_vs_computador(self):
        atacante = self.jogador
        
        while True:
            defensor = self.computador if atacante == self.jogador else self.jogador
            
            # A nova renderização centralizada
            Terminal.render_game_screen(self)
            
            if atacante.humano:
                coordenada = atacante.fazer_ataque(defensor.tabuleiro)
            else:
                print(f"\n{atacante.nome} pensando...")
                time.sleep(1)
                coordenada = atacante.fazer_ataque(defensor.tabuleiro)

            resultado = defensor.tabuleiro.receber_ataque(coordenada)

            # Atualiza a mensagem de status com base no resultado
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

            # Verifica condição de vitória
            if defensor.tabuleiro.todos_navios_afundados():
                self.mensagem_status = f"🏆 VITÓRIA! {atacante.nome} VENCEU A BATALHA!"
                Terminal.render_game_screen(self) # Renderização final
                print("\nFim de jogo!")
                break
            
            # Troca o turno
            atacante = defensor

    def jogar_multiplayer(self, conexao, eh_host):
        meu_turno = eh_host

        while True:
            # Renderiza a tela no início de cada fase do turno
            Terminal.render_game_screen(self)

            if meu_turno:
                print(f"\n{Terminal.BOLD}--- SEU TURNO ---{Terminal.RESET}")
                coordenada = self.jogador.fazer_ataque(self.tabuleiro_oponente)
                
                network.enviar_dados(conexao, {"acao": "ataque", "coords": coordenada})

                self.mensagem_status = "Aguardando resultado do oponente..."
                Terminal.render_game_screen(self) # Atualiza a tela para mostrar o status
                resposta = network.receber_dados(conexao)
                
                if not resposta:
                    self.mensagem_status = "Oponente desconectou."
                    break

                # Atualiza nosso tabuleiro de oponente e a mensagem de status
                linha, coluna = self.tabuleiro_oponente._converter_coordenadas(coordenada)
                if resposta["resultado"] == "errou":
                    self.tabuleiro_oponente.disparos[linha][coluna] = "O"
                    self.mensagem_status = "🌊 ÁGUA! Você errou o tiro."
                else:
                    self.tabuleiro_oponente.disparos[linha][coluna] = "X"
                    if resposta["resultado"] == "afundou":
                        self.mensagem_status = f"🔥 BUM! Você AFUNDOU o {resposta.get('nome_navio', 'navio')}!"
                    else:
                        self.mensagem_status = "💥 FOGO! Você acertou um navio!"

                if resposta.get("vitoria"):
                    self.mensagem_status = "🏆 VITÓRIA! Você venceu a batalha!"
                    Terminal.render_game_screen(self)
                    print("\nFim de jogo!")
                    break

            else:
                print(f"\n{Terminal.BOLD}--- TURNO DO OPONENTE ---{Terminal.RESET}")
                self.mensagem_status = "Aguardando o tiro inimigo..."
                Terminal.render_game_screen(self)
                dados_ataque = network.receber_dados(conexao)
                
                if not dados_ataque or dados_ataque.get("acao") != "ataque":
                    self.mensagem_status = "Erro de conexão com o oponente."
                    break

                coord_inimiga = dados_ataque["coords"]
                self.mensagem_status = f"Oponente atacou em {coord_inimiga}!"
                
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
                    self.mensagem_status = "DEFEAT! Sua frota foi dizimada."
                    Terminal.render_game_screen(self)
                    print("\nFim de jogo!")
                    break

            meu_turno = not meu_turno