from abc import ABC, abstractmethod

class Navio(ABC):

    def __init__(self, nome: str, tamanho: int):
        self.nome = nome
        self.tamanho = tamanho
        self.acertos = 0
        self.afundado = False
        self.coordenadas = []

    def receber_dano(self):
        
        if self.acertos < self.tamanho:
            self.acertos += 1
        
        if self.acertos >= self.tamanho:
            self.afundado = True

    def foi_afundado(self) -> bool:
        return self.afundado

    def __repr__(self) -> str:
        status = "Afundado" if self.afundado else "Ativo"
        return f"{self.nome} (Tamanho: {self.tamanho}, Acertos: {self.acertos}, Status: {status})"


class Contratorpedeiro(Navio):
    def __init__(self):
        super().__init__("Contratorpedeiro", 2)

class Submarino(Navio):
    def __init__(self):
        super().__init__("Submarino", 3)

class Cruzador(Navio):
    def __init__(self):
        super().__init__("Cruzador", 3)

class Encouracado(Navio):
    def __init__(self):
        super().__init__("Encouraçado", 4)

class PortaAvioes(Navio):
    def __init__(self):
        super().__init__("Porta-aviões", 5)