# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import date

app = FastAPI(title="Inner Light API", description="API básica para gestión emocional", version="1.0")

# -------- MODELOS --------
class Emocion(BaseModel):
    id: int
    fecha: date
    emocion: str
    nota: str | None = None

# -------- BASE DE DATOS SIMULADA --------
emociones: List[Emocion] = []

# -------- ENDPOINTS --------
@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API de Inner Light"}

@app.get("/emociones", response_model=List[Emocion])
def listar_emociones():
    return emociones

@app.get("/emociones/{emocion_id}")
def obtener_emocion(emocion_id: int):
    for e in emociones:
        if e.id == emocion_id:
            return e
    raise HTTPException(status_code=404, detail="Emoción no encontrada")

@app.post("/emociones")
def crear_emocion(emocion: Emocion):
    emociones.append(emocion)
    return {"mensaje": "Emoción registrada correctamente", "emocion": emocion}

@app.put("/emociones/{emocion_id}")
def actualizar_emocion(emocion_id: int, datos: Emocion):
    for i, e in enumerate(emociones):
        if e.id == emocion_id:
            emociones[i] = datos
            return {"mensaje": "Emoción actualizada", "emocion": datos}
    raise HTTPException(status_code=404, detail="Emoción no encontrada")

@app.delete("/emociones/{emocion_id}")
def eliminar_emocion(emocion_id: int):
    for e in emociones:
        if e.id == emocion_id:
            emociones.remove(e)
            return {"mensaje": "Emoción eliminada"}
    raise HTTPException(status_code=404, detail="Emoción no encontrada")


if __name__ == "__main__":
    import os
    import uvicorn

    port = int(os.environ.get("PORT", 8000))
    # Bind to 0.0.0.0 so hosting platforms can reach the app when they set PORT
    uvicorn.run("main:app", host="0.0.0.0", port=port)
