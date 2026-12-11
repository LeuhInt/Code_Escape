import ast

class BaseChallenge:
    def __init__(self, titulo, instrucao, codigo_inicial="", desafio_atual=None):
        self.titulo = titulo
        self.instrucao = instrucao
        self.codigo_inicial = codigo_inicial

        if desafio_atual is not None:
            self.desafio_atual = desafio_atual
        elif not hasattr(self, "desafio_atual"):
            self.desafio_atual = None

        self.mensagem_feedback = ""
        self.status_erro = False

    @staticmethod
    def _extrair_nomes_variaveis(arvore: ast.AST) -> set[str]:
        return {node.id for node in ast.walk(arvore) if isinstance(node, ast.Name)}

    def obter_gabaritos(self) -> list[str]:
        if not self.desafio_atual:
            return []
        gabaritos = self.desafio_atual.get("respostas_aceitas")
        if not gabaritos and "resposta_correta" in self.desafio_atual:
            gabaritos = [self.desafio_atual["resposta_correta"]]
        return gabaritos or []

    def validar_resposta(self, resposta_jogador: str) -> bool:
        return self.validar(resposta_jogador)

    def validar(self, entrada_usuario: str) -> bool:
        codigo = entrada_usuario.strip()

        if not codigo:
            self.status_erro = True
            self.mensagem_feedback = "[AVISO] O terminal está vazio. Digite seu código antes de enviar."
            return False

        gabaritos = self.obter_gabaritos()
        if not gabaritos:
            self.status_erro = True
            self.mensagem_feedback = "[ERRO INTERNO] Nenhum gabarito carregado para este desafio."
            return False
        try:
            arvore_jogador = ast.parse(codigo)
        except IndentationError as e:
            self.status_erro = True
            self.mensagem_feedback = (
                f"[ERRO DE INDENTAÇÃO - Linha {e.lineno}] "
                "Recue o bloco interno com 4 espaços (ou Tab) após ':'."
            )
            return False
        except SyntaxError as e:
            self.status_erro = True
            detalhe = (
                "verifique se faltou ':' no final da linha."
                if ":" not in codigo
                else "revise parênteses, aspas ou operadores."
            )
            self.mensagem_feedback = f"[ERRO DE SINTAXE - Linha {e.lineno}] Código inválido: {detalhe}"
            return False

        ast_jogador_dump = ast.dump(arvore_jogador, include_attributes=False)
        vars_esperadas = set()

        for gabarito in gabaritos:
            try:
                arvore_gab = ast.parse(gabarito.strip())
                vars_esperadas.update(self._extrair_nomes_variaveis(arvore_gab))
                if ast_jogador_dump == ast.dump(arvore_gab, include_attributes=False):
                    self.status_erro = False
                    self.mensagem_feedback = "[SUCESSO] Código validado! Porta destravada."
                    return True
            except SyntaxError:
                if codigo.replace(" ", "").replace("'", '"') == gabarito.replace(" ", "").replace("'", '"'):
                    self.status_erro = False
                    self.mensagem_feedback = "[SUCESSO] Código validado! Porta destravada."
                    return True

        self.status_erro = True
        vars_jogador = self._extrair_nomes_variaveis(arvore_jogador)
        ignorar = {"range", "len", "True", "False", "print", "int", "str"}
        faltando = (vars_esperadas - ignorar) - vars_jogador

        dica_erro = self.desafio_atual.get("dica_erro", "") if self.desafio_atual else ""

        if faltando:
            lista_vars = ", ".join(f"'{v}'" for v in sorted(faltando))
            self.mensagem_feedback = f"[VARIÁVEL AUSENTE] Você não utilizou {lista_vars}. {dica_erro}".strip()
        else:
            self.mensagem_feedback = (
                f"[LÓGICA INCORRETA] {dica_erro}"
                if dica_erro
                else "[LÓGICA INCORRETA] A sintaxe Python está válida, mas o resultado não resolve o desafio."
            )
        return False