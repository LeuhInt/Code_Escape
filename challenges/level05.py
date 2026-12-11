import json
import random
import os
from challenges.base_challenge import BaseChallenge


class Level05Challenge(BaseChallenge):
    def __init__(self):
        self.desafio_atual = None
        self.carregar_desafio_aleatorio()

        super().__init__(
            titulo=self.desafio_atual.get("titulo", "Nível 5"),
            instrucao=self.desafio_atual.get("resumo_enunciado") or self.desafio_atual.get("instrucao_terminal", ""),
            codigo_inicial=self.desafio_atual.get("codigo_inicial", "")
        )

    def carregar_desafio_aleatorio(self):
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(diretorio_atual, "level05.json")

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                desafios = json.load(f)
                if desafios:
                    self.desafio_atual = random.choice(desafios)
        except Exception as e:
            print(f"Erro ao carregar os desafios do Nível 5: {e}")

        if not self.desafio_atual:
            self.desafio_atual = {
                "id": "desafio_criacao_lista",
                "tipo": "lista_base",
                "titulo": "Inventário de Sobrevivência - Nível 5.1",
                "dica": "--- BANCO DE DADOS ---\nCrie uma lista chamada 'itens'\ncontendo os números 1, 2 e 3.",
                "instrucao_terminal": "Desafio: BANCO DE DADOS",
                "resumo_enunciado": "Objetivo: crie uma lista chamada 'itens' contendo os números 1, 2 e 3.",
                "codigo_inicial": "",
                "variavel": "itens",
                "valor_esperado": [1, 2, 3],
                "respostas_aceitas": [
                    "itens = [1, 2, 3]"
                ],
                "dica_erro": "Em Python, listas são definidas entre colchetes e separadas por vírgula (ex: itens = [1, 2, 3])."
            }