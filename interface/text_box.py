import pygame
from core.settings import largura, altura, BRANCO, AMARELO

class TextBox():
    def __init__(self):
        self.ativo = True
        self.titulo = 'Desafio'
        self.texto = []

        '''janela de texto'''
        self.rect = pygame.Rect(150, 120, largura - 300, altura - 240)
        self.fonte_titulo = pygame.font.SysFont('Courier New', 20, bold=True)
        self.fonte_texto = pygame.font.SysFont('Courier New', 16)

    def abrir(self, titulo='Desafio', texto='' ):
        self.ativo = True
        self.titulo = titulo

        '''texto em linhas'''
        if isinstance(texto, str):
            self.texto = texto.split('\n')
        else:
            self.texto = texto

    def fechar(self):
        self.ativo = False

    def processar_eventos(self, evento):
        if not self.ativo:
            return None

        '''fechar com ESC'''
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                self.fechar()
                return 'FECHAR'
        return None

    def desenhar(self, tela):
        if not self.ativo:
            return

        '''Fundo transparente'''
        overlay = pygame.Surface((largura, altura), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        tela.blit(overlay, (0, 0))

        '''Caixinha'''
        pygame.draw.rect(tela, (35, 30, 25), self.rect, border_radius=10)
        pygame.draw.rect(tela, AMARELO, self.rect, 2, border_radius=10)

        '''Título da Nota'''
        lbl_titulo = self.fonte_titulo.render(f"[ {self.titulo} ]", True, AMARELO)
        tela.blit(lbl_titulo, (self.rect.x + 20, self.rect.y + 20))

        '''Texto'''
        pos_y = self.rect.y + 65
        for linha in self.texto:
            lbl_linha = self.fonte_texto.render(linha, True, BRANCO)
            tela.blit(lbl_linha, (self.rect.x + 25, pos_y))
            pos_y += 26

        '''dica'''
        lbl_fechar = self.fonte_texto.render("Pressione [ESC] para fechar", True, (160, 160, 160))
        tela.blit(lbl_fechar, (self.rect.x + 25, self.rect.bottom - 35))



