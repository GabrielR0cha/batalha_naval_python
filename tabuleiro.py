from typing import List, Optional, Tuple
from navio import Navio
from terminal import Terminal

class Tabuleiro:
    
    def __init__(self, tamanho: int = 10):
        self.tamanho = min(tamanho, 26)
        self.grade: List[List[Optional[Navio]]] = [[None for _ in range(self.tamanho)] for _ in range(self.tamanho)]
        self.disparos: List[List[str]] = [["~" for _ in range(self.tamanho)] for _ in range(self.tamanho)] 
        

    def _converter_coordenadas(self, coordenada_str: str) -> Tuple[int, int]:
        """Converte coordenadas como 'A1' para tuplas de índice (0, 0)."""
        try:
            letra = coordenada_str[0].upper()
            # Corrige a conversão da coluna para ser baseada em 0
            coluna = int(coordenada_str[1:]) - 1
            linha = ord(letra) - ord('A')
            
            if 0 <= linha < self.tamanho and 0 <= coluna < self.tamanho:
                return linha, coluna
            return -1, -1
        
        except (ValueError, IndexError):
            return -1, -1

    def posicionar_navio(self, navio: Navio, coordenada: str, horizontal: bool) -> bool:
        linha, coluna = self._converter_coordenadas(coordenada)
        
        if self._pode_posicionar(navio, linha, coluna, horizontal):
            navio.coordenadas = []
            for i in range(navio.tamanho):
                r, c = (linha, coluna + i) if horizontal else (linha + i, coluna)
                self.grade[r][c] = navio
                navio.coordenadas.append((r, c))
            return True
        return False

    def _pode_posicionar(self, navio: Navio, linha: int, coluna: int, horizontal: bool) -> bool:
        if linha == -1 or coluna == -1:
            return False
            
        if horizontal:
            if coluna + navio.tamanho > self.tamanho:
                return False
            espacos = [self.grade[linha][coluna + i] for i in range(navio.tamanho)]
        else:
            if linha + navio.tamanho > self.tamanho:
                return False
            espacos = [self.grade[linha + i][coluna] for i in range(navio.tamanho)]
            
        return all(espaco is None for espaco in espacos)

    def receber_ataque(self, coordenada: str) -> str:
        linha, coluna = self._converter_coordenadas(coordenada)
        
        if linha == -1:
            return "invalido"

        if self.disparos[linha][coluna] in ['X', 'O']:
            return "repetido"

        alvo = self.grade[linha][coluna]
        if alvo:
            alvo.receber_dano() 
            self.disparos[linha][coluna] = 'X'
            return "acertou"
        else:
            self.disparos[linha][coluna] = 'O'
            return "errou"

    def todos_navios_afundados(self) -> bool:
        for linha in self.grade:
            for celula in linha:
                if celula and not celula.foi_afundado():
                    return False
        return True

    def gerar_linhas_tabuleiro(self, mostrar_navios: bool = False) -> List[str]:
        """
        Gera uma lista de strings representando o tabuleiro.
         crucialmente, todas as strings retornadas têm a mesma largura visual.
        """
        linhas_formatadas = []
        largura_celula = 3  # Espaço para cada célula, ex: ' ~ '
        
        # Gera o cabeçalho numérico (1, 2, 3...)
        # Prefix "    " (4 espaços) para alinhar com "A | "
        header = "    " 
        for i in range(1, self.tamanho + 1):
            header += str(i).ljust(largura_celula)
        linhas_formatadas.append(header)
        
        # Gera as linhas do tabuleiro
        for r_idx, linha_disparos in enumerate(self.disparos):
            letra_linha = chr(ord('A') + r_idx)
            # "A | " tem 4 caracteres
            linha_str = f"{letra_linha.ljust(2)}| "
            
            for c_idx, status in enumerate(linha_disparos):
                char = ''
                cor = ''
                
                if mostrar_navios and self.grade[r_idx][c_idx] is not None and status != 'X':
                    char = 'N'
                    cor = Terminal.GREEN
                elif status == '~':
                    char = '~'
                    cor = Terminal.BLUE
                elif status == 'X':
                    char = 'X'
                    cor = Terminal.RED_BRIGHT
                elif status == 'O':
                    char = 'O'
                    cor = Terminal.WHITE
                else:
                    char = status
                    cor = Terminal.RESET
                
                # Usa ljust para alinhar o caractere à esquerda dentro da célula de 3 espaços
                linha_str += f"{cor}{char.ljust(largura_celula)}{Terminal.RESET}"
            
            linhas_formatadas.append(linha_str)
        return linhas_formatadas


    def exibir(self, mostrar_navios: bool = False):
        """Método de conveniência que imprime o tabuleiro na tela."""
        linhas = self.gerar_linhas_tabuleiro(mostrar_navios)
        for linha in linhas:
            print(linha)

    def obter_navio_em(self, coordenada: str) -> Optional[Navio]:
        linha, coluna = self._converter_coordenadas(coordenada)
        if linha != -1:
            return self.grade[linha][coluna]
        return None
    
