# main.py
from obtener_urls import obtener_urls
from descargar_videos import descargar_videos
from eliminar_videos import eliminar_registros
import sys

if __name__ == "__main__":
    print("::group::*** Getting video URLs ...")
    urls = obtener_urls()   

    if urls:
        
        print(f"Found {len(urls)} URLs.")
        print("::endgroup::")
        print(f"\n::group::*** Starting video download...")
        estado_descarga = descargar_videos(urls)
        
        if estado_descarga:            
            print("Completed video download.")
            print("::endgroup::")
            print("::group::*** Deleting records from API ...") 
            ok_delete = eliminar_registros()            
            print("::endgroup::")
        else:
            print("\nFailed to download videos.")
            print("::endgroup::")
            sys.exit(1)        
    else:
        print("No URLs found to download.")
        print("::endgroup::")
        sys.exit(1)
