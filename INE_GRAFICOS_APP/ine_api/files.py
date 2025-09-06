import os

RAIZ = "INE_DATA"

def ensure_dirs(tabla_id, raiz=RAIZ):
    base = os.path.join(raiz, f"TABLA_{tabla_id}")
    def_dir = os.path.join(base, "DEFINICION")
    data_dir = os.path.join(base, "DATOS")
    os.makedirs(def_dir, exist_ok=True)
    os.makedirs(data_dir, exist_ok=True)
    return def_dir, data_dir
