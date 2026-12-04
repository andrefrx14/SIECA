class EventoGratuito(Evento):
    def __init__(self, aceita_doacao_opcional: bool, titulo, categoria, data_hora, local, capacidade_maxima, status):
        self.aceita_doacao_opcional = aceita_doacao_opcional
        super().__init__(titulo, categoria, data_hora, local, capacidade_maxima, status)

    def calcular_taxa_entrada(self):
        valor_pago = 0.0   
        return valor_pago
