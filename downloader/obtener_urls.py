# obtener_urls.py
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL_GET = os.getenv("API_URL_GET")

if not API_URL_GET:
    raise ValueError("No se ha definido la variable de entorno API_URL_GET")

def obtener_urls(reintentos: int = 3, espera: int = 3) -> list[str]:
    """
    Obtiene URLs desde la API.
    Reintenta automáticamente para soportar cold start de Render.
    """
    for intento in range(1, reintentos + 1):
        try:
            print(f"Try {intento} of {reintentos} ...")
            response = requests.get(API_URL_GET, timeout=30)
            response.raise_for_status()

            videos = response.json()
            urls = [v["url"] for v in videos if "url" in v]

            return urls

        except requests.RequestException as e:
            print(f"Error getting URLs: {e}")

            if intento < reintentos:
                print(f"Retrying in {espera}s ...\n")
                time.sleep(espera)
            else:
                print("Retries exhausted.")

    return []

if __name__ == "__main__":
    urls = obtener_urls()

    if urls:
        print(f"\nSe obtuvieron {len(urls)} URLs:")
        for url in urls:
            print(url)
    else:
        print("\nNo se obtuvieron URLs.")
