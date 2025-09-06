import json, requests, os
from .files import ensure_dirs

BASE_URL = "https://servicios.ine.es/wstempus/js/ES"

def get_definicion(tabla_id, raiz="INE_DATA"):
    def_dir, _ = ensure_dirs(tabla_id, raiz)
    file_path = os.path.join(def_dir, f"definicion_{tabla_id}.json")
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    url = f"{BASE_URL}/VARIABLES_TABLA/{tabla_id}"
    r = requests.get(url)
    print("Descargando definición de", url)
    r.raise_for_status()
    definicion = r.json()
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(definicion, f, ensure_ascii=False, indent=2)
    return definicion

def get_datos(tabla_id, raiz="INE_DATA"):
    _, data_dir = ensure_dirs(tabla_id, raiz)
    file_path = os.path.join(data_dir, f"datos_{tabla_id}.json")
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    url = f"{BASE_URL}/DATOS_TABLA/{tabla_id}"
    print("Descargando datos de", url)
    r = requests.get(url)
    r.raise_for_status()
    datos = r.json()
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    return datos
