import pygame
from core.settings import AZUL, BRANCO, largura, altura

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 21, 32)
        self.velocidade = 4
        self.vel_x = 0
        self.vel_y = 0

        '''load imagem'''
        try:
            self.image_original = pygame.image.load('assets/images/playersprite.png')
            self.image = pygame.transform.scale(self.image_original, (self.rect.width, self.rect.height))
        except pygame.error:
            print("Imagem não encontrada")
            self.image = None


    def desenhar(self, superficie):
        if self.image:
            superficie.blit(self.image, self.rect)
        else:
            pygame.draw.rect(superficie, AZUL, self.rect, border_radius=4)
            pygame.draw.rect(superficie, BRANCO, self.rect, 1, border_radius=4)


    def processar_entradas(self, teclas):
        '''selecionar teclas e velocidade'''
        self.vel_x = 0
        self.vel_y = 0

        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            self.vel_x = -self.velocidade
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            self.vel_x = self.velocidade
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            self.vel_y = -self.velocidade
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            self.vel_y = self.velocidade

    def mover_colidir(self, paredes):
        '''mover sem enganchar'''
        '''horizontal'''
        self.rect.x += self.vel_x
        for obstaculo in paredes:
            target_rect = obstaculo if isinstance(obstaculo, pygame.Rect) else getattr(obstaculo, 'rect', None)
            if target_rect and self.rect.colliderect(target_rect):
                if self.vel_x > 0: # pra direita
                    self.rect.right = target_rect.left
                elif self.vel_x < 0: # pra esquerda
                    self.rect.left = target_rect.right

        '''vertical'''
        self.rect.y += self.vel_y
        for obstaculo in paredes:
            target_rect = obstaculo if isinstance(obstaculo, pygame.Rect) else getattr(obstaculo, 'rect', None)
            if target_rect and self.rect.colliderect(target_rect):
                if self.vel_y > 0: # pra baixo
                    self.rect.bottom = target_rect.top
                elif self.vel_y < 0: # pra cima
                    self.rect.top = target_rect.bottom

    def atualizar(self, teclas, paredes):
        self.processar_entradas(teclas)
        self.mover_colidir(paredes)













