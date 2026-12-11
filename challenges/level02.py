import json
import random
import os
from challenges.base_challenge import BaseChallenge


class Level02Challenge(BaseChallenge):
    def __init__(self):
        self.desafio_atual = None
        self.carregar_desafio_aleatorio()

        super().__init__(
            titulo=self.desafio_atual.get("titulo", "Nível 2"),
            instrucao=self.desafio_atual.get("resumo_enunciado") or self.desafio_atual.get("instrucao_terminal", ""),
            codigo_inicial=self.desafio_atual.get("codigo_inicial", "")
        )

    def carregar_desafio_aleatorio(self):
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(diretorio_atual, "level02.json")

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                desafios = json.load(f)
                if desafios:
                    self.desafio_atual = random.choice(desafios)
        except Exception as e:
            print(f"Erro ao carregar os desafios do Nível 2: {e}")

        if not self.desafio_atual:
            self.desafio_atual = {
                "id": "desafio_soma",
                "tipo": "operadores_numericos",
                "titulo": "Cálculo de Energia - Nível 2.1",
                "dica": "--- REGISTRO DE ENERGIA ---\nO gerador precisa de 100 unidades de 'energia'.\n\nSome as variáveis 'a' e 'b' para\nobter o valor de 'energia'.",
                "instrucao_terminal": "Desafio: REGISTRO DE ENERGIA",
                "resumo_enunciado": "Objetivo: complete a expressão somando as variáveis 'a' e 'b' para definir 'energia'.",
                "codigo_inicial": "a = 40\nb = 60\nenergia = ",
                "variavel": "energia",
                "valor_esperado": 100,
                "respostas_aceitas": [
                    "a = 40\nb = 60\nenergia = a + b",
                    "a = 40\nb = 60\nenergia = b + a"
                ],
                "dica_erro": "Use o operador '+' para somar as variáveis 'a' e 'b' (ex: energia = a + b) em vez de digitar o número fixo."
            }