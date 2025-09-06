import os
import subprocess
import sys

def main():
    # Crear venv si no existe
    if not os.path.exists("venv"):
        subprocess.check_call([sys.executable, "-m", "venv", "venv"])

    # Instalar dependencias
    pip_exec = os.path.join("venv", "Scripts" if os.name == "nt" else "bin", "pip")
    #subprocess.check_call([pip_exec, "install", "--upgrade", "pip"])
    subprocess.check_call([pip_exec, "install", "-r", "requirements.txt"])

    # Ejecutar la app
    python_exec = os.path.join("venv", "Scripts" if os.name == "nt" else "bin", "python")
    subprocess.check_call([python_exec,"INE_GRAFICOS_APP", "app.py"])

if __name__ == "__main__":
    main()
