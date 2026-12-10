from datetime import datetime
from dominio import Usuario, Organizador, EventoGratuito, EventoPago, Ingresso

organizador = Organizador("André", "andre@ifrn.edu.br", True)
aluno = Usuario("Will", "will@ifrn.edu.br", True)
aluno.adicionar_interesses(["tecnologia", "academico"])

evento_gratuito = EventoGratuito(
    True, "Semana de Tecnologia", "tecnologia",
    datetime(2026, 12, 15, 14, 0), "Auditório IFRN", 2, "Publicado", "Palestras e oficinas")

evento_pago = EventoPago(
    25.0, "Workshop Python", "academico",
    datetime(2026, 12, 16, 19, 0), "Lab 02", 10, "Publicado")

organizador.criar_evento(evento_gratuito)
organizador.criar_evento(evento_pago)

print("Eventos do organizador:", [e.titulo for e in organizador.eventos_criados])
print("Taxa evento gratuito:", evento_gratuito.calcular_taxa_entrada())
print("Taxa evento pago:", evento_pago.calcular_taxa_entrada())

ingresso1 = evento_gratuito.inscrever(aluno, "ING-001")
print("Primeiro ingresso:", ingresso1.codigo, "| Vagas restantes:", evento_gratuito.vagas_disponiveis())

ingresso_duplicado = evento_gratuito.inscrever(aluno, "ING-002")
print("Tentativa de ingresso duplicado (deve ser None):", ingresso_duplicado)

print("1º check-in (True):", ingresso1.realizar_check_in())
print("2º check-in repetido (False):", ingresso1.realizar_check_in())

recomendados = aluno.filtrar_por_interesses([evento_gratuito, evento_pago])
print("Recomendados para o aluno:", [e.titulo for e in recomendados])
