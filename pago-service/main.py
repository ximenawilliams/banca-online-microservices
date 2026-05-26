from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Pago Service")

class PagoRequest(BaseModel):
    cuenta_origen: str
    cuenta_destino: str
    monto: float

@app.get("/health")
def health():
    return {"status": "ok", "service": "pago-service"}

@app.post("/api/v1/pagos")
def procesar_pago(pago: PagoRequest):

    return {
        "status": "procesado",
        "referencia": "PAY-001",
        "detalle": {
            "cuenta_origen": pago.cuenta_origen,
            "cuenta_destino": pago.cuenta_destino,
            "monto": pago.monto
        }
    }