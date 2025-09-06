# components/callbacks.py
from dash import Input, Output, State, dcc, html, ALL
import pandas as pd
import plotly.express as px
import os, json

from INE_GRAFICOS_APP.ine_api.files import get_path, load_json


def register_callbacks(app):

    # Cargar tablas al elegir operación
    @app.callback(
        Output("dropdown-tabla", "options"),
        Input("dropdown-operacion", "value")
    )
    def actualizar_tablas(op_id):
        print("Actualizar tablas para operación:", op_id)
        if not op_id:
            return []
        path = get_path("TABLAS_OPERACION", op_id)
        if not os.path.exists(path):
            print("Path no existe:", path)
            return []
        tablas = load_json(path)
        return [{"label": t["Nombre"], "value": t["Id"]} for t in tablas]

        # Cargar variables dinámicas al elegir tabla
    @app.callback(
        Output("variable-dropdowns", "children"),
        Input("dropdown-operacion", "value"),
        Input("dropdown-tabla", "value")
    )
    def actualizar_variables(op_id, tabla_id):
        if not (op_id and tabla_id):
            print("No op_id or tabla_id", op_id, tabla_id)
            return []
        path = get_path("VARIABLES_OPERACION", op_id)
        if not os.path.exists(path):
            return []
        variables = load_json(path)

        dropdowns = []
        for var in variables:
            var_id = var["Id"]
            valores_path = get_path("VALORES_VARIABLEOPERACION", f"{var_id}_{op_id}")
            if not os.path.exists(valores_path):
                print("No existe valores_path:", valores_path)
                continue
            valores = load_json(valores_path)

            # 🔥 Ojo aquí: usamos "Id" o "COD" en vez de "Codigo"
            options = []
            for v in valores:
                value = v.get("Id") or v.get("COD") or v.get("Codigo") or ""
                label = v.get("Nombre", str(value))
                options.append({"label": label, "value": str(value)})

            dropdowns.append(
                html.Div([
                    html.Label(var["Nombre"]),
                    dcc.Dropdown(
                        id={"type": "variable-dropdown", "index": var_id},
                        options=options,
                        multi=True
                    )
                ], className="mb-3")
            )
        return dropdowns

     # Actualizar gráfico
    @app.callback(
        Output("grafico", "figure"),
        Input("dropdown-operacion", "value"),
        Input("dropdown-tabla", "value"),
        Input({"type": "variable-dropdown", "index": ALL}, "value"),
    )
    def actualizar_grafico(op_id, tabla_id, valores_seleccionados):
        print("=== Callback actualizar_grafico ===")
        print("Operacion:", op_id, "Tabla:", tabla_id)
        print("Valores seleccionados (raw):", valores_seleccionados)

        if not (op_id and tabla_id):
            return px.scatter(title="Selecciona una operación y tabla")

        # Cargar datos de observaciones
        datos_path = get_path("DATOS_TABLA", tabla_id)
        if not os.path.exists(datos_path):
            print("❌ No existe path datos tabla:", datos_path)
            return px.scatter(title="Datos no encontrados")
        datos = load_json(datos_path)

        # Cargar metadatos de series
        series_path = get_path("SERIES_TABLA", tabla_id)
        if not os.path.exists(series_path):
            print("❌ No existe path series tabla:", series_path)
            return px.scatter(title="Metadatos no encontrados")
        series_meta = load_json(series_path)
        series_lookup = {s["COD"]: s for s in series_meta}

        # Aplanar selección del usuario
        seleccion = [str(v) for sub in valores_seleccionados if sub for v in sub]
        print("Seleccion aplanada:", seleccion)

        registros = []
        for serie in datos:
            cod = serie["COD"]
            meta = series_lookup.get(cod, {})

            # Reunir todas las FK de la serie
            fks = [str(v) for k, v in meta.items() if k.startswith("FK_") and v is not None]

            # Filtrar si hay selección activa
            if seleccion and not all(val in fks for val in seleccion):
                continue

            for obs in serie.get("Data", []):
                registros.append({
                    "COD": cod,
                    "Nombre": meta.get("Nombre", serie.get("Nombre")),
                    "Fecha": pd.to_datetime(obs.get("Fecha"), unit="ms"),
                    "Valor": obs.get("Valor"),
                })

        df = pd.DataFrame(registros)
        if df.empty:
            print("⚠️ DataFrame vacío después de aplicar filtros")
            return px.scatter(title="Sin datos para filtros aplicados")

        print(df.head())
        fig = px.line(
            df,
            x="Fecha",
            y="Valor",
            color="Nombre",
            title=f"Tabla {tabla_id}"
        )
        return fig



