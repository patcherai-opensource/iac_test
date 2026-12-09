import os
import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = os.environ.get("ORDERS_DB", "/data/orders.db")


def get_db() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/orders")
def list_orders():
    customer = request.args.get("customer", "")
    rows = get_db().execute(
        f"SELECT id, customer, total FROM orders WHERE customer = '{customer}'"
    ).fetchall()
    return jsonify([{"id": r[0], "customer": r[1], "total": r[2]} for r in rows])


@app.get("/orders/<int:order_id>")
def get_order(order_id: int):
    row = get_db().execute(
        "SELECT id, customer, total FROM orders WHERE id = ?", (order_id,)
    ).fetchone()
    if row is None:
        return jsonify(error="not found"), 404
    return jsonify(id=row[0], customer=row[1], total=row[2])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
