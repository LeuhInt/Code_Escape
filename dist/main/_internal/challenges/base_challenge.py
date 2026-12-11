class BaseChallenge:
    def __init__(self, titulo, instrucao, codigo_inicial):
        self.titulo = titulo
        self.instrucao = instrucao
        self.codigo_inicial = codigo_inicial

    def validar(self, entrada_usuario: str) -> bool:
        '''Retorna True se o código digitado estiver correto'''
        raise NotImplementedError("Cada nível deve implementar o método validar()")
