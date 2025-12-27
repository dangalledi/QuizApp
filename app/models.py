from . import db

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    puntajes = db.relationship('Puntaje', backref='usuario', lazy=True)

class Puntaje(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    categoria = db.Column(db.String(50), nullable=False)
    puntaje = db.Column(db.Integer, default=0)
    intentos = db.Column(db.Integer, default=0)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)

class Pregunta(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    texto = db.Column(db.String(200), nullable=False)
    opciones = db.Column(db.JSON, nullable=False)
    correcta = db.Column(db.String(50), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
