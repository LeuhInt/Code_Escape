import json
import random
import os


class Level05Challenge:
    def __init__(self):
        self.desafio_atual = None
        self.carregar_desafio_aleatorio()

    def carregar_desafio_aleatorio(self):
        # Garante a localização correta do JSON independentemente de onde o main.py é executado
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(diretorio_atual, "level05.json")

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                desafios = json.load(f)
                if desafios:
                    self.desafio_atual = random.choice(desafios)
        except Exception as e:
            print(f"Erro ao carregar os desafios do Nível 3: {e}")

        # Fallback de segurança caso ocorra erro ao abrir o ficheiro
        if not self.desafio_atual:
            self.desafio_atual = {
                "id": "fallback",
                "tipo": "lista_base",
                "titulo": "Inventário de Sobrevivência - Nível 5.1",
                "dica": "--- BANCO DE DADOS ---\nCrie uma lista chamada 'itens' contendo os números 1, 2 e 3.",
                "instrucao_terminal": "Desafio: BANCO DE DADOS",
                "resposta_correta": "itens=[1,2,3]"
            }

    def validar_resposta(self, resposta_jogador):
        if not self.desafio_atual:
            return False

        # Remove espaços em branco e padroniza aspas para aceitar variações do jogador
        resposta_limpa = resposta_jogador.strip().replace(" ", "").replace("'", '"')
        esperado_limpo = self.desafio_atual["resposta_correta"].replace(" ", "").replace("'", '"')

        return resposta_limpa == esperado_limpo