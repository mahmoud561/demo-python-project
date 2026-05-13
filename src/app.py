from flask import Flask, jsonify, request
from sqlalchemy import create_engine
import redis
import requests

app = Flask(__name__)
r = redis.Redis(host='localhost', port=6379)

@app.route('/trips', methods=['GET'])
def get_trips():
    trips = [
        {"id": 1, "destination": "Paris", "duration": 7},
        {"id": 2, "destination": "Tokyo", "duration": 14},
    ]
    return jsonify(trips)

@app.route('/trips', methods=['POST'])
def create_trip():
    data = request.get_json()
    return jsonify({"message": "Trip created", "data": data}), 201

@app.route('/users/<int:user_id>/trips', methods=['GET'])
def get_user_trips(user_id):
    return jsonify({"user_id": user_id, "trips": []})

if __name__ == '__main__':
    app.run(debug=True)
