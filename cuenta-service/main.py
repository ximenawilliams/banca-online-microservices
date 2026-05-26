from fastapi import FastAPI

app = FastAPI(title="Cuenta Service")

@app.get("/health")
def health():
    return {"status": "ok", "service": "cuenta-service"}

@app.get("/api/v1/cuentas/{cliente_id}")
def obtener_cuentas(cliente_id: str):
    return {
        "cliente_id": cliente_id,
        "cuentas": [
            {"tipo": "ahorro", "saldo": 1500.75},
            {"tipo": "corriente", "saldo": 820.10}
        ]
    }
