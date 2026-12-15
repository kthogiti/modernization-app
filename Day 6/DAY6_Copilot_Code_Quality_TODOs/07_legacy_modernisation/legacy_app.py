# LEGACY SOURCE – supplied for analysis and modernization.
from flask import Flask, request, jsonify

app = Flask(__name__)

accounts = [
    {"id": 101, "name": "John", "balance": 50000},
    {"id": 102, "name": "David", "balance": 25000},
]


@app.route("/accounts", methods=["GET"])
def get_accounts():
    return jsonify(accounts)


@app.route("/accounts", methods=["POST"])
def create_account():
    data = request.get_json()
    if data is None:
        return jsonify({"error": "Invalid request"}), 400
    if "name" not in data:
        return jsonify({"error": "Name required"}), 400
    if "balance" not in data:
        return jsonify({"error": "Balance required"}), 400
    if data["balance"] < 0:
        return jsonify({"error": "Invalid balance"}), 400

    account = {
        "id": len(accounts) + 101,
        "name": data["name"],
        "balance": data["balance"],
    }
    accounts.append(account)
    return jsonify(account), 201


@app.route("/accounts/<int:account_id>", methods=["GET"])
def get_account(account_id):
    for account in accounts:
        if account["id"] == account_id:
            return jsonify(account)
    return jsonify({"error": "Account not found"}), 404


@app.route("/accounts/<int:account_id>/deposit", methods=["POST"])
def deposit(account_id):
    data = request.get_json()
    amount = data["amount"]
    if amount <= 0:
        return jsonify({"error": "Invalid amount"}), 400

    for account in accounts:
        if account["id"] == account_id:
            account["balance"] += amount
            return jsonify(account)

    return jsonify({"error": "Account not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
