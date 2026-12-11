import pygame
import sys
import math

from challenges.level01 import Level01Challenge
from challenges.level02 import Level02Challenge
from challenges.level03 import Level03Challenge
from challenges.level04 import Level04Challenge
from challenges.level05 import Level05Challenge

from core.settings import largura, altura, PRETO, BRANCO, AZUL, VERDE, AMARELO, VERMELHO, HudControles
from game.objects import Computer, Note, Door
from interface.button import Button
from game.room import Room
from game.player import Player
from interface.terminal import Terminal
from interface.text_box import TextBox



class GameManager:
    def __init__(self):
        self.estado = 'MENU'
        self.fonte_titulo = pygame.font.SysFont('Dune Rise', 42, bold=True)
        self.fonte_sub = pygame.font.SysFont('Venus Rising', 34)
        self.fonte_texto = pygame.font.SysFont("consolas", 16)
        self.terminal = Terminal()
        self.porta_desbloqueada = False
        self.text_box = TextBox()
        self.hud = HudControles()

        '''Controle de Níveis'''
        self.nivel_atual = 1
        self.desafio_fase = None
        self.sala_atual = Room()

        self.botoes_menu = []
        self.botoes_creditos = []

        '''Música de fundo'''
        self.iniciar_musica()

        '''texto'''
        self.mensagem_tela = ""
        self.tempo_mensagem = 0

        '''Botões da tela inicial'''
        largura_btn, altura_btn = 220, 50
        x_btn = (largura - largura_btn) // 2

        self.botoes_menu = [
            Button(x_btn, 240, largura_btn, altura_btn, 'Start Game', self.iniciar_jogo),
            Button(x_btn, 300, largura_btn, altura_btn, 'Select Level', self.niveis),
            Button(x_btn, 360, largura_btn, altura_btn, 'Tutorial', self.tutorial_jogo),
            Button(x_btn, 420, largura_btn, altura_btn, 'End Game', self.sair_jogo)
        ]

        '''Botões da Tela de Seleção de Níveis (1 a 5)'''
        self.botoes_niveis = []
        largura_fase, altura_fase = 60, 60
        espacamento = 20
        total_largura = (5 * largura_fase) + (4 * espacamento)
        x_inicio = (largura - total_largura) // 2
        y_fase = 280

        for i in range(1, 6):
            x_pos = x_inicio + (i - 1) * (largura_fase + espacamento)
            btn = Button(
                x_pos, y_fase, largura_fase, altura_fase,
                str(i),
                lambda n=i: self.selecionar_nivel(n)
            )
            self.botoes_niveis.append(btn)

        '''imagens'''
        self.back_menu = pygame.image.load('assets/images/back.png').convert()
        self.back_menu = pygame.transform.scale(self.back_menu, (largura, altura))

        self.back_level = pygame.image.load('assets/images/back2.png').convert()
        self.back_level = pygame.transform.scale(self.back_level, (largura, altura))


        self.carregar_nivel()

    def iniciar_musica(self):
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
            pygame.mixer.music.load('assets/sounds/orchestral-suspense-loop-3.mp3')
            pygame.mixer.music.set_volume(0.5)
            pygame.mixer.music.play(-1, 0.0)
        except pygame.error:
            print('Arquivo de áudio não encontrado')

    def iniciar_jogo(self):
        self.nivel_atual = 1
        self.carregar_nivel()
        self.estado = 'JOGANDO'

    def niveis(self):
        self.estado = 'NIVEIS'

    def selecionar_nivel(self, nivel):
        self.nivel_atual = nivel
        self.carregar_nivel()
        self.estado = 'JOGANDO'

    def tutorial_jogo(self):
        self.estado = 'TUTORIAL'

    def sair_jogo(self):
        pygame.quit()
        sys.exit()

    def voltar_menu(self):
        self.nivel_atual = 1
        self.estado = 'MENU'

    def processar_eventos(self, evento):
        if self.estado in ("JOGANDO", "TERMINAL", "NOTA"):
            terminal_aberto = getattr(self, "terminal", None) and self.terminal.ativo
            if self.hud.processar_eventos(evento, terminal_ativo=terminal_aberto):
                return

        if self.estado == 'MENU':
            for botao in self.botoes_menu:
                botao.checar_click(evento)

        elif self.estado == 'NIVEIS':
            for botao in self.botoes_niveis:
                botao.checar_click(evento)
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                self.estado = 'MENU'

        elif self.estado == 'CREDITOS':
            for botao in self.botoes_creditos:
                botao.checar_click(evento)
            if evento.type == pygame.KEYDOWN and evento.key in [pygame.K_ESCAPE, pygame.K_SPACE, pygame.K_RETURN]:
                self.voltar_menu()

        elif self.estado == 'NOTA':
            resultado = self.text_box.processar_eventos(evento)
            if resultado == 'FECHAR':
                self.estado = 'JOGANDO'

        elif self.estado == 'TERMINAL':
            resultado = self.terminal.processar_eventos(evento)
            if resultado == 'FECHAR':
                self.estado = 'JOGANDO'
            elif resultado == 'SUBMETER':
                texto_digitado = self.terminal.obter_texto()
                if self.desafio_fase and self.desafio_fase.validar_resposta(texto_digitado):
                    self.porta_desbloqueada = True
                    self.terminal.exibir_feedback(">> ACESSO CONCEDIDO! Porta desbloqueada.", sucesso=True)
                    for objeto in self.sala_atual.objetos:
                        if isinstance(objeto, Door):
                            objeto.abrir()
                else:
                    erro_detalhe = getattr(self.desafio_fase, "ultimo_erro", "")
                    feedback = (
                        f">> {erro_detalhe}"
                        if erro_detalhe
                        else ">> ERRO DE SINTAXE OU VALOR! Tente novamente."
                    )
                    self.terminal.exibir_feedback(feedback, sucesso=False)

        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE and self.estado in ['JOGANDO', 'TUTORIAL']:
                self.estado = 'MENU'

            elif evento.key == pygame.K_e and self.estado == 'JOGANDO':
                for objeto in self.sala_atual.objetos:
                    area_interacao = objeto.rect.inflate(10, 10)
                    if self.jogador.rect.colliderect(area_interacao):
                        if isinstance(objeto, Computer):
                            dados = self.desafio_fase.desafio_atual
                            resumo = dados.get("resumo_enunciado") or dados.get("instrucao_terminal", "")
                            codigo_ini = dados.get("codigo_inicial", "")

                            self.terminal.abrir(resumo)
                            if codigo_ini:
                                self.terminal.linhas = codigo_ini.split("\n")
                                self.terminal.linha_atual = len(self.terminal.linhas) - 1
                                self.terminal.coluna_atual = len(self.terminal.linhas[-1])

                            self.estado = 'TERMINAL'

                        elif isinstance(objeto, Note):
                            titulo = self.desafio_fase.desafio_atual['titulo']
                            dica = self.desafio_fase.desafio_atual['dica']
                            self.text_box.abrir(titulo=titulo, texto=dica)
                            self.estado = 'NOTA'

                        elif isinstance(objeto, Door):
                            if objeto.aberta:
                                if self.nivel_atual < 5:
                                    self.nivel_atual += 1
                                    self.carregar_nivel()
                                    self.mensagem_tela = f"Bem-vindo ao Nível {self.nivel_atual}!"
                                    self.tempo_mensagem = 120
                                else:
                                    self.estado = 'CREDITOS'
                            else:
                                self.mensagem_tela = "Porta ainda bloqueada"
                                self.tempo_mensagem = 120

    def atualizar(self):
        if not pygame.mixer.music.get_busy():
            try:
                pygame.mixer.music.play(-1, 0.0)
            except pygame.error:
                pass

        if self.estado == 'TERMINAL' and not self.terminal.ativo:
            self.estado = 'JOGANDO'

        for objeto in self.sala_atual.objetos:
            if isinstance(objeto, Door):
                objeto.atualizar()

        if self.estado == 'JOGANDO':
            teclas = pygame.key.get_pressed()
            obstaculos = self.sala_atual.paredes + self.sala_atual.objetos
            self.jogador.atualizar(teclas, obstaculos)

    def desenhar(self, tela):
        if self.estado == 'MENU':
            tela.blit(self.back_menu, (0, 0))
            lbl_titulo = self.fonte_titulo.render('CODE ESCAPE', True, VERDE)
            rect_titulo = lbl_titulo.get_rect(center=(largura // 2, 140))
            tela.blit(lbl_titulo, rect_titulo)

            lbl_sub = self.fonte_sub.render('run to learn', True, BRANCO)
            rect_sub = lbl_sub.get_rect(center=(largura // 2, 190))
            tela.blit(lbl_sub, rect_sub)

            for botao in self.botoes_menu:
                botao.desenhar(tela)

        elif self.estado == 'NIVEIS':
            tela.blit(self.back_menu, (0, 0))

            lbl_titulo = self.fonte_titulo.render('SELECIONE O NÍVEL', True, AMARELO)
            rect_titulo = lbl_titulo.get_rect(center=(largura // 2, 140))
            tela.blit(lbl_titulo, rect_titulo)

            for botao in self.botoes_niveis:
                botao.desenhar(tela)

            lbl_voltar = self.fonte_texto.render("Pressione [ESC] para voltar ao Menu", True, BRANCO)
            rect_voltar = lbl_voltar.get_rect(center=(largura // 2, 450))
            tela.blit(lbl_voltar, rect_voltar)

        elif self.estado == "TUTORIAL":
            tela.blit(self.back_menu, (0, 0))
            lbl_titulo = self.fonte_titulo.render("COMO JOGAR", True, AMARELO)
            rect_titulo = lbl_titulo.get_rect(center=(largura // 2, 80))
            tela.blit(lbl_titulo, rect_titulo)

            instrucoes = [
                "1. Use [W, A, S, D] ou as [SETAS] para mover o personagem.",
                "2. Aproxime-se dos objetos (portas, computador, quadro de informações).",
                "3. Pressione a tecla [E] para interagir com os objetos e abrir o terminal.",
                "4. Resolva o desafio de código em Python para destravar a saída.",
                "5. Passe de nível completando cada sala da instalação!",
                'Game created by Leuhint.',
                'Proibida a cópia,reprodução ou divulgação sem autorização prévia'
            ]

            y_pos = 180
            for linha in instrucoes:
                lbl_linha = self.fonte_texto.render(linha, True, BRANCO)
                tela.blit(lbl_linha, (100, y_pos))
                y_pos += 45

            lbl_voltar = self.fonte_sub.render("Pressione [ESC] para voltar ao Menu", True, VERDE)
            rect_voltar = lbl_voltar.get_rect(center=(largura // 2, 500))
            tela.blit(lbl_voltar, rect_voltar)

        elif self.estado == "CREDITOS":
            tela.blit(self.back_menu, (0, 0))
            lbl_titulo = self.fonte_titulo.render("PARABENS", True, AMARELO)
            rect_titulo = lbl_titulo.get_rect(center=(largura // 2, 90))
            tela.blit(lbl_titulo, rect_titulo)

            linhas_creditos = [
                "Você concluiu todos os níveis do CODE ESCAPE!",
                "Sua jornada na programação está apenas começando.",
                "",
                "--- CRÉDITOS ---",
                "Desenvolvimento e Design: Leuhint",
                "Engine: Python & Pygame",
                "",
                "Obrigado por jogar!"
            ]

            y_pos = 180
            for linha in linhas_creditos:
                lbl_linha = self.fonte_texto.render(linha, True, BRANCO)
                rect_linha = lbl_linha.get_rect(center=(largura // 2, y_pos))
                tela.blit(lbl_linha, rect_linha)
                y_pos += 30

            for botao in self.botoes_creditos:
                botao.desenhar(tela)

            lbl_voltar = self.fonte_texto.render("Pressione [ESC] ou [ESPAÇO] para voltar ao Menu", True, VERDE)
            rect_voltar = lbl_voltar.get_rect(center=(largura // 2, 540))
            tela.blit(lbl_voltar, rect_voltar)

        elif self.estado in ["JOGANDO", 'TERMINAL', 'NOTA']:
            tela.blit(self.back_level, (0, 0))
            self.sala_atual.desenhar(tela)
            self.desenhar_destaques_interativos(tela)
            self.jogador.desenhar(tela)

            lbl_dica = self.fonte_texto.render("Pressione [ESC] para voltar ao Menu", True, BRANCO)
            tela.blit(lbl_dica, (30, altura - 25))

            if self.estado == "JOGANDO":
                for objeto in self.sala_atual.objetos:
                    area_interacao = objeto.rect.inflate(10, 10)
                    if self.jogador.rect.colliderect(area_interacao):
                        lbl_interagir = self.fonte_texto.render("Pressione [E] para interagir", True, AMARELO)
                        rect_interagir = lbl_interagir.get_rect(center=(largura // 2, altura - 50))
                        tela.blit(lbl_interagir, rect_interagir)

            if self.tempo_mensagem > 0:
                self.tempo_mensagem -= 1
                lbl_msg = self.fonte_texto.render(self.mensagem_tela, True, BRANCO)
                rect_msg = lbl_msg.get_rect(center=(largura // 2, altura - 80))
                tela.blit(lbl_msg, rect_msg)

            if self.estado == "TERMINAL":
                self.terminal.desenhar(tela)
            elif self.estado == "NOTA":
                self.text_box.desenhar(tela)

            self.hud.desenhar(tela)

    def carregar_nivel(self):
        self.porta_desbloqueada = False

        if self.nivel_atual == 1:
            caminho_mapa = "assets/level01.tmx"
            pasta_porta = 'Door 1'
            total_frames = 27
            self.desafio_fase = Level01Challenge()
        elif self.nivel_atual == 2:
            caminho_mapa = "assets/level02.tmx"
            pasta_porta = 'Door 2'
            total_frames = 12
            self.desafio_fase = Level02Challenge()
        elif self.nivel_atual == 3:
            caminho_mapa = "assets/level03.tmx"
            pasta_porta = 'Door 3'
            total_frames = 6
            self.desafio_fase = Level03Challenge()
        elif self.nivel_atual == 4:
            caminho_mapa = "assets/level04.tmx"
            pasta_porta = 'Door 4'
            total_frames = 7
            self.desafio_fase = Level04Challenge()
        elif self.nivel_atual == 5:
            caminho_mapa = "assets/level05.tmx"
            pasta_porta = 'Door 5'
            total_frames = 9
            self.desafio_fase = Level05Challenge()
        else:
            caminho_mapa = "assets/level01.tmx"
            pasta_porta = 'Door 1'
            total_frames = 27
            self.desafio_fase = Level01Challenge()

        self.sala_atual.carregar_mapa(caminho_mapa, pasta_porta=pasta_porta, total_frames=total_frames)

        mapa = self.sala_atual.map
        px, py = mapa.objetos.get('player', (100, 100))
        self.jogador = Player(px, py)

    def desenhar_destaques_interativos(self, tela):
        tempo = pygame.time.get_ticks()
        flutuacao = math.sin(tempo * 0.006) * 3
        pulso_alpha = int(140 + 90 * math.sin(tempo * 0.008))

        fonte_tag = pygame.font.SysFont("consolas", 12, bold=True)

        for objeto in self.sala_atual.objetos:
            if not isinstance(objeto, (Note, Computer, Door)):
                continue

            jogador_perto = self.jogador.rect.colliderect(objeto.rect.inflate(14, 14))

            if isinstance(objeto, Note):
                cor = AMARELO
                rotulo = "[E] PISTA" if jogador_perto else "!"
            elif isinstance(objeto, Computer):
                cor = (0, 210, 255)
                rotulo = "[E] TERMINAL" if jogador_perto else "</>"
            elif isinstance(objeto, Door):
                if objeto.aberta:
                    cor = VERDE
                    rotulo = "[E] SAIR" if jogador_perto else "LIBERADA"
                else:
                    cor = VERMELHO
                    rotulo = "BLOQUEADA" if jogador_perto else "X"

            if jogador_perto or (isinstance(objeto, Door) and objeto.aberta):
                rect_glow = objeto.rect.inflate(6, 6)
                surf_glow = pygame.Surface((rect_glow.width, rect_glow.height), pygame.SRCALPHA)
                pygame.draw.rect(
                    surf_glow,
                    (*cor[:3], pulso_alpha),
                    surf_glow.get_rect(),
                    width=2,
                    border_radius=4
                )
                tela.blit(surf_glow, rect_glow.topleft)

            lbl = fonte_tag.render(rotulo, True, cor)
            pad_x, pad_y = 6, 2
            badge_w = lbl.get_width() + pad_x * 2
            badge_h = lbl.get_height() + pad_y * 2

            badge_rect = pygame.Rect(0, 0, badge_w, badge_h)
            badge_rect.centerx = objeto.rect.centerx
            badge_rect.bottom = objeto.rect.top - 6 + int(flutuacao)

            bg_badge = pygame.Surface((badge_w, badge_h), pygame.SRCALPHA)
            bg_badge.fill((12, 16, 22, 200))
            tela.blit(bg_badge, badge_rect.topleft)

            pygame.draw.rect(tela, cor, badge_rect, width=1, border_radius=4)
            tela.blit(lbl, (badge_rect.x + pad_x, badge_rect.y + pad_y))