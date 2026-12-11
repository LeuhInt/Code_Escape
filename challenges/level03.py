import json
import random
import os
from challenges.base_challenge import BaseChallenge


class Level03Challenge(BaseChallenge):
    def __init__(self):
        self.desafio_atual = None
        self.carregar_desafio_aleatorio()

        super().__init__(
            titulo=self.desafio_atual.get("titulo", "Nível 3"),
            instrucao=self.desafio_atual.get("resumo_enunciado") or self.desafio_atual.get("instrucao_terminal", ""),
            codigo_inicial=self.desafio_atual.get("codigo_inicial", "")
        )

    def carregar_desafio_aleatorio(self):
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(diretorio_atual, "level03.json")

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                desafios = json.load(f)
                if desafios:
                    self.desafio_atual = random.choice(desafios)
        except Exception as e:
            print(f"Erro ao carregar os desafios do Nível 3: {e}")

        if not self.desafio_atual:
            self.desafio_atual = {
                "id": "desafio_if_simples",
                "tipo": "condicional_if",
                "titulo": "Verificação de Segurança - Nível 3.1",
                "dica": "--- SENSOR DE SEGURANÇA ---\nEscreva uma estrutura condicional que verifica se a 'chave' é igual a True.\nSe for verdadeira, a variável 'porta' deve receber \"aberta\".",
                "instrucao_terminal": "Desafio: SENSOR DE SEGURANÇA",
                "resumo_enunciado": "Objetivo: se 'chave' for igual a True, atribua \"aberta\" à variável 'porta' (bloco indentado).",
                "codigo_inicial": "",
                "variavel": "porta",
                "valor_esperado": "aberta",
                "respostas_aceitas": [
                    "if chave == True:\n    porta = \"aberta\"",
                    "if chave:\n    porta = \"aberta\""
                ],
                "dica_erro": "Use dois-pontos (:) após 'if chave == True' e indente a linha seguinte com 4 espaços (ou Tab)."
            }