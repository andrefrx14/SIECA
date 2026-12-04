class EventoPago(Evento):
    def __init__(self, valor_ingresso: float, titulo, categoria, data_hora, local, capacidade_maxima, status):
        self.valor_ingresso = valor_ingresso
        super().__init__(titulo, categoria, data_hora, local, capacidade_maxima, status)

    def calcular_taxa_entrada(self):
        valor_pago = self.valor_ingresso
        return valor_pago