from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
import os
from routes import camera_routes, dashboard_routes, quiz_routes

load_dotenv()

app = Flask(__name__)
CORS(app)

# Register blueprints
app.register_blueprint(camera_routes.bp)
app.register_blueprint(dashboard_routes.bp)
app.register_blueprint(quiz_routes.bp)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/', methods=['GET'])
def index():
    return jsonify({'message': 'Posture Monitoring System API'}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
