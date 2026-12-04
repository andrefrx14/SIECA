from Usuario.usuario import Usuario

class Organizador(Usuario):
    def __init__(self, nome, email, eh_estudante):
        super().__init__(nome, email, eh_estudante)
        self._eventos_criados = []

    def criar_evento(self, evento):
        self._eventos_criados.append(evento)

    def cancelar_evento(self, evento):
        if evento in self._eventos_criados:
            self._eventos_criados.remove(evento)
            