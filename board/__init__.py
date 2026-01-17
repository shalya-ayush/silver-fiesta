from flask import Flask
from board import pages

def create_app(): #Factory function to create and configure the Flask application

    app = Flask(__name__)
    
    app.register_blueprint(pages.bp)
    return app

