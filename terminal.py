import os
import re
import colorama

class Terminal: 

    colorama.init(autoreset=True)

    BLUE = colorama.Fore.BLUE
    GREEN = colorama.Fore.GREEN
    RED_BRIGHT = colorama.Fore.LIGHTRED_EX
    WHITE = colorama.Fore.WHITE
    CYAN = colorama.Fore.CYAN
    YELLOW = colorama.Fore.YELLOW
    MAGENTA = colorama.Fore.MAGENTA

    BOLD = colorama.Style.BRIGHT
    RESET = colorama.Style.RESET_ALL

    @staticmethod
    def _strip_ansi(text: str) -> str:
        """Remove códigos de escape ANSI de uma string."""
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        return ansi_escape.sub('', text)

    @staticmethod
    def _visual_len(text: str) -> int:
        """Calcula a largura visual de uma string, ignorando códigos ANSI e ajustando para emojis."""
        stripped = Terminal._strip_ansi(text)
        # Emojis costumam estar acima de 0x2600. Símbolos como ■ (0x25A0) são largura 1.
        largura = 0
        for char in stripped:
            if ord(char) > 0x2600: 
                largura += 2
            else:
                largura += 1
        return largura

    @staticmethod
    def limpar():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def exibir_cabecalho(nome_jogador: str, mensagem: str = '', largura: int = 50):
        Terminal.limpar()
        print(f"{Terminal.CYAN}╔{'═' * (largura - 2)}╗")
        print(f"{Terminal.CYAN}║ {Terminal.BOLD}{Terminal.YELLOW}{'BATALHA NAVAL'.center(largura - 4)}{Terminal.RESET}{Terminal.CYAN} ║")
        titulo_jogador = f"Jogador: {nome_jogador}"
        print(f"{Terminal.CYAN}║ {Terminal.YELLOW}{titulo_jogador.center(largura - 4)}{Terminal.RESET}{Terminal.CYAN} ║")
        print(f"{Terminal.CYAN}╚{'═' * (largura - 2)}╝")
        if mensagem:
            # Ajusta largura visual para mensagens com emojis
            msg_vis_len = Terminal._visual_len(mensagem)
            prefix = "> "
            print(f"\n{Terminal.BOLD}{prefix}{mensagem}{Terminal.RESET}")
            print("-" * (msg_vis_len + len(prefix)))

    @staticmethod
    def exibir_separador(texto: str, largura: int = 50):
        print(f"\n {Terminal.CYAN}{texto.center(largura, '─')}{Terminal.RESET}")

    @staticmethod
    def gerar_visual_frota(jogador, mostrar_tudo=True):
        """Gera uma representação visual da frota de um jogador."""
        visual = ""
        for navio in jogador.navios:
            if navio.foi_afundado():
                cor = Terminal.RED_BRIGHT
                simbolo = 'X'
            else:
                cor = Terminal.GREEN
                simbolo = '■'
            
            if mostrar_tudo:
                visual += f"{cor}[{simbolo * navio.tamanho}]{Terminal.RESET} "
            else:
                if navio.foi_afundado():
                     visual += f"{Terminal.RED_BRIGHT}[{'X' * navio.tamanho}]{Terminal.RESET} "
                else:
                     visual += f"{Terminal.WHITE}[{'?' * navio.tamanho}]{Terminal.RESET} "
        return visual

    @staticmethod
    def render_placement_screen(jogador, navio_atual):
        """Renderiza a tela de posicionamento de navios com um tabuleiro centralizado."""
        Terminal.limpar()
        
        linhas_tabuleiro = jogador.tabuleiro.gerar_linhas_tabuleiro(mostrar_navios=True)
        largura_tabuleiro = Terminal._visual_len(linhas_tabuleiro[0])
        
        # Define largura total baseada no tabuleiro ou no mínimo do cabeçalho
        largura_total = max(largura_tabuleiro + 4, 50)
        
        # Cabeçalho do jogo
        Terminal.exibir_cabecalho(jogador.nome, f"Posicionando: {navio_atual.nome} (Tamanho: {navio_atual.tamanho})", largura_total)

        # Título do tabuleiro
        print(f"\n{Terminal.CYAN}{'SEU TABULEIRO'.center(largura_total, '─')}{Terminal.RESET}")
        
        # Imprime as linhas do tabuleiro centralizadas
        padding_tab = (largura_total - largura_tabuleiro) // 2
        for linha in linhas_tabuleiro:
            print(" " * padding_tab + linha)
        print(f"{Terminal.CYAN}{'─' * largura_total}{Terminal.RESET}")

        # Status
        if jogador.status_atual:
            print(f"\n📢 {Terminal.YELLOW}{jogador.status_atual}{Terminal.RESET}")
            jogador.status_atual = ""


    @staticmethod
    def render_game_screen(jogo):
        """Renderiza a tela de jogo completa com tabuleiros lado a lado e painel de info."""
        Terminal.limpar()
        
        linhas_jogador = jogo.jogador.tabuleiro.gerar_linhas_tabuleiro(mostrar_navios=True)
        if jogo.modo == 'pvc':
            linhas_oponente = jogo.computador.tabuleiro.gerar_linhas_tabuleiro(mostrar_navios=False)
        else:
            linhas_oponente = jogo.tabuleiro_oponente.gerar_linhas_tabuleiro(mostrar_navios=False)

        largura_tabuleiro = Terminal._visual_len(linhas_jogador[0])
        # A largura total precisa acomodar dois tabuleiros e as bordas
        largura_total = (largura_tabuleiro * 2) + 7
        
        print(f"{Terminal.CYAN}╔{'═' * (largura_total - 2)}╗")
        print(f"{Terminal.CYAN}║{Terminal.BOLD}{Terminal.YELLOW}{'BATALHA NAVAL'.center(largura_total - 2)}{Terminal.RESET}{Terminal.CYAN}║")
        
        header_jogador = "SEU TABULEIRO".center(largura_tabuleiro)
        header_oponente = "TABULEIRO DO OPONENTE".center(largura_tabuleiro)
        print(f"╠{'═' * (largura_tabuleiro + 2)}╦{'═' * (largura_tabuleiro + 2)}╣")
        print(f"║ {Terminal.BOLD}{Terminal.MAGENTA}{header_jogador}{Terminal.RESET} ║ {Terminal.BOLD}{Terminal.MAGENTA}{header_oponente}{Terminal.RESET} ║")
        print(f"╠{'═' * (largura_tabuleiro + 2)}╬{'═' * (largura_tabuleiro + 2)}╣")
        
        for linha_jog, linha_opo in zip(linhas_jogador, linhas_oponente):
            print(f"{Terminal.CYAN}║ {linha_jog} ║ {linha_opo} ║")

        print(f"╠{'═' * (largura_total - 2)}╣")
        print(f"║ {Terminal.BOLD}{Terminal.YELLOW}{'PAINEL DE INFORMAÇÕES'.center(largura_total - 4)}{Terminal.RESET} ║")
        print(f"╠{'═' * (largura_total - 2)}╣")

        status_line = f"STATUS: {jogo.mensagem_status}"
        padding_status = ' ' * (largura_total - Terminal._visual_len(status_line) - 4)
        print(f"{Terminal.CYAN}║ {Terminal.BOLD}{status_line}{padding_status} ║")

        frota_jog_visual = Terminal.gerar_visual_frota(jogo.jogador, mostrar_tudo=True)
        frota_jog_line = f"SUA FROTA: {frota_jog_visual}"
        padding_frota_jog = ' ' * (largura_total - Terminal._visual_len(frota_jog_line) - 4)
        print(f"{Terminal.CYAN}║ {frota_jog_line}{padding_frota_jog} ║")
        
        if jogo.modo == 'pvc':
            frota_opo_visual = Terminal.gerar_visual_frota(jogo.computador, mostrar_tudo=False)
            frota_opo_line = f"FROTA OPONENTE: {frota_opo_visual}"
            padding_frota_opo = ' ' * (largura_total - Terminal._visual_len(frota_opo_line) - 4)
            print(f"{Terminal.CYAN}║ {frota_opo_line}{padding_frota_opo} ║")

        print(f"╚{'═' * (largura_total - 2)}╝")