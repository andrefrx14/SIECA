from abc import ABC, abstractmethod
from datetime import datetime
from dominio.ingresso import Ingresso


class Evento(ABC):
    def __init__( self, titulo: str, categoria: str, data_hora: datetime, local: str, capacidade_maxima: int, status: str, descricao: str = ""):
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
        self.vagas = self.capacidade_maxima

    def vagas_disponiveis(self):
        return self.vagas

    def inscrever(self, codigo):
        if self.status == "Cancelado":
            print("O evento está cancelado, não é possivel se inscrever")
            return None

        if self.vagas <= 0:
            print("Não há vagas disponiveis!")
            return None

        valor_pago = self.calcular_taxa_entrada()

        ingresso = Ingresso(codigo, valor_pago)
        self.ingressos.append(ingresso)
        self.vagas -= 1

        return ingresso

    def cancelar_inscricao(self, ingresso):
        if ingresso not in self.ingressos:
            print("Inscrição já removida")
            return

        self.ingressos.remove(ingresso)
        self.vagas += 1

    def cancelar(self):
        self.status = "Cancelado"
        print("Evento foi cancelado!")

    @abstractmethod
    def calcular_taxa_entrada(self):
        return


class EventoGratuito(Evento):
    def __init__(self, aceita_doacao_opcional: bool, titulo, categoria, data_hora, local, capacidade_maxima, status, descricao: str = ""):
        self.aceita_doacao_opcional = aceita_doacao_opcional
        super().__init__(titulo, categoria, data_hora, local, capacidade_maxima, status, descricao)

    def calcular_taxa_entrada(self):
        valor_pago = 0.0
        return valor_pago


class EventoPago(Evento):
    def __init__( self, valor_ingresso: float, titulo, categoria, data_hora, local, capacidade_maxima, status, descricao: str = ""):
        self.valor_ingresso = valor_ingresso
        super().__init__(titulo, categoria, data_hora, local, capacidade_maxima, status, descricao)

    def calcular_taxa_entrada(self):
        valor_pago = self.valor_ingresso
        return valor_pago