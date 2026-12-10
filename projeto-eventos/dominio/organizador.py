from dominio.usuario import Usuario
class Organizador(Usuario):
    """Representa a classe organizador de um evento."""

    def __init__(self, nome, email, eh_estudante):
        """Inicializa o Organizador com nome, email, eh_estudante."""
        super().__init__(nome, email, eh_estudante)
        self._eventos_criados = []

    @property
    def eventos_criados(self):
        return self._eventos_criados

    def criar_evento(self, evento):
        """Representa a criação de um evento."""
        self._eventos_criados.append(evento)

    def cancelar_evento(self, evento):
        """Cancela um determinado evento."""
        if evento in self._eventos_criados:
            self._eventos_criados.remove(evento)
