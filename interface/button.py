import pygame
from core.settings import BRANCO, CINZA_ESCURO, VERDE

class Button:
    def __init__(self, x, y, largura, altura, texto, acao=None, som_click_path='assets/sounds/creatorshome-digital-click-357350.mp3'):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.acao = acao
        self.cor_normal = CINZA_ESCURO
        self.cor_hover = VERDE
        self.fonte = pygame.font.SysFont('Arial', 20)

        '''som'''
        try:
            self.som_click = pygame.mixer.Sound(som_click_path)
            self.som_click.set_volume(0.6)
        except (pygame.error, FileNotFoundError):
            self.som_click = None

    def desenhar(self,superficie):
        pos_mouse = pygame.mouse.get_pos()
        cor_atual = self.cor_hover if self.rect.collidepoint(pos_mouse) else self.cor_normal

        ''' corpo do botão e borda'''
        pygame.draw.rect(superficie, cor_atual, self.rect, border_radius=8)
        pygame.draw.rect(superficie, BRANCO, self.rect, 2, border_radius=8)

        '''texto centralizado'''
        lbl_texto = self.fonte.render(self.texto, True, BRANCO)
        rect_texto = lbl_texto.get_rect(center=self.rect.center)
        superficie.blit(lbl_texto, rect_texto)

    def checar_click(self, evento):
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.rect.collidepoint(evento.pos):
                if self.som_click:
                    self.som_click.play()
                if self.acao:
                    self.acao()