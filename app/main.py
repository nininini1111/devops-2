import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host="db",
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/api/data")
def api_data():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS items (id SERIAL PRIMARY KEY, name TEXT);")
    cur.execute("SELECT COUNT(*) FROM items;")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO items (name) VALUES ('item1'), ('item2');")
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"db": "connected"}), 200

@app.route("/api/items/count")
def items_count():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM items;")
    count = cur.fetchone()[0]
    cur.close()
    conn.close()
    return str(count), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT", 3000)))