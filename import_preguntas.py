import json
import unicodedata

from app import create_app, db
from app.models import Pregunta

def norm_cat(s: str) -> str:
    s = s.strip().lower()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s

def main():
    app = create_app()
    with app.app_context():
        with open("data/preguntas_import.json", "r", encoding="utf-8") as f:
            items = json.load(f)

        insertadas = 0
        saltadas = 0

        for it in items:
            categoria = norm_cat(it["categoria"])
            texto = it["texto"].strip()
            opciones = it["opciones"]
            correcta = it["correcta"].strip()

            # Validación básica
            if correcta not in opciones:
                print(f"❌ Correcta no está en opciones: {texto}")
                continue

            # Evitar duplicados: misma categoría + mismo texto
            existe = Pregunta.query.filter_by(categoria=categoria, texto=texto).first()
            if existe:
                saltadas += 1
                continue

            p = Pregunta(
                categoria=categoria,
                texto=texto,
                opciones=opciones,
                correcta=correcta
            )
            db.session.add(p)
            insertadas += 1

        db.session.commit()
        print(f"✅ Importación lista. Insertadas: {insertadas}, saltadas (duplicadas): {saltadas}")

if __name__ == "__main__":
    main()
