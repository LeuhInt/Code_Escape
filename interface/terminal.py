import pygame
from core.settings import largura, altura, BRANCO, VERDE, VERMELHO


class Terminal:
    def __init__(self):
        self.ativo = False
        self.desafio = "Desafio 01"
        self.linhas = [""]
        self.linha_atual = 0
        self.coluna_atual = 0
        self.tab_espacos = "    "
        self.max_linhas = 8

        self.mensagem_resposta = ""
        self.cor_resposta = BRANCO
        self.time_fechamento = 0

        self.rect = pygame.Rect(100, 60, largura - 200, altura - 120)
        self.fonte_titulo = pygame.font.SysFont('Courier New', 22, bold=True)
        self.fonte_codigo = pygame.font.SysFont('Courier New', 18)
        self.fonte_info = pygame.font.SysFont('Courier New', 15)

    def abrir(self, desafio_texto="", codigo_inicial=""):
        self.ativo = True
        self.mensagem_resposta = ""
        self.time_fechamento = 0

        if desafio_texto:
            self.desafio = desafio_texto

        if codigo_inicial:
            self.linhas = codigo_inicial.split("\n")
            self.linha_atual = len(self.linhas) - 1
            self.coluna_atual = len(self.linhas[self.linha_atual])
        else:
            self.linhas = [""]
            self.linha_atual = 0
            self.coluna_atual = 0

    def fechar(self):
        self.ativo = False

    def obter_texto(self):
        return "\n".join(self.linhas)

    def exibir_feedback(self, mensagem, sucesso=True):
        self.mensagem_resposta = mensagem
        if sucesso:
            self.cor_resposta = VERDE
            self.time_fechamento = 35
        else:
            self.cor_resposta = VERMELHO

    @staticmethod
    def _quebrar_texto(texto, fonte, largura_max):
        palavras = texto.split(" ")
        linhas, atual = [], ""
        for palavra in palavras:
            teste = f"{atual} {palavra}".strip()
            if fonte.size(teste)[0] <= largura_max:
                atual = teste
            else:
                if atual:
                    linhas.append(atual)
                atual = palavra
        if atual:
            linhas.append(atual)
        return linhas

    def processar_eventos(self, evento):
        if not self.ativo or self.time_fechamento > 0:
            return None

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                self.fechar()
                return 'FECHAR'

            elif evento.key == pygame.K_F5 or (
                evento.key == pygame.K_RETURN and (evento.mod & pygame.KMOD_CTRL)
            ):
                return 'SUBMETER'

            linha_texto = self.linhas[self.linha_atual]

            if evento.key == pygame.K_RETURN:
                if len(self.linhas) < self.max_linhas:
                    antes = linha_texto[:self.coluna_atual]
                    depois = linha_texto[self.coluna_atual:]

                    espacos_atuais = len(antes) - len(antes.lstrip(' '))
                    nova_indentacao = " " * espacos_atuais

                    if antes.rstrip().endswith(":"):
                        nova_indentacao += self.tab_espacos

                    self.linhas[self.linha_atual] = antes
                    self.linhas.insert(self.linha_atual + 1, nova_indentacao + depois)

                    self.linha_atual += 1
                    self.coluna_atual = len(nova_indentacao)

            elif evento.key == pygame.K_TAB:
                if len(linha_texto) + 4 <= 55:
                    self.linhas[self.linha_atual] = (
                        linha_texto[:self.coluna_atual] + self.tab_espacos + linha_texto[self.coluna_atual:]
                    )
                    self.coluna_atual += 4

            elif evento.key == pygame.K_BACKSPACE:
                if self.coluna_atual > 0:
                    antes = linha_texto[:self.coluna_atual]
                    if antes.endswith(self.tab_espacos) and antes.strip() == "":
                        self.linhas[self.linha_atual] = linha_texto[:self.coluna_atual - 4] + linha_texto[self.coluna_atual:]
                        self.coluna_atual -= 4
                    else:
                        self.linhas[self.linha_atual] = linha_texto[:self.coluna_atual - 1] + linha_texto[self.coluna_atual:]
                        self.coluna_atual -= 1
                elif self.linha_atual > 0:
                    linha_removida = self.linhas.pop(self.linha_atual)
                    self.linha_atual -= 1
                    self.coluna_atual = len(self.linhas[self.linha_atual])
                    self.linhas[self.linha_atual] += linha_removida

            elif evento.key == pygame.K_LEFT:
                if self.coluna_atual > 0:
                    self.coluna_atual -= 1
                elif self.linha_atual > 0:
                    self.linha_atual -= 1
                    self.coluna_atual = len(self.linhas[self.linha_atual])

            elif evento.key == pygame.K_RIGHT:
                if self.coluna_atual < len(linha_texto):
                    self.coluna_atual += 1
                elif self.linha_atual < len(self.linhas) - 1:
                    self.linha_atual += 1
                    self.coluna_atual = 0

            elif evento.key == pygame.K_UP:
                if self.linha_atual > 0:
                    self.linha_atual -= 1
                    self.coluna_atual = min(self.coluna_atual, len(self.linhas[self.linha_atual]))

            elif evento.key == pygame.K_DOWN:
                if self.linha_atual < len(self.linhas) - 1:
                    self.linha_atual += 1
                    self.coluna_atual = min(self.coluna_atual, len(self.linhas[self.linha_atual]))

            elif evento.unicode and evento.unicode.isprintable():
                if len(linha_texto) < 55:
                    self.linhas[self.linha_atual] = (
                        linha_texto[:self.coluna_atual] + evento.unicode + linha_texto[self.coluna_atual:]
                    )
                    self.coluna_atual += 1

        return None

    def desenhar(self, tela):
        if not self.ativo:
            return

        if self.time_fechamento > 0:
            self.time_fechamento -= 1
            if self.time_fechamento == 0:
                self.fechar()
                return

        overlay = pygame.Surface((largura, altura), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        tela.blit(overlay, (0, 0))

        pygame.draw.rect(tela, (20, 24, 30), self.rect, border_radius=8)
        pygame.draw.rect(tela, VERDE, self.rect, 2, border_radius=8)

        largura_util = self.rect.width - 40

        lbl_titulo = self.fonte_titulo.render("[TERMINAL DE COMANDO - PYTHON]", True, VERDE)
        tela.blit(lbl_titulo, (self.rect.x + 20, self.rect.y + 18))

        linhas_desafio = self._quebrar_texto(self.desafio, self.fonte_info, largura_util - 16)[:2]
        altura_box_desafio = max(34, len(linhas_desafio) * (self.fonte_info.get_height() + 3) + 10)
        rect_desafio = pygame.Rect(self.rect.x + 20, self.rect.y + 52, largura_util, altura_box_desafio)
        pygame.draw.rect(tela, (28, 36, 46), rect_desafio, border_radius=4)
        pygame.draw.rect(tela, (70, 130, 180), rect_desafio, 1, border_radius=4)

        y_des = rect_desafio.y + 5
        for linha_d in linhas_desafio:
            lbl_d = self.fonte_info.render(linha_d, True, (215, 235, 255))
            tela.blit(lbl_d, (rect_desafio.x + 8, y_des))
            y_des += self.fonte_info.get_height() + 3

        y_campo = rect_desafio.bottom + 12
        altura_campo = 200
        rect_campo = pygame.Rect(self.rect.x + 20, y_campo, largura_util, altura_campo)
        pygame.draw.rect(tela, (10, 12, 15), rect_campo, border_radius=4)
        pygame.draw.rect(tela, (100, 100, 100), rect_campo, 1, border_radius=4)

        y_texto = rect_campo.y + 10
        altura_linha = self.fonte_codigo.get_height() + 5

        for i, linha in enumerate(self.linhas):
            lbl_num = self.fonte_codigo.render(f"{i+1:02d}|", True, (90, 100, 115))
            tela.blit(lbl_num, (rect_campo.x + 10, y_texto))

            x_codigo = rect_campo.x + 50
            lbl_linha = self.fonte_codigo.render(linha, True, BRANCO)
            tela.blit(lbl_linha, (x_codigo, y_texto))

            if i == self.linha_atual and (pygame.time.get_ticks() // 500) % 2 == 0:
                largura_ate_cursor = self.fonte_codigo.size(linha[:self.coluna_atual])[0]
                cursor_x = x_codigo + largura_ate_cursor
                pygame.draw.line(
                    tela, VERDE,
                    (cursor_x, y_texto),
                    (cursor_x, y_texto + self.fonte_codigo.get_height()), 2
                )

            y_texto += altura_linha

        if self.mensagem_resposta:
            linhas_fb = self._quebrar_texto(self.mensagem_resposta, self.fonte_info, largura_util)[:3]
            y_fb = rect_campo.bottom + 12
            for linha_fb in linhas_fb:
                lbl_resp = self.fonte_info.render(linha_fb, True, self.cor_resposta)
                tela.blit(lbl_resp, (self.rect.x + 20, y_fb))
                y_fb += self.fonte_info.get_height() + 4

        lbl_sair = self.fonte_info.render("[F5] ou [CTRL+ENTER] Enviar | [TAB] Indentar | [ESC] Sair", True, (150, 150, 150))
        tela.blit(lbl_sair, (self.rect.x + 20, self.rect.bottom - 28))