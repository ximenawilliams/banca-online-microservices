from fastapi import FastAPI

app = FastAPI(title="Cliente Service")

@app.get("/health")
def health():
    return {"status": "ok", "service": "cliente-service"}

@app.get("/api/v1/clientes/{cliente_id}")
def obtener_cliente(cliente_id: str):
    return {
        "cliente_id": cliente_id,
        "nombre": "Cliente Demo",
        "estado": "activo",
        "segmento": "banca-personal"
    }