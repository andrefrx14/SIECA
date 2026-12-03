from abc import ABC, abstractmethod

class RecomendavelMixin(ABC):
    """Define o contrato para recomendação de eventos."""

    @abstractmethod
    def filtrar_por_interesses(self, eventos: list) -> list:
        """Retorna os eventos compatíveis com os interesses do usuário."""
        pass
