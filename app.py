from flask import Flask, render_template
from routes.chat_routes import chat_bp

def create_app():
    app = Flask(__name__)

    # Register Blueprints
    app.register_blueprint(chat_bp)

    @app.route('/')
    def home():
        return render_template('index.html')

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

