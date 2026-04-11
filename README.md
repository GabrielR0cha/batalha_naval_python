# Batalha Naval - Python

Este projeto é uma implementação interativa e modular do clássico jogo **Batalha Naval**, desenvolvida em Python. A aplicação utiliza conceitos avançados de Programação Orientada a Objetos (POO) e suporta partidas tanto contra uma Inteligência Artificial quanto contra outros jogadores via rede local (LAN).

## 🚀 Funcionalidades

- **Interface CLI Colorida:** Renderização rica no terminal utilizando a biblioteca `colorama`, com suporte a emojis e alinhamento dinâmico.
- **Modo Single Player:** Enfrente uma IA com lógica de posicionamento e ataque pseudoaleatório.
- **Modo Multiplayer (LAN):** Partidas em rede local utilizando Sockets TCP/IP e um protocolo customizado de comunicação para garantir a integridade dos dados.
- **Arquitetura MVC:** Separação clara entre lógica de domínio, controle de jogo e interface de usuário.

## 🛠️ Pré-requisitos

- Python 3.12 ou superior.
- Sistema Operacional: Linux, macOS ou Windows.

## 🔧 Configuração do Ambiente

Siga os passos abaixo para preparar o ambiente de execução:

1. **Criar o ambiente virtual (venv):**
   ```bash
   python -m venv venv
   ```

2. **Ativar o ambiente virtual:**
   - **Linux/macOS:**
     ```bash
     source venv/bin/activate
     ```
   - **Windows:**
     ```bash
     .\venv\Scripts\activate
     ```

3. **Instalar as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Como Jogar

Com o ambiente virtual ativado, inicie o jogo executando o módulo principal:

```bash
python src/main.py
```

### Modos de Operação:
1. **Jogar contra o Computador:** Desafio solo contra a máquina.
2. **Jogar contra um Amigo (LAN):**
   - **Hospedar:** Exibe seu IP local para que o oponente possa se conectar.
   - **Conectar:** Solicita o IP do anfitrião para iniciar a batalha.

## 🚢 Regras e Frota

O objetivo é afundar toda a frota inimiga antes que a sua seja destruída. Cada jogador possui as seguintes embarcações:

| Embarcação | Tamanho (Células) |
| :--- | :---: |
| Porta-aviões | 5 |
| Encouraçado | 4 |
| Cruzador | 3 |
| Submarino | 3 |
| Contratorpedeiro | 2 |

## 📁 Estrutura de Arquivos

- `src/main.py`: Ponto de entrada e gerenciamento de rede.
- `src/jogo.py`: Orquestrador da lógica de turnos e estados da partida.
- `src/jogador.py`: Define o comportamento do jogador humano e da IA.
- `src/tabuleiro.py`: Gerencia a grade espacial, colisões e disparos.
- `src/navio.py`: Classes base e especializadas para as embarcações.
- `src/network.py`: Protocolo de comunicação de baixo nível para rede.
- `src/terminal.py`: Utilitários de renderização e interface CLI.

---
**Desenvolvido por:** Gabriel Gonçalves da Rocha (2026)
**Instituição:** Universidade Tuiuti do Paraná
