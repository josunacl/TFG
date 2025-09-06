from dash import html, dcc
from ..ine_api.api import get_definicion

tabla_id = 25171
definicion = get_definicion(tabla_id)
variables_info = [
    {"id": v["Id"], "nombre": v["Nombre"], "valores": v["Valores"]}
    for v in definicion["Variables"]
]

def get_layout():
    dropdowns = []
    for i, var in enumerate(variables_info):
        dropdowns.append(
            html.Div([
                html.Label(var["nombre"]),
                dcc.Dropdown(
                    id={"type": "var", "index": i},
                    options=[{"label": val["Nombre"], "value": val["Id"]} for val in var["valores"]],
                    multi=True
                )
            ])
        )
    return html.Div([
        html.H2(f"Tabla {tabla_id} ? {definicion['Nombre']}", style={"textAlign": "center"}),
        html.Div(dropdowns, style={"display": "grid", "gridTemplateColumns": "1fr 1fr", "gap": "20px"}),
        html.Button("Actualizar grafico", id="btn-update", n_clicks=0),
        dcc.Graph(id="grafico", style={"height": "700px"})
    ])
