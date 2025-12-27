# Quiz App (Flask + SQLite)

Pequeña app web para practicar preguntas tipo test por **categorías**, con **usuarios** y **puntajes acumulados** por categoría.  
Corre localmente (ideal para Raspberry Pi) usando **Flask** + **SQLite**.

---

## ✅ ¿Qué hace?

1. **Inicio (`/`)**
   - Permite elegir un usuario existente o crear uno nuevo.
2. **Seleccionar categoría (`/seleccionar_categoria`)**
   - Muestra categorías disponibles (según las preguntas en la base de datos).
3. **Juego (`/pregunta/<id>`)**
   - Muestra preguntas con alternativas.
   - Suma puntaje en la sesión cuando aciertas.
4. **Resumen (`/resumen`)**
   - Muestra el puntaje de la partida actual.
   - Muestra histórico acumulado por categoría (total + intentos).

---

## 🧱 Tecnologías

- Python 3.11+
- Flask
- Flask-SQLAlchemy
- SQLite (base de datos local)

---

## 📁 Estructura del proyecto

```
.
├── app
│ ├── init.py # create_app(), config Flask/SQLAlchemy
│ ├── models.py # Modelos (Usuario, Puntaje, Pregunta)
│ ├── routes.py # Rutas (Blueprint)
│ ├── static
│ │ ├── styles.css
│ │ └── images/
│ └── templates
│ ├── index.html
│ ├── categorias.html
│ ├── pregunta.html
│ └── resumen.html
├── instance
│ └── app.db # SQLite (base de datos real)
├── data
│ └── preguntas.json # (Opcional) data base para importar
├── import_preguntas.py # Script para cargar preguntas a la BD
├── requirements.txt
└── run.py # Entry point para levantar Flask
```

---

## 🚀 Cómo levantar la app

### 1) Activar el entorno virtual
```bash
source venv/bin/activate
```

### 2) Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3) Levantar el servidor

```bash
python run.py
```

Luego abre:

* Local: `http://127.0.0.1:5000`
* En red (si `run.py` usa host 0.0.0.0): `http://<IP-DE-TU-RPI>:5000`

---

## 🗃️ Base de Datos

La app usa SQLite. El archivo se guarda en:

```
instance/app.db
```

### Tablas principales

#### `Usuario`

* `id` (int, PK)
* `nombre` (string, único)

#### `Pregunta`

* `id` (int, PK)
* `texto` (string)
* `opciones` (JSON / lista)
* `correcta` (string) → guarda el texto exacto de la opción correcta
* `categoria` (string)

#### `Puntaje`

* `id` (int, PK)
* `categoria` (string)
* `puntaje` (int) → acumulado por categoría
* `intentos` (int) → cuántas veces jugó esa categoría
* `usuario_id` (FK → Usuario.id)

---

## ➕ Importar preguntas nuevas a la BD

### Usando script `import_preguntas.py` (recomendado)

1. Edita el archivo `data/preguntas.json` (o la fuente que uses).
2. Ejecuta:

```bash
python import_preguntas.py
```

Esto insertará preguntas en `instance/app.db`.

> Recomendación: evita duplicar preguntas idénticas (mismo `texto` y `categoria`).

---

## 🧪 Comandos útiles

### Ver cuántas preguntas hay por categoría

```bash
python -c "from app import create_app; from app.models import Pregunta; from sqlalchemy import func; app=create_app(); \
with app.app_context(): \
    print(Pregunta.query.with_entities(Pregunta.categoria, func.count(Pregunta.id)).group_by(Pregunta.categoria).all())"
```

---
