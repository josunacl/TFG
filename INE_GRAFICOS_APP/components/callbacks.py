import pandas as pd
import plotly.express as px
from dash.dependencies import Input, Output, State, ALL
from app import app
from ine_api.api import get_datos, get_definicion
from ine_api.parser import parse_fecha

tabla_id = 25171
definicion = get_definicion(tabla_id)
variables_info = [
    {"id": v["Id"], "nombre": v["Nombre"], "valores": v["Valores"]}
    for v in definicion["Variables"]
]

@app.callback(
    Output("grafico", "figure"),
    Input("btn-update", "n_clicks"),
    State({"type": "var", "index": ALL}, "value")
)
def actualizar_grafico(n_clicks, selecciones):
    datos = get_datos(tabla_id)

    registros = []
    for serie in datos:
        for obs in serie["Data"]:
            registros.append({
                "Serie": serie["Nombre"],
                "IdSerie": serie["COD"],
                "Fecha": parse_fecha(obs["Fecha"]),
                "Valor": obs["Valor"]
            })
    df = pd.DataFrame(registros).dropna(subset=["Fecha"]).sort_values("Fecha")

    filtros_texto = []
    for var, sel in zip(variables_info, selecciones):
        if sel:
            nombres_sel = [v["Nombre"] for v in var["valores"] if v["Id"] in sel]
            filtros_texto.extend(nombres_sel)

    if filtros_texto:
        df = df[df["Serie"].str.contains("|".join(filtros_texto))]

    if df.empty:
        return px.line(title="No hay datos para esa selecci�n")

    fig = px.line(df, x="Fecha", y="Valor", color="Serie", markers=True)
    fig.update_layout(template="plotly_white", hovermode="x unified")
    return fig
