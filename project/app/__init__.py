from flask import Flask
from .routes import komnata


def create_app():
    app = Flask(__name__)
    app.register_blueprint(komnata) 
    return app

app = create_app()
