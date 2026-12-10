from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session
from dominio import Usuario, EventoGratuito, EventoPago
import uuid

app = Flask(__name__)
app.secret_key = "sieca-chave-secreta-projeto-eventos"

usuarios = []
eventos = []


def obter_usuario_logado():
    email_logado = session.get("usuario_email")
    if not email_logado:
        return None
    for usuario in usuarios:
        if usuario.email == email_logado:
            return usuario
    return None


@app.route("/")
def index():
    return redirect(url_for("cadastro"))


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome")
        email = request.form.get("email")

        # Evita cadastrar e-mail duplicado
        if not any(u.email == email for u in usuarios):
            novo_usuario = Usuario(nome=nome, email=email, eh_estudante=True)
            usuarios.append(novo_usuario)

        return redirect(url_for("login"))

    return render_template("cadastro.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")

        for usuario in usuarios:
            if usuario.email == email:
                session["usuario_email"] = usuario.email
                return redirect(url_for("visao_geral"))

        return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("usuario_email", None)
    return redirect(url_for("login"))


@app.route("/redefinir-senha", methods=["GET", "POST"])
def redefinir_senha():
    if request.method == "POST":
        return redirect(url_for("login"))

    return render_template("redefinir_senha.html")


@app.route("/criar-evento", methods=["GET", "POST"])
def criar_evento():
    usuario_atual = obter_usuario_logado()
    if not usuario_atual:
        return redirect(url_for("login"))

    if request.method == "POST":
        titulo = request.form.get("titulo")
        categoria = request.form.get("categoria")
        descricao = request.form.get("descricao")
        data_str = request.form.get("data")
        horario_str = request.form.get("horario")
        data_hora = datetime.strptime(f"{data_str} {horario_str}", "%Y-%m-%d %H:%M")
        local = request.form.get("local")
        capacidade = int(request.form.get("capacidade"))
        status = "Rascunho" if request.form.get("acao") == "rascunho" else "Publicado"
        tipo = request.form.get("tipo_evento")

        if tipo == "gratuito":
            evento = EventoGratuito(False, titulo, categoria, data_hora, local, capacidade, status, descricao)
        else:
            valor = float(request.form.get("valor"))
            evento = EventoPago(valor, titulo, categoria, data_hora, local, capacidade, status, descricao)

        # Registra quem criou o evento
        evento.criador_email = usuario_atual.email
        eventos.append(evento)

        return redirect(url_for("visao_geral"))

    return render_template("criar_evento.html")


@app.route("/perfil")
def perfil():
    usuario_atual = obter_usuario_logado()
    if not usuario_atual:
        return redirect(url_for("login"))

    return render_template("perfil.html", usuario=usuario_atual)


@app.route("/perfil/atualizar", methods=["POST"])
def atualizar_perfil():
    usuario_atual = obter_usuario_logado()
    if usuario_atual:
        novo_email = request.form.get("email")
        usuario_atual._nome = request.form.get("nome")
        usuario_atual._email = novo_email
        usuario_atual._eh_estudante = request.form.get("perfil") == "estudante"
        session["usuario_email"] = novo_email

    return redirect(url_for("perfil"))


@app.route("/perfil/alterar-senha", methods=["POST"])
def alterar_senha():
    usuario_atual = obter_usuario_logado()
    if not usuario_atual:
        return redirect(url_for("login"))

    nova_senha = request.form.get("nova_senha")
    confirmar_senha = request.form.get("confirmar_senha")

    if nova_senha == confirmar_senha:
        pass

    return redirect(url_for("perfil"))


@app.route("/visao-geral")
def visao_geral():
    usuario_atual = obter_usuario_logado()
    if not usuario_atual:
        return redirect(url_for("login"))

    return render_template("visao_geral.html", usuario=usuario_atual, eventos=eventos)


@app.route("/meus-ingressos")
def meus_ingressos():
    usuario_atual = obter_usuario_logado()
    if not usuario_atual:
        return redirect(url_for("login"))

    ingressos_usuario = usuario_atual.consultar_ingressos()
    return render_template(
        "meus_ingressos.html",
        usuario=usuario_atual,
        ingressos=ingressos_usuario
    )


@app.route("/evento/<int:indice>/inscrever", methods=["POST"])
def inscrever_evento(indice):
    usuario_atual = obter_usuario_logado()
    if not usuario_atual:
        return redirect(url_for("login"))

    if 0 <= indice < len(eventos):
        evento = eventos[indice]

        if getattr(evento, "criador_email", None) == usuario_atual.email:
            return redirect(url_for("visao_geral"))

        ja_inscrito = any(
            getattr(ing, "evento", None) == evento
            for ing in usuario_atual.consultar_ingressos()
        )
        if ja_inscrito:
            return redirect(url_for("visao_geral"))

        codigo_ingresso = f"ING-{uuid.uuid4().hex[:6].upper()}"
        ingresso = evento.inscrever(codigo_ingresso)

        if ingresso:
            ingresso.evento = evento
            usuario_atual.adicionar_ingresso(ingresso)

    return redirect(url_for("visao_geral"))



@app.route("/meus-eventos")
def meus_eventos():
    usuario_atual = obter_usuario_logado()
    if not usuario_atual:
        return redirect(url_for("login"))

    eventos_do_usuario = [
        e for e in eventos if getattr(e, "criador_email", None) == usuario_atual.email
    ]
    return render_template(
        "meus_eventos.html",
        usuario=usuario_atual,
        eventos=eventos_do_usuario
    )


if __name__ == "__main__":
    app.run(debug=True)
