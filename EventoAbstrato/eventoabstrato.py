from abc import ABC, abstractmethod
from datetime import datetime

class Evento(ABC):
    def __init__(self, titulo: str, categoria: str, data_hora: datetime, local: str, capacidade_maxima: int, status: str):
        self.titulo = titulo
        self.categoria = categoria
        self.data_hora = data_hora
        self.local = local
        self.capacidade_maxima = capacidade_maxima
        self.status = status
        self.ingressos = []
        self.vagas = self.capacidade_maxima

        if capacidade_maxima <= 0:
            raise ValueError("A capacidade máxima deve ser positiva")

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

        return  ingresso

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
