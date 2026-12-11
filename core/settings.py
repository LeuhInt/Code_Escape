import pygame

largura = 800
altura = 640
FPS = 60

PRETO = (20, 20, 20)
BRANCO = (240, 240, 240)
CINZA_ESCURO = (40, 40, 40)
VERDE = (46, 204, 113)
VERMELHO = (231, 76, 60)
AZUL = (52, 152, 219)
AMARELO = (241, 196, 15)


class HudControles:
    def __init__(self):
        self.volume = 0.5
        self.mutado = False
        self.ajuda_aberta = False

        self.fonte_hud = pygame.font.SysFont("Courier New", 15, bold=True)
        self.fonte_titulo = pygame.font.SysFont("Courier New", 20, bold=True)
        self.fonte_texto = pygame.font.SysFont("Courier New", 15)

        self.rect_btn_ajuda = pygame.Rect(largura - 285, 12, 100, 30)
        self.rect_btn_menos = pygame.Rect(largura - 175, 12, 28, 30)
        self.rect_btn_som   = pygame.Rect(largura - 144, 12, 100, 30)
        self.rect_btn_mais  = pygame.Rect(largura - 41,  12, 29, 30)

        self.rect_modal = pygame.Rect(70, 80, largura - 140, altura - 160)
        self.aplicar_volume()

    def aplicar_volume(self):
        vol_efetivo = 0.0 if self.mutado else self.volume
        if pygame.mixer.get_init():
            pygame.mixer.music.set_volume(vol_efetivo)

    def alterar_volume(self, delta):
        self.mutado = False
        self.volume = max(0.0, min(1.0, round(self.volume + delta, 1)))
        self.aplicar_volume()

    def alternar_mudo(self):
        self.mutado = not self.mutado
        self.aplicar_volume()

    def processar_eventos(self, evento, terminal_ativo=False):
        # 1. Cliques com o mouse nos botões do HUD
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.rect_btn_ajuda.collidepoint(evento.pos):
                self.ajuda_aberta = not self.ajuda_aberta
                return True
            elif self.rect_btn_menos.collidepoint(evento.pos):
                self.alterar_volume(-0.1)
                return True
            elif self.rect_btn_mais.collidepoint(evento.pos):
                self.alterar_volume(0.1)
                return True
            elif self.rect_btn_som.collidepoint(evento.pos):
                self.alternar_mudo()
                return True

        if evento.type == pygame.MOUSEWHEEL:
            pos_mouse = pygame.mouse.get_pos()
            area_som = self.rect_btn_menos.union(self.rect_btn_som).union(self.rect_btn_mais)
            if area_som.collidepoint(pos_mouse):
                self.alterar_volume(0.1 if evento.y > 0 else -0.1)
                return True

        if evento.type == pygame.KEYDOWN:
            if self.ajuda_aberta:
                if evento.key in (pygame.K_ESCAPE, pygame.K_h, pygame.K_F1):
                    self.ajuda_aberta = False
                return True

            if not terminal_ativo:
                if evento.key in (pygame.K_h, pygame.K_F1):
                    self.ajuda_aberta = True
                    return True
                elif evento.key == pygame.K_m:
                    self.alternar_mudo()
                    return True
                elif evento.key in (pygame.K_PLUS, pygame.K_KP_PLUS, pygame.K_EQUALS):
                    self.alterar_volume(0.1)
                    return True
                elif evento.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    self.alterar_volume(-0.1)
                    return True

        return False

    def desenhar(self, tela):

        pygame.draw.rect(tela, CINZA_ESCURO, self.rect_btn_ajuda, border_radius=6)
        pygame.draw.rect(tela, AMARELO, self.rect_btn_ajuda, 1, border_radius=6)
        lbl_ajuda = self.fonte_hud.render("[H] Ajuda", True, AMARELO)
        tela.blit(lbl_ajuda, lbl_ajuda.get_rect(center=self.rect_btn_ajuda.center))

        cor_som = VERMELHO if self.mutado else VERDE

        pygame.draw.rect(tela, CINZA_ESCURO, self.rect_btn_menos, border_radius=6)
        pygame.draw.rect(tela, cor_som, self.rect_btn_menos, 1, border_radius=6)
        lbl_menos = self.fonte_hud.render("-", True, cor_som)
        tela.blit(lbl_menos, lbl_menos.get_rect(center=self.rect_btn_menos.center))

        pygame.draw.rect(tela, CINZA_ESCURO, self.rect_btn_som, border_radius=6)
        pygame.draw.rect(tela, cor_som, self.rect_btn_som, 1, border_radius=6)
        texto_som = "SOM: OFF" if self.mutado else f"SOM:{int(self.volume * 100)}%"
        lbl_som = self.fonte_hud.render(texto_som, True, cor_som)
        tela.blit(lbl_som, lbl_som.get_rect(center=self.rect_btn_som.center))

        pygame.draw.rect(tela, CINZA_ESCURO, self.rect_btn_mais, border_radius=6)
        pygame.draw.rect(tela, cor_som, self.rect_btn_mais, 1, border_radius=6)
        lbl_mais = self.fonte_hud.render("+", True, cor_som)
        tela.blit(lbl_mais, lbl_mais.get_rect(center=self.rect_btn_mais.center))

        if self.ajuda_aberta:
            overlay = pygame.Surface((largura, altura), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 190))
            tela.blit(overlay, (0, 0))

            pygame.draw.rect(tela, PRETO, self.rect_modal, border_radius=8)
            pygame.draw.rect(tela, AMARELO, self.rect_modal, 2, border_radius=8)

            titulo = self.fonte_titulo.render("[AJUDA RÁPIDA - CODE ESCAPE]", True, AMARELO)
            tela.blit(titulo, (self.rect_modal.x + 20, self.rect_modal.y + 20))

            linhas_ajuda = [
                "CONTROLES DO JOGO:",
                "  [W,A,S,D] / Setas : Mover personagem",
                "  [E]               : Interagir e abrir terminal",
                "  [F5] / Ctrl+Enter : Executar código no terminal",
                "  [+ / -] ou [M]    : Volume ou mutar áudio",
                "",
                "COLA RÁPIDA DE PYTHON:",
                "  Variáveis : porta = False | senha = \"LIBERAR\"",
                "  Laço for  : for i in range(5): (4 espaços)",
                "  Listas    : lista.append(\"item\") | len(lista)",
            ]

            y = self.rect_modal.y + 65
            for linha in linhas_ajuda:
                cor = VERDE if linha.endswith(":") and not linha.startswith(" ") else BRANCO
                surf = self.fonte_texto.render(linha, True, cor)
                tela.blit(surf, (self.rect_modal.x + 20, y))
                y += 30

            rodape = self.fonte_hud.render("Pressione [H] ou [ESC] para voltar ao jogo", True, BRANCO)
            tela.blit(rodape, (self.rect_modal.x + 20, self.rect_modal.bottom - 35))