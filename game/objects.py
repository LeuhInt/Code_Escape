import pygame
from core.settings import VERDE, AMARELO, AZUL, BRANCO, largura, CINZA_ESCURO


class Door:
    def __init__(self, x, y, pasta_porta='Door 1', total_frames=27):
        self.frames = []

        for i in range(1, total_frames + 1):
            caminho_padrao = f'assets/images/Doors/{pasta_porta}/{i}.png'
            caminho_prefixo = f'assets/images/Doors/{pasta_porta}/Door {i}.png'

            frame_img = None
            try:
                frame_img = pygame.image.load(caminho_padrao).convert_alpha()
            except pygame.error:
                try:
                    frame_img = pygame.image.load(caminho_prefixo).convert_alpha()
                except pygame.error:
                    try:
                        frame_img = pygame.image.load(f'assets/images/Doors/Door 1/{i}.png').convert_alpha()
                    except pygame.error:
                        break

            if frame_img:
                self.frames.append(frame_img)

        if not self.frames:
            surface_fallback = pygame.Surface((32, 48))
            surface_fallback.fill((0, 0, 255))
            self.frames = [surface_fallback]

        self.frame_atual = 0
        self.imagem = self.frames[self.frame_atual]
        self.rect = self.imagem.get_rect(topleft=(x, y))

        self.aberta = False
        self.animado = False
        self.velocidade = 0.15
        self.contador = 0.0

    def abrir(self):
        if not self.aberta and not self.animado:
            self.animado = True

    def atualizar(self):
        if self.animado:
            self.contador += self.velocidade

            if self.contador >= 1.0:
                self.contador = 0.0
                self.frame_atual += 1

            if self.frame_atual >= len(self.frames) - 1:
                self.frame_atual = len(self.frames) - 1
                self.animado = False
                self.aberta = True

            self.imagem = self.frames[self.frame_atual]

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)


class Computer:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.resolvido = False

        try:
            self.imagem_original = pygame.image.load('assets/images/ibm5150_animated.gif')
            self.imagem = pygame.transform.scale(self.imagem_original, (self.rect.width, self.rect.height))
        except pygame.error:
            print("[Aviso] Imagem do computador não encontrada")
            self.imagem = None

    def desenhar(self, superficie):
        if self.imagem:
            superficie.blit(self.imagem, self.rect)
        else:
            pygame.draw.rect(superficie, AMARELO, self.rect)

        if not self.resolvido:
            pygame.draw.circle(superficie, AMARELO if not self.resolvido else VERDE, (self.rect.right - 5, self.rect.top + 5), 3)


class Note:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 60, 60)

        try:
            self.imagem_original = pygame.image.load('assets/images/Notes3-r.png')
            self.imagem = pygame.transform.scale(self.imagem_original, (self.rect.width, self.rect.height))
        except pygame.error:
            print("[Aviso] Imagem da nota não encontrada")
            self.imagem = None

    def desenhar(self, superficie):
        if self.imagem:
            superficie.blit(self.imagem, self.rect)
        else:
            pygame.draw.rect(superficie, AMARELO, self.rect)


class Wall:
    def __init__(self, x, y, largura_bloco, altura_bloco):
        self.rect = pygame.Rect(x, y, largura_bloco, altura_bloco)

    def desenhar(self, tela):
        pygame.draw.rect(tela, CINZA_ESCURO, self.rect)
        pygame.draw.rect(tela, BRANCO, self.rect, 2)