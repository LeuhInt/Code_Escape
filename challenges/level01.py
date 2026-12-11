import json
import random
import os
from challenges.base_challenge import BaseChallenge


class Level01Challenge(BaseChallenge):
    def __init__(self):
        self.desafio_atual = None
        self.carregar_desafio_aleatorio()

        super().__init__(
            titulo=self.desafio_atual.get("titulo", "Nível 1"),
            instrucao=self.desafio_atual.get("resumo_enunciado") or self.desafio_atual.get("instrucao_terminal", ""),
            codigo_inicial=self.desafio_atual.get("codigo_inicial", "")
        )

    def carregar_desafio_aleatorio(self):
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(diretorio_atual, "level01.json")

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                desafios = json.load(f)
                if desafios:
                    self.desafio_atual = random.choice(desafios)
        except Exception as e:
            print(f"Erro ao carregar os desafios do Nível 1: {e}")

        if not self.desafio_atual:
            self.desafio_atual = {
                "id": "desafio_bool",
                "tipo": "booleano",
                "titulo": "Manual de Segurança - Nível 1.1",
                "dica": "--- REGISTRO DE SEGURANÇA ---\nA porta principal está bloqueada\npelo sistema de segurança.\n\nAtualmente, a variável 'porta_trancada'\nestá configurada como True.",
                "instrucao_terminal": "Desafio: REGISTRO DE SEGURANÇA",
                "resumo_enunciado": "Objetivo: altere o valor da variável booleana 'porta_trancada' para False.",
                "codigo_inicial": "",
                "variavel": "porta_trancada",
                "valor_esperado": False,
                "respostas_aceitas": ["porta_trancada = False"],
                "dica_erro": "Em Python, valores booleanos começam com letra maiúscula (True ou False) e não levam aspas."
            }