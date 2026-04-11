import socket
from jogo import Jogo
from terminal import Terminal

def obter_ip_local():

    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Não precisa ser um IP real, serve apenas para identificar a interface ativa
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def menu_pvp():

    Terminal.exibir_cabecalho("JOGADOR VS JOGADOR")
    
    while True:
        escolha = input(
            "1. Hospedar Partida (Server)\n"
            "2. Entrar em Partida (Client)\n"
            "Escolha uma opção: "
        ).strip()
        
        if escolha in ["1", "2"]:
            break
        print("Opção inválida.")

    porta = 12345
    conexao = None
    sou_anfitriao = False

    if escolha == "1":

        ip_host = obter_ip_local()
        print(f"\nIniciando servidor em {ip_host} na porta {porta}")
        print("Aguardando oponente se conectar...")
        
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:

            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((ip_host, porta))
            server_socket.listen(1)
            conexao, endereco = server_socket.accept()

            print(f"Oponente conectado! Endereço: {endereco}")

            sou_anfitriao = True

        except Exception as e:
            print(f"Erro ao hospedar: {e}")
            server_socket.close()
            return
    else:
        
        ip_host = input("Digite o endereço IP do anfitrião: ").strip()
        try:
            conexao = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            conexao.connect((ip_host, porta))
            print("Conectado ao oponente com sucesso!")
        except Exception as e:
            print(f"Não foi possível conectar: {e}")
            return
    
    if conexao:
        try:
            jogo = Jogo(modo="pvp")
            jogo.configurar()
            jogo.jogar_multiplayer(conexao, sou_anfitriao)
        finally:
            conexao.close()
            print("Conexão encerrada.")

def main():
    
    Terminal.exibir_cabecalho("BATALHA NAVAL")
    
    while True:

        Terminal.exibir_cabecalho("MENU PRINCIPAL")
        
        opcao = input(
            "1. Jogar contra o Computador\n"
            "2. Jogar contra um Amigo (LAN)\n"
            "3. Sair\n"
            "Escolha: "
        ).strip()

        if opcao == '1':
            partida = Jogo(modo="pvc")
            partida.configurar()
            partida.jogar_vs_computador()
            
        elif opcao == '2':
            menu_pvp()
            
        elif opcao == '3':
            print("Saindo do jogo... Até a próxima!")
            break
        else:
            print("Opção inválida!")

        continuar = input("\nDeseja voltar ao menu principal? (s/n): ").lower().strip()
        if continuar != "s":
            print("Obrigado por jogar!")
            break

if __name__ == "__main__":
    main()