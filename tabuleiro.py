from typing import List, Optional, Tuple
from navio import Navio

class Tabuleiro:
    
    def __init__(self, tamanho: int = 10):
        self.tamanho = min(tamanho, 26)
        self.grade: List[List[Optional[Navio]]] = [[None for _ in range(self.tamanho)] for _ in range(self.tamanho)]
        self.disparos: List[List[str]] = [["~" for _ in range(self.tamanho)] for _ in range(self.tamanho)] 
        

    def _converter_coordenadas(self, coordenada_str: str) -> Tuple[int, int]:
        try:
            letra = coordenada_str[0].upper()
            linha = ord(letra) - ord('A')

            coluna = int(coordenada_str[1:]) - 1
            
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

    def exibir(self, mostrar_navios: bool = False):

        print("\n    " + " ".join([f"{i+1:<2}" for i in range(self.tamanho)]))
        print("  " + "---" * self.tamanho)
        
        for r_idx, linha_disparos in enumerate(self.disparos):
            letra_linha = chr(ord('A') + r_idx)
            elementos_exibicao = []
            
            for c_idx, status in enumerate(linha_disparos):

                if mostrar_navios and self.grade[r_idx][c_idx] is not None and status != 'X':
                    elementos_exibicao.append('N ')
                else:
                    elementos_exibicao.append(status + ' ')
            
            print(f"{letra_linha} | " + " ".join(elementos_exibicao))

    def obter_navio_em(self, coordenada: str) -> Optional[Navio]:
        linha, coluna = self._converter_coordenadas(coordenada)

        if linha != -1:
            return self.grade[linha][coluna]
        return None
    
