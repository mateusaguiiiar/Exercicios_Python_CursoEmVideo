import pygame
import sys
import os
from pygame import mixer


def reproduzir_audio_mp4(ex021.mp4):
    """
    Função para reproduzir o áudio de um arquivo MP4.

    Args:
        caminho_arquivo (str): Caminho para o arquivo MP4
    """
    # Verificar se o arquivo existe
    if not os.path.exists(ex021.mp4):
        print(f"Erro: O arquivo '{ex021.mp4}' não foi encontrado.")
        return False

    # Verificar se o arquivo é um MP4
    if not ex021.mp4.lower().endswith('.mp4'):
        print("Erro: O arquivo selecionado não é um arquivo MP4.")
        return False

    try:
        # Inicializar o mixer do pygame
        pygame.init()
        mixer.init()

        # Carregar e reproduzir o arquivo
        mixer.music.load(ex021.mp4)
        mixer.music.play()

        print(f"Reproduzindo áudio de: {ex021.mp4}")
        print("Pressione Ctrl+C para interromper a reprodução...")

        # Manter o programa rodando enquanto o áudio é reproduzido
        while mixer.music.get_busy():
            pygame.time.Clock().tick(10)

    except pygame.error as e:
        print(f"Erro ao reproduzir o arquivo: {e}")
        return False
    except KeyboardInterrupt:
        print("\nReprodução interrompida pelo usuário.")
    finally:
        # Finalizar o pygame
        mixer.music.stop()
        pygame.quit()

    return True


if __name__ == "__main__":
    # Verificar se o caminho do arquivo foi fornecido como argumento
    if len(sys.argv) < 2:
        print("Uso: python reproduzir_mp4.py [caminho_do_arquivo.mp4]")
        arquivo = input("Digite o caminho do arquivo MP4: ")
    else:
        arquivo = sys.argv[1]

    reproduzir_audio_mp4(arquivo)

