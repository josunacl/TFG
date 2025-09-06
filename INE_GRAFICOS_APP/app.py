from dash import Dash
from .components import callbacks as comp_callbacks
from .components import layout as comp_layout



app = Dash(__name__)
app.layout = comp_layout.get_layout()
# 🔹 registra los callbacks
comp_callbacks.register_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True)
