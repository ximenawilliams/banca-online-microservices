from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI(title="API Gateway Banca en Línea")

class PagoRequest(BaseModel):
    cuenta_origen: str
    cuenta_destino: str
    monto: float

@app.get("/health")
def health():
    return {"status": "ok", "service": "api-gateway"}

@app.get("/api/v1/resumen/{cliente_id}")
def resumen(cliente_id: str):
    cliente = requests.get(f"http://cliente-service/api/v1/clientes/{cliente_id}").json()
    cuentas = requests.get(f"http://cuenta-service/api/v1/cuentas/{cliente_id}").json()

    return {
        "cliente": cliente,
        "cuentas": cuentas
    }

@app.post("/api/v1/pagos")
def pagos(pago: PagoRequest):
    response = requests.post(
        "http://pago-service/api/v1/pagos",
        json=pago.dict()
    )

    return response.json()