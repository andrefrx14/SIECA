class Ingresso:
    """Representa um ingresso de um evento."""

    def __init__(self, codigo: str, valor_pago: float):
        """Inicializa um ingresso com seu código e valor pago."""
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("O código do ingresso é obrigatório.")

        if isinstance(valor_pago, bool) or not isinstance(valor_pago, (int, float)):
            raise TypeError("O valor pago deve ser numérico.")

        if valor_pago < 0:
            raise ValueError("O valor pago não pode ser negativo.")

        self.__codigo = codigo
        self.__valor_pago = float(valor_pago)
        self.__check_in_realizado = False

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def valor_pago(self) -> float:
        return self.__valor_pago

    def realizar_check_in(self) -> bool:
        """Realiza o check-in do ingresso."""
        if self.__check_in_realizado:
            return False

        self.__check_in_realizado = True
        return True

    def consultar_check_in(self) -> bool:
        """Consulta se o check-in foi realizado."""
        return self.__check_in_realizado