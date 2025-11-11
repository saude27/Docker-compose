from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

DB_HOST = os.environ.get('DB_HOST', 'db')
DB_NAME = os.environ.get('DB_NAME', 'flaskdb')
DB_USER = os.environ.get('DB_USER', 'flaskuser')
DB_PASS = os.environ.get('DB_PASS', 'flaskpass')

@app.route('/')
def home():
    return "Flask + Postgres running in Docker Compose!"

@app.route('/add', methods=['POST'])
def add_user():
    name = request.json['name']
    conn = psycopg2.connect(
        host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS
    )
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name) VALUES (%s);", (name,))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'message': f'User {name} added successfully!'})

@app.route('/users', methods=['GET'])
def get_users():
    conn = psycopg2.connect(
        host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS
    )
    cur = conn.cursor()
    cur.execute("SELECT * FROM users;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
