# ine_api/files.py
import os
import json

# Carpeta raíz de los datos
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "INE_DATA")

# Definición de subcarpetas
SUBDIRS = {
    "OPERACION": "OPERACION",
    "VARIABLES_OPERACION": "VARIABLES_OPERACION",
    "VALORES_VARIABLEOPERACION": "VALORES_VARIABLEOPERACION",
    "TABLAS_OPERACION": "TABLAS_OPERACION",
    "SERIES_TABLA": "SERIES_TABLA",
    "DATOS_TABLA": "DATOS_TABLA",
}

# Crear estructura de carpetas si no existe
for sub in SUBDIRS.values():
    os.makedirs(os.path.join(DATA_DIR, sub), exist_ok=True)


def get_path(tipo: str, nombre: str, ext: str = "json") -> str:
    """
    Devuelve la ruta de archivo para un tipo de dato.
    
    Args:
        tipo: clave del SUBDIRS, por ejemplo "OPERACION"
        nombre: identificador del recurso (ej: 'IPV', '25171', etc.)
        ext: extensión del archivo (json o csv)
    """
    if tipo not in SUBDIRS:
        raise ValueError(f"Tipo desconocido: {tipo}")
    subdir = SUBDIRS[tipo]
    # Construir posibles nombres de archivo
    filename1 = f"{tipo}_{nombre}.{ext}"
    filename2 = f"{subdir}_{nombre}.{ext}"

    path1 = os.path.join(DATA_DIR, subdir, filename1)
    path2 = os.path.join(DATA_DIR, subdir, filename2)

    if os.path.exists(path1):
        return path1
    elif os.path.exists(path2):
        return path2
    else:
        return path1
    


def save_json(path: str, data: dict):
    """Guarda un JSON en UTF-8 con indentación bonita."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_json(path: str) -> dict:
    """Carga un JSON desde disco."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
