from RecomendavelMixin.Recomendavel_mixin import RecomendavelMixin

class Usuario(RecomendavelMixin):
    def __init__(self, nome, email, eh_estudante):
        self._nome = nome
        self._email = email
        self._eh_estudante = eh_estudante
        self._interesses = []
        self._ingressos = []

    def adicionar_interesses(self, interesses):
        self._interesses.extend(interesses)

    def filtrar_por_interesses(self, eventos):
        recomendados = []

        for i in eventos:
            if i.categoria in self._interesses:
                recomendados.append(i)

        return recomendados 

    def remover_interesses(self, interesses):
        if interesses in self._interesses:
            self._interesses.remove(interesses)

    def adicionar_ingresso(self, ingresso):
        self._ingressos.append(ingresso)

    def consultar_ingressos(self):
        return self._ingressos
    
    @property
    def nome(self):
        return self._nome

    @property
    def email(self):
        return self._email

    @property
    def eh_estudante(self):
        return self._eh_estudante

    @property
    def interesses(self):
        return self._interesses
