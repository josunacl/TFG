import os
import sys
import subprocess

from .app import app  # Importamos la app Dash

def ensure_requirements():
    """Comprueba e instala los paquetes del requirements.txt"""
    req_file = os.path.join(os.path.dirname(__file__), "requirements.txt")
    if os.path.exists(req_file):
        python_exec = sys.executable
        try:
            subprocess.check_call([python_exec, "-m", "pip", "install", "-r", req_file])
        except subprocess.CalledProcessError as e:
            print("❌ Error instalando dependencias:", e)
            sys.exit(1)
    else:
        print("⚠️ No se encontró requirements.txt, se asume que ya están instaladas las dependencias.")

def main():
    #ensure_requirements()
    app.run(debug=True, port=8050)

if __name__ == "__main__":
    main()
