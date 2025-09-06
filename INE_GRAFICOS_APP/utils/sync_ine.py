# utils/sync_ine.py
import requests
import sys
from INE_GRAFICOS_APP.ine_api.files import get_path, save_json, load_json

BASE_URL = "https://servicios.ine.es/wstempus/js/ES"


def fetch_and_store(tipo: str, url: str, nombre: str):
    """
    Descarga un recurso de la API y lo guarda en disco si no existe.
    
    Args:
        tipo: clave de SUBDIRS (OPERACION, VARIABLES_OPERACION, etc.)
        url: url completa a consultar
        nombre: identificador para el archivo (ejemplo: 'IPV', '25171', etc.)
    """
    path = get_path(tipo, nombre)

    try:
        # Si ya existe, cargar y devolver
        return load_json(path)
    except FileNotFoundError:
        print(f"Descargando {tipo} -> {url}")
        r = requests.get(url)
        r.raise_for_status()
        data = r.json()
        save_json(path, data)
        return data


def sync_operacion(op_id: str):
    """
    Sincroniza toda la información de una operación (ej: 'IPV').
    """
    # 1. Info de la operación
    operacion = fetch_and_store("OPERACION", f"{BASE_URL}/OPERACION/{op_id}", op_id)

    # 2. Variables de la operación
    variables = fetch_and_store("VARIABLES_OPERACION", f"{BASE_URL}/VARIABLES_OPERACION/{op_id}", op_id)

    # 3. Valores de cada variable
    for var in variables:
        var_id = var["Id"]
        fetch_and_store(
            "VALORES_VARIABLEOPERACION",
            f"{BASE_URL}/VALORES_VARIABLEOPERACION/{var_id}/{op_id}",
            f"{var_id}_{op_id}"
        )

    # 4. Tablas de la operación (det=2 para info extendida)
    tablas = fetch_and_store("TABLAS_OPERACION", f"{BASE_URL}/TABLAS_OPERACION/{op_id}?det=2", op_id)

    # 5. Series y datos de cada tabla
    for tabla in tablas:
        tabla_id = tabla["Id"]
        fetch_and_store("SERIES_TABLA", f"{BASE_URL}/SERIES_TABLA/{tabla_id}", tabla_id)
        fetch_and_store("DATOS_TABLA", f"{BASE_URL}/DATOS_TABLA/{tabla_id}?det=2", tabla_id)


def main():
    if len(sys.argv) < 2:
        print("Uso: python -m INE_GRAFICOS_APP.utils.sync_ine <OPERACION_ID>")
        sys.exit(1)

    op_id = sys.argv[1]
    sync_operacion(op_id)


if __name__ == "__main__":
    main()
