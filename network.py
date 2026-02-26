import socket
import pickle

# Configurações de Protocolo
CABECALHO = 64  # Tamanho fixo para informar o tamanho da mensagem
FORMATO = 'utf-8'

def enviar_dados(conexao, dados):
    """
    Serializa os dados em Python e os envia via socket com um cabeçalho de tamanho.
    """
    try:
        dados_serializados = pickle.dumps(dados)
        tamanho_dados = len(dados_serializados)
        
        # Prepara o cabeçalho (o tamanho dos dados formatado em 64 bytes)
        cabecalho_envio = bytes(f"{tamanho_dados:<{CABECALHO}}", FORMATO)
        
        # Envia o cabeçalho seguido dos dados reais
        conexao.sendall(cabecalho_envio + dados_serializados)
    except Exception as e:
        print(f"Erro ao enviar dados: {e}")

def receber_dados(conexao):
    """
    Recebe o cabeçalho, descobre o tamanho da mensagem e lê o conteúdo completo.
    """
    try:
        # Primeiro, lê o cabeçalho para saber o tamanho do pacote vindo aí
        cabecalho_recebido = conexao.recv(CABECALHO).decode(FORMATO)
        
        if not cabecalho_recebido:
            return None  # Conexão encerrada pelo outro lado

        tamanho_mensagem = int(cabecalho_recebido)
        mensagem_completa = b''
        bytes_recebidos = 0
        
        # Garante que leremos exatamente a quantidade de bytes informada no cabeçalho
        while bytes_recebidos < tamanho_mensagem:
            # Lê em pedaços (chunks) de até 4096 bytes para maior eficiência
            chunk = conexao.recv(min(tamanho_mensagem - bytes_recebidos, 4096))
            if not chunk:
                return None
            mensagem_completa += chunk
            bytes_recebidos += len(chunk)
            
        # Desserializa o objeto Python de volta ao formato original
        return pickle.loads(mensagem_completa)
        
    except (ConnectionResetError, ValueError, Exception) as e:
        print(f"Erro ao receber dados: {e}")
        return None