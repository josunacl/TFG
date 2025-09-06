import os
import json
import requests
from .files import ensure_dir, load_or_fetch, DATA_DIR, BASE_DIR

# URL base de la API del INE
BASE_URL = "https://servicios.ine.es/wstempus/js/ES"







# ================================
# FUNCIONES DE LA API DEL INE
# ================================

def get_operacion(cod_operacion, raiz=DATA_DIR):
    """Obtiene y guarda los metadatos de una operación"""
    path = os.path.join(raiz, "OPERACION")
    ensure_dir(path)
    file_path = os.path.join(path, f"{cod_operacion}.json")
    url = f"{BASE_URL}/OPERACION/{cod_operacion}"
    return load_or_fetch(file_path, url)


def get_variables_operacion(cod_operacion, raiz=DATA_DIR):
    """Obtiene las variables asociadas a una operación"""
    path = os.path.join(raiz, "VARIABLES_OPERACION")
    ensure_dir(path)
    file_path = os.path.join(path, f"{cod_operacion}.json")
    url = f"{BASE_URL}/VARIABLES_OPERACION/{cod_operacion}"
    return load_or_fetch(file_path, url)


def get_valores_variable(cod_variable, cod_operacion, raiz=DATA_DIR):
    """Obtiene los valores posibles de una variable en una operación"""
    path = os.path.join(raiz, "VALORES_VARIABLEOPERACION")
    ensure_dir(path)
    file_path = os.path.join(path, f"{cod_variable}_{cod_operacion}.json")
    url = f"{BASE_URL}/VALORES_VARIABLEOPERACION/{cod_variable}/{cod_operacion}"
    return load_or_fetch(file_path, url)


def get_tablas_operacion(cod_operacion, raiz=DATA_DIR):
    """Obtiene las tablas asociadas a una operación"""
    path = os.path.join(raiz, "TABLAS_OPERACION")
    ensure_dir(path)
    file_path = os.path.join(path, f"{cod_operacion}.json")
    url = f"{BASE_URL}/TABLAS_OPERACION/{cod_operacion}?det=2"
    return load_or_fetch(file_path, url)


def get_series_tabla(id_tabla, raiz=DATA_DIR):
    """Obtiene las series de una tabla"""
    path = os.path.join(raiz, "SERIES_TABLA")
    ensure_dir(path)
    file_path = os.path.join(path, f"{id_tabla}.json")
    url = f"{BASE_URL}/SERIES_TABLA/{id_tabla}"
    return load_or_fetch(file_path, url)


def get_datos_tabla(id_tabla, raiz=DATA_DIR):
    """Obtiene los datos de una tabla"""
    path = os.path.join(raiz, "DATOS_TABLA")
    ensure_dir(path)
    file_path = os.path.join(path, f"{id_tabla}.json")
    url = f"{BASE_URL}/DATOS_TABLA/{id_tabla}?det=2"
    return load_or_fetch(file_path, url)
