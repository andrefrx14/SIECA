from abc import ABC, abstractmethod
from datetime import datetime
from dominio.ingresso import Ingresso

class Evento(ABC):
    """Representa a classe Evento."""

    def __init__( self, titulo: str, categoria: str, data_hora: datetime, local: str, capacidade_maxima: int, status: str, descricao: str = ""):
        """Inicialização da classe evento com seus atributos."""
        if capacidade_maxima <= 0:
            raise ValueError("A capacidade máxima deve ser positiva")
        
        self.titulo = titulo
        self.categoria = categoria
        self.data_hora = data_hora
        self.local = local
        self.capacidade_maxima = capacidade_maxima
        self.status = status
        self.descricao = descricao
        self.ingressos = []
        self.participantes = []
        self.vagas = self.capacidade_maxima

    def vagas_disponiveis(self):
        """Retorna as vagas disponíveis no evento."""
        return self.vagas

    def inscrever(self, usuario, codigo):
        """Método para se inscrever no evento."""
        if self.status == "Cancelado":
            print("O evento está cancelado, não é possivel se inscrever")
            return None

        if usuario in self.participantes:
            return None

        if self.vagas <= 0:
            print("Não há vagas disponiveis!")
            return None

        valor_pago = self.calcular_taxa_entrada()

        ingresso = Ingresso(codigo, valor_pago)
        self.ingressos.append(ingresso)
        self.participantes.append(usuario)
        self.vagas -= 1

        return ingresso

    def cancelar_inscricao(self, ingresso):
        """Método para cancelar a inscrição do evento."""
        if ingresso not in self.ingressos:
            print("Inscrição já removida")
            return

        self.ingressos.remove(ingresso)
        self.vagas += 1

    def cancelar(self):
        """Método de cancelamento do evento."""
        self.status = "Cancelado"
        print("Evento foi cancelado!")

    @abstractmethod
    def calcular_taxa_entrada(self):
        """Método para calcular a taxa de entrada do evento."""
        return


class EventoGratuito(Evento):
    """Representa a classe de evento gratuito herdada de evento."""
    def __init__(self, aceita_doacao_opcional: bool, titulo, categoria, data_hora, local, capacidade_maxima, status, descricao: str = ""):
        self.aceita_doacao_opcional = aceita_doacao_opcional
        super().__init__(titulo, categoria, data_hora, local, capacidade_maxima, status, descricao)

    def calcular_taxa_entrada(self):
        """Método para calcular a taxa de entrada."""
        valor_pago = 0.0
        return valor_pago


class EventoPago(Evento):
    """Representa a classe evento pago herdada de evento."""
    def __init__( self, valor_ingresso: float, titulo, categoria, data_hora, local, capacidade_maxima, status, descricao: str = ""):
        self.valor_ingresso = valor_ingresso
        super().__init__(titulo, categoria, data_hora, local, capacidade_maxima, status, descricao)

    def calcular_taxa_entrada(self):
        """Método para calcular a taxa de entrada."""
        valor_pago = self.valor_ingresso
        return valor_pago