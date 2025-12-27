from flask import Blueprint, render_template, request, redirect, session, url_for
from . import db
from .models import Usuario, Puntaje, Pregunta

app = Blueprint('app', __name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        usuario_nombre = request.form.get('nuevo_usuario') or request.form.get('usuario')
        if usuario_nombre:
            usuario = Usuario.query.filter_by(nombre=usuario_nombre).first()
            if not usuario:
                usuario = Usuario(nombre=usuario_nombre)
                db.session.add(usuario)
                db.session.commit()

            session['usuario_id'] = usuario.id
            session['puntaje'] = 0
            session.pop('categoria', None)

            return redirect(url_for('app.seleccionar_categoria'))

    usuarios = Usuario.query.all()
    return render_template('index.html', usuarios=usuarios)

@app.route('/seleccionar_categoria', methods=['GET', 'POST'])
def seleccionar_categoria():
    if 'usuario_id' not in session:
        return redirect(url_for('app.home'))

    if request.method == 'POST':
        categoria = request.form.get('categoria')
        if categoria:
            session['categoria'] = categoria
            session['puntaje'] = 0
            return redirect(url_for('app.pregunta', id=1))

    categorias = db.session.query(Pregunta.categoria).distinct().all()
    categorias = [c[0] for c in categorias]
    return render_template('categorias.html', categorias=categorias)

@app.route('/pregunta/<int:id>', methods=['GET', 'POST'])
def pregunta(id):
    if 'usuario_id' not in session or 'categoria' not in session:
        return redirect(url_for('app.home'))

    session.setdefault('puntaje', 0)

    usuario_id = session.get('usuario_id')
    categoria = session.get('categoria')

    preguntas = Pregunta.query.filter_by(categoria=categoria).order_by(Pregunta.id.asc()).all()

    if not preguntas:
        # sin preguntas en esa categoría
        return render_template('resumen.html', puntajes=[])

    if id > len(preguntas):
        puntaje_db = Puntaje.query.filter_by(usuario_id=usuario_id, categoria=categoria).first()
        if not puntaje_db:
            puntaje_db = Puntaje(usuario_id=usuario_id, categoria=categoria, puntaje=session['puntaje'], intentos=1)
        else:
            puntaje_db.puntaje += session['puntaje']
            puntaje_db.intentos += 1

        db.session.add(puntaje_db)
        db.session.commit()

        return redirect(url_for('app.resumen'))

    pregunta_actual = preguntas[id - 1]

    if request.method == 'POST':
        seleccion = request.form.get('respuesta')
        if not seleccion:
            return render_template('pregunta.html', pregunta=pregunta_actual, idx=id, total=len(preguntas), error="Elige una opción")

        if seleccion == pregunta_actual.correcta:
            session['puntaje'] += 1

        return redirect(url_for('app.pregunta', id=id + 1))

    return render_template('pregunta.html', pregunta=pregunta_actual, idx=id, total=len(preguntas))

@app.route('/resumen')
def resumen():
    if 'usuario_id' not in session:
        return redirect(url_for('app.home'))

    usuario_id = session.get('usuario_id')
    puntajes = Puntaje.query.filter_by(usuario_id=usuario_id).all()
    return render_template('resumen.html', puntajes=puntajes, puntaje_actual=session.get('puntaje', 0))
