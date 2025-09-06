from dash import Dash
from .components.layout import get_layout
import components.callbacks  # importa para registrar callbacks

app = Dash(__name__)
app.layout = get_layout()

if __name__ == "__main__":
    app.run(debug=True)
