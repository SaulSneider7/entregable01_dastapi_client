from flask import Flask

from interfaces.login_controller import login_bp
from interfaces.pedido_controller import pedido_bp
from interfaces.cliente_controller import cliente_bp


app = Flask(__name__)

app.secret_key = "ferreteria2026"


app.register_blueprint(login_bp)
app.register_blueprint(pedido_bp)
app.register_blueprint(cliente_bp)



if __name__ == "__main__":
    app.run(debug=True)