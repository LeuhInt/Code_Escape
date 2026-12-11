import json
import random
import os
from challenges.base_challenge import BaseChallenge


class Level04Challenge(BaseChallenge):
    def __init__(self):
        self.desafio_atual = None
        self.carregar_desafio_aleatorio()

        super().__init__(
            titulo=self.desafio_atual.get("titulo", "Nível 4"),
            instrucao=self.desafio_atual.get("resumo_enunciado") or self.desafio_atual.get("instrucao_terminal", ""),
            codigo_inicial=self.desafio_atual.get("codigo_inicial", "")
        )

    def carregar_desafio_aleatorio(self):
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(diretorio_atual, "level04.json")

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                desafios = json.load(f)
                if desafios:
                    self.desafio_atual = random.choice(desafios)
        except Exception as e:
            print(f"Erro ao carregar os desafios do Nível 4: {e}")

        if not self.desafio_atual:
            self.desafio_atual = {
                "id": "desafio_for_range",
                "tipo": "laco_for",
                "titulo": "Sequência de Execução - Nível 4.2",
                "dica": "--- LOOP DE REPETIÇÃO ---\nCrie um laço 'for' que repete uma variável 'i'\n num alcance (range) de 5 vezes.\n\nUse 'pass' indentado dentro do laço.",
                "instrucao_terminal": "Desafio: LOOP DE REPETIÇÃO",
                "resumo_enunciado": "Objetivo: crie um laço 'for' com a variável 'i' usando range(5) e 'pass' indentado na linha abaixo.",
                "codigo_inicial": "",
                "variavel": "i",
                "respostas_aceitas": [
                    "for i in range(5):\n    pass",
                    "for i in range(0, 5):\n    pass"
                ],
                "dica_erro": "Dica: escreva 'for i in range(5):' na primeira linha e '    pass' indentado na linha seguinte."
            }