# components/layout.py
import dash_bootstrap_components as dbc
from dash import dcc, html
import os, json
from INE_GRAFICOS_APP.ine_api.files import DATA_DIR, load_json, get_path


def load_local_operaciones():
    """Lista las operaciones almacenadas en disco"""
    oper_dir = os.path.join(DATA_DIR, "OPERACION")
    if not os.path.exists(oper_dir):
        print("No existe oper_dir:", oper_dir)
        return []
    return [
        {"label": op_id.replace("OPERACION_", "").replace(".json", ""), "value": op_id.split("_")[1].split(".")[0]}
        for op_id in os.listdir(oper_dir) if op_id.endswith(".json")
    ]


def get_layout():
    return dbc.Container([
        html.H1("INE Dashboard", className="mb-4"),

        # Selección de operación
        dbc.Row([
            dbc.Col([
                html.Label("Operación"),
                dcc.Dropdown(id="dropdown-operacion",
                             options=load_local_operaciones(),
                             placeholder="Selecciona una operación")
            ])
        ], className="mb-3"),

        # Selección de tabla
        dbc.Row([
            dbc.Col([
                html.Label("Tabla"),
                dcc.Dropdown(id="dropdown-tabla", placeholder="Selecciona una tabla")
            ])
        ], className="mb-3"),

        # Variables dinámicas
        dbc.Row([
            dbc.Col([
                html.Div(id="variable-dropdowns")
            ])
        ], className="mb-3"),

        # Gráfico
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="grafico")
            ])
        ])
    ], fluid=True)
