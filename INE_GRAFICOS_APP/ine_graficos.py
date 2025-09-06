from dash import Dash, dcc, html, Input, Output, State
import requests
import pandas as pd
import plotly.express as px
import os, json

BASE_URL = "https://servicios.ine.es/wstempus/js/ES"
RAIZ = "RAIZ"

operacion = "IPV"       # Operación
tabla_id = 25171        # Tabla específica

# === Gestión de ficheros locales ===
def ensure_dirs(tabla_id, raiz=RAIZ):
    base_path = os.path.join(raiz, f"TABLA_{tabla_id}")
    def_dir = os.path.join(base_path, "DEFINICION")
    data_dir = os.path.join(base_path, "DATOS")
    os.makedirs(def_dir, exist_ok=True)
    os.makedirs(data_dir, exist_ok=True)
    return def_dir, data_dir

def get_definicion(tabla_id, operacion, raiz=RAIZ):
    def_dir, _ = ensure_dirs(tabla_id, raiz)
    file_path = os.path.join(def_dir, f"definicion_{tabla_id}.json")

    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    url = f"{BASE_URL}/VARIABLES_OPERACION/{operacion}"
    r = requests.get(url)
    definicion = r.json()

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(definicion, f, ensure_ascii=False, indent=2)

    return definicion

def get_valores_variable(var_id, operacion, tabla_id, raiz=RAIZ):
    def_dir, _ = ensure_dirs(tabla_id, raiz)
    file_path = os.path.join(def_dir, f"valores_{tabla_id}_{var_id}.json")

    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    url = f"{BASE_URL}/VALORES_VARIABLEOPERACION/{var_id}/{operacion}"
    r = requests.get(url)
    valores = r.json()

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(valores, f, ensure_ascii=False, indent=2)

    return valores

def get_datos(tabla_id, raiz=RAIZ):
    _, data_dir = ensure_dirs(tabla_id, raiz)
    file_path = os.path.join(data_dir, f"datos_{tabla_id}.json")

    # Si existe, leerlo
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # Si no existe, descargar TODO
    url = f"{BASE_URL}/DATOS_TABLA/{tabla_id}"
    r = requests.get(url)
    r.raise_for_status()
    datos = r.json()

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

    return datos



# === Carga inicial de metadatos ===
variables = get_definicion(tabla_id, operacion)
variables_info = []
for var in variables:
    valores = get_valores_variable(var["Id"], operacion, tabla_id)
    variables_info.append({"id": var["Id"], "nombre": var["Nombre"], "valores": valores})

# === App Dash ===
app = Dash(__name__)

dropdowns = []
for var in variables_info:
    dropdowns.append(html.Label(var["nombre"]))
    dropdowns.append(
        dcc.Dropdown(
            id=f"var-{var['id']}",
            options=[{"label": v["Nombre"], "value": v["Id"]} for v in var["valores"]],
            value=[var["valores"][0]["Id"]],
            multi=True
        )
    )

app.layout = html.Div([
    html.H2(f"Tabla {tabla_id} – {definicion['Nombre']}", style={"textAlign": "center"}),

    html.Div(dropdowns, style={"display": "grid", "gridTemplateColumns": "1fr 1fr", "gap": "20px"}),

    html.Div([
        html.Button("Actualizar gráfico", id="btn-update", n_clicks=0,
                    style={"backgroundColor": "#2c7be5", "color": "white", "padding": "10px 20px",
                           "border": "none", "borderRadius": "5px", "cursor": "pointer"})
    ], style={"textAlign": "center", "margin": "20px"}),

    dcc.Graph(id="grafico", style={"height": "700px"})
], style={"fontFamily": "Arial, sans-serif", "maxWidth": "1200px", "margin": "0 auto"})


@app.callback(
    Output("grafico", "figure"),
    Input("btn-update", "n_clicks"),
    [State(f"var-{var['id']}", "value") for var in variables_info]
)
def actualizar_grafico(n_clicks, *selecciones):
    # 1. Cargar todos los datos en memoria (una sola vez)
    datos = get_datos(tabla_id)

    # 2. Convertir a DataFrame
    registros = []
    for serie in datos:
        for obs in serie["Data"]:
            registros.append({
                "Serie": serie["Nombre"],
                "IdSerie": serie["COD"],  # por si quieres filtrar más adelante
                "Fecha": obs["Fecha"],
                "Valor": obs["Valor"]
            })
    df = pd.DataFrame(registros)

    # 3. Filtrar en local en función de las selecciones
    filtros_texto = []
    for var, sel in zip(variables_info, selecciones):
        if sel:
            nombres_sel = [
                v["Nombre"] for v in var["valores"] if v["Id"] in sel
            ]
            filtros_texto.extend(nombres_sel)

    if filtros_texto:
        df = df[df["Serie"].str.contains("|".join(filtros_texto))]

    # 4. Preparar gráfico
    if df.empty:
        return px.line(title="No hay datos para esa selección")

    df["Fecha"] = df["Fecha"].apply(parse_fecha)
    df = df.dropna(subset=["Fecha"])  # quitar nulos
    df = df.sort_values("Fecha")

    fig = px.line(
        df,
        x="Fecha",
        y="Valor",
        color="Serie",
        title=f"Tabla {tabla_id} – {definicion['Nombre']}",
        markers=True
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Periodo",
        yaxis_title="Valor",
        legend_title="Serie",
        font=dict(size=14),
        hovermode="x unified",
        margin=dict(l=40, r=40, t=60, b=40)
    )

    return fig


if __name__ == "__main__":
    app.run(debug=True)
