import sys
import os

if getattr(sys, 'frozen', False):
    caminho_recursos = getattr(sys, '_MEIPASS', os.path.dirname(sys.executable))
    os.chdir(caminho_recursos)

from core.settings import largura, altura, FPS
from game.game_manager import GameManager
import pygame

def obter_caminho_recurso(caminho_relativo):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, caminho_relativo)

def main():
    pygame.init()
    try:
        caminho_icone = obter_caminho_recurso("assets/images/icone.png")
        icone = pygame.image.load(caminho_icone)
        pygame.display.set_icon(icone)
    except pygame.error:
        print("[Aviso] Não foi possível carregar o ícone da janela.")

    tela = pygame.display.set_mode((largura, altura))
    pygame.display.set_caption("Code Escape - Menu Inicial")
    relogio = pygame.time.Clock()

    manager = GameManager()

    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            manager.processar_eventos(evento)

        manager.atualizar()
        manager.desenhar(tela)

        pygame.display.flip()
        relogio.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
