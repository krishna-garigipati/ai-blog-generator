from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from routes import blog_bp
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__, template_folder='../frontend', static_folder='../frontend')
CORS(app)

# Register blueprints
app.register_blueprint(blog_bp)

@app.route('/')
def index():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000, use_reloader=False)