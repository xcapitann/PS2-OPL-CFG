import os
import json

def convertir_carpetas_a_json():
    # Ruta de la carpeta donde están tus archivos .cfg
    # '.' significa que buscará en la misma carpeta donde pongas el script
    directorio_cfg = './CFG' 
    archivo_salida = 'ps2_db.json'
    
    # Crear la carpeta CFG si no existe (solo para evitar errores)
    if not os.path.exists(directorio_cfg):
        print(f"⚠️ La carpeta {directorio_cfg} no existe. Créala y coloca tus archivos .cfg ahí.")
        return

    base_datos = {"games": []}
    archivos = [f for f in os.listdir(directorio_cfg) if f.endswith('.cfg')]

    print(f"🔍 Encontrados {len(archivos)} archivos .cfg para procesar...")

    for nombre_archivo in archivos:
        game_id = nombre_archivo.replace('.cfg', '')
        ruta_completa = os.path.join(directorio_cfg, nombre_archivo)
        
        titulo = "Unknown"
        cfg_version = "7"

        # Leer el contenido del archivo .cfg
        with open(ruta_completa, 'r', encoding='utf-8', errors='ignore') as f:
            for linea in f:
                if 'Title=' in linea:
                    titulo = linea.split('=')[1].strip()
                if 'CfgVersion=' in linea:
                    cfg_version = linea.split('=')[1].strip()

        # Limpiar ID para búsqueda de carátulas
        clean_id = game_id.replace('_', '').replace('.', '')
        region = "NTSC-U" if any(x in game_id for x in ["SLUS", "SCUS"]) else "PAL"

        # Agregar a la estructura JSON
        base_datos["games"].append({
            "id": game_id,
            "clean_id": clean_id,
            "real_title": titulo,
            "region": region,
            "cfg_version": cfg_version,
            "art_name": f"{game_id}_COV.jpg"
        })

    # Guardar el resultado
    with open(archivo_salida, 'w', encoding='utf-8') as f:
        json.dump(base_datos, f, indent=4, ensure_ascii=False)

    print(f"✅ ¡Listo! Se ha creado '{archivo_salida}' con {len(base_datos['games'])} juegos.")

if __name__ == "__main__":
    convertir_carpetas_a_json()