import json
import random
import os


class Level01Challenge:
    def __init__(self):
        self.desafio_atual = None
        self.carregar_desafio_aleatorio()

    def carregar_desafio_aleatorio(self):
        # Garante a localização correta do JSON independente de onde o Python é executado
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(diretorio_atual, "level01.json")

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                desafios = json.load(f)
                if desafios:
                    self.desafio_atual = random.choice(desafios)
        except Exception as e:
            print(f"Erro ao carregar os desafios do Nível 1: {e}")

        # Fallback de segurança caso o arquivo falhe ao abrir
        if not self.desafio_atual:
            self.desafio_atual = {
                "id": "fallback",
                "tipo": "booleano",
                "titulo": "Manual de Segurança - Nível 1.1",
                "dica": "--- REGISTRO DE SEGURANÇA ---\nA porta principal está bloqueada\npelo sistema de segurança.\n\nAtualmente, a variável 'porta_trancada'\nestá configurada como True.",
                "instrucao_terminal": "Desafio: REGISTRO DE SEGURANÇA",
                "resposta_correta": "porta_trancada=False"
            }

    def validar_resposta(self, resposta_jogador):
        if not self.desafio_atual:
            return False

        resposta_limpa = resposta_jogador.strip().replace(" ", "").replace("'", '"')
        esperado_limpo = self.desafio_atual["resposta_correta"].replace(" ", "").replace("'", '"')

        return resposta_limpa == esperado_limpo