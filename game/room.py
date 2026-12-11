import pygame
from pytmx import TiledMap

from core.settings import largura, altura, PRETO, CINZA_ESCURO, AMARELO, VERDE, BRANCO
from game.objects import Computer, Note, Door, Wall
from game.player import Player
from game.map import Map


class Obstacle():
    def __init__(self, x, y, largura, altura):
        self.rect = pygame.Rect(x, y, largura, altura)

    def desenhar(self, superficie):
        pygame.draw.rect(superficie, CINZA_ESCURO, self.rect)


class Room:
    def __init__(self, file="assets/level01.tmx"):
        self.paredes = []
        self.objetos = []
        self.fonte_dicas = pygame.font.SysFont('Arial', 16)

        self.carregar_mapa(file)

    def carregar_mapa(self, file, pasta_porta='Door 1', total_frames=27):
        self.map = Map(file)

        dx, dy = self.map.objetos.get('door', (0, 0))
        cx, cy = self.map.objetos.get('computer', (0, 0))
        nx, ny = self.map.objetos.get('note', (0, 0))

        self.objetos = [
            Door(dx, dy, pasta_porta=pasta_porta, total_frames=total_frames),
            Computer(cx, cy),
            Note(nx, ny)
        ]

        self.contruir_sala()

    def contruir_sala(self):
        espessura = 5

        '''limite da sala/paredes externas'''
        paredes_externas = [
            Obstacle(0, 0, largura, espessura), #'''parede superior'''
            Obstacle(0, altura - espessura , largura, espessura), #'''parede inferior'''
            Obstacle(0, 0, espessura, altura), #'''parede esquerda'''
            Obstacle(largura - espessura, 0, espessura, altura), # '''parede direita'''
        ]

        self.paredes = paredes_externas + self.map.paredes

    def desenhar(self, tela):
        self.map.desenhar(tela)

        '''desenhar objetos'''
        for objeto in self.objetos:
            objeto.desenhar(tela)