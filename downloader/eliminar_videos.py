# eliminar_videos.py
import os
import time
import requests
from datetime import date
from dotenv import load_dotenv

load_dotenv()

API_URL_DELETE = os.getenv("API_URL")

if not API_URL_DELETE:
    raise ValueError("No se ha definido la variable de entorno API_URL")

def eliminar_registros(
    fecha: str | None = None,
    reintentos: int = 3,
    espera: int = 5
) -> bool:
    if not fecha:
        fecha = date.today().isoformat()

    params = {"delete_date": fecha}

    for intento in range(1, reintentos + 1):
        try:
            print(f"Delete try {intento}/{reintentos} with date {fecha}")

            response = requests.delete(
                API_URL_DELETE,
                params=params,
                timeout=30
            )
            response.raise_for_status()

            print("Records deleted successfully.")
            return True

        except requests.RequestException as e:
            print(f"Error deleting records: {e}")

            if intento < reintentos:
                print(f"Retrying in {espera}s...\n")
                time.sleep(espera)
            else:
                print("Retries exhausted.")

    return False


if __name__ == "__main__":
    ok = eliminar_registros()
    print("OK" if ok else "FALLO")
