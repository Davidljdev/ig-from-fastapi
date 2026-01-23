# descargar_videos.py
import os
import re
import shutil
from pathlib import Path
import instaloader
import time

# Carpeta donde se guardarán los videos
DOWNLOAD_DIR = Path(__file__).parent / "videos"
SESSION_FILE = Path(__file__).parent / "instaloader_davidljdev"
IG_USERNAME = os.getenv("IG_USERNAME")

# Inicializar Instaloader
L = instaloader.Instaloader(
    dirname_pattern=str(DOWNLOAD_DIR),  # debe ser str, no Path
    download_video_thumbnails=False,
    save_metadata=False,
    post_metadata_txt_pattern=""
)

# Cargar sesión desde archivo
if IG_USERNAME and SESSION_FILE.exists():
    L.load_session_from_file(IG_USERNAME, filename=str(SESSION_FILE))
    print(f"Sesión cargada desde {SESSION_FILE}")
else:
    print("Archivo de sesión no encontrado. Ejecuta:")
    print(f"instaloader -l {IG_USERNAME} --sessionfile ./instaloader_session")

def limpiar_nombre(nombre: str) -> str:
    """
    Limpia el texto para usarlo como nombre de archivo:
    - elimina emojis y caracteres especiales
    - elimina hashtags
    - reemplaza espacios por guiones bajos
    - limita el nombre a 50 caracteres
    """
    nombre = re.sub(r"#\w+", "", nombre)           # eliminar hashtags
    nombre = re.sub(r"[^\w\s-]", "", nombre)       # eliminar emojis y símbolos
    nombre = re.sub(r"\s+", "_", nombre).strip("_") # reemplazar espacios por _
    return nombre[:50] if nombre else "video"

def limpiar_carpeta():
    """Elimina la carpeta 'videos' si existe y la recrea."""
    if DOWNLOAD_DIR.exists():
        shutil.rmtree(DOWNLOAD_DIR)
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

def descargar_videos(urls: list):
    """
    Descarga los videos de Instagram usando Instaloader.
    Cada video se guarda con fecha + descripción limpia.
    """
    if not urls:
        print("There are no URLs to download.")
        return False

    limpiar_carpeta()

    for i, url in enumerate(urls, 1):
        try:
            # Extraer shortcode del enlace
            if "/reel/" in url:
                shortcode = url.split("/reel/")[1].split("/")[0]
            elif "/p/" in url:
                shortcode = url.split("/p/")[1].split("/")[0]
            else:
                print(f"Invalid URL: {url}")
                continue

            # Obtener post con Instaloader
            post = instaloader.Post.from_shortcode(L.context, shortcode)

            if post.is_video:
                # Crear nombre limpio: fecha + primeras 40 letras de caption
                titulo = limpiar_nombre((post.caption or "")[:40])
                #filename = f"{post.date_utc.strftime('%Y%m%d')}_{titulo}.mp4"
                filename = f"{post.date_utc.strftime('%Y%m%d')}_{titulo}"
                filepath = str(DOWNLOAD_DIR / filename)

                print(f"Downloading video {i}/{len(urls)}: {filename}")
                L.download_pic(filename=filepath, url=post.video_url, mtime=post.date_utc)
                print(f"\n")
            else:
                print(f"Post {shortcode} not a video. Skipping.")
            print("Waiting 5 seconds to avoid rate limiting...")
            time.sleep(5)  # evitar rate limiting
        except Exception as e:
            print(f"### Error with {url}: {e}")
            return False
    return True
