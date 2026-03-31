from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

from app import db
from app.models import Income

income_bp = Blueprint("income", __name__)


# Add Income
@income_bp.route("/", methods=["POST"])
@jwt_required()
def add_income():

    data = request.get_json()
    user_id = get_jwt_identity()

    source = data.get("source")
    amount = data.get("amount")
    date = data.get("date")

    if not source or not amount or not date:
        return jsonify({"error": "Missing required fields"}), 400

    income = Income(
        user_id=user_id,
        source=source,
        amount=amount,
        date=datetime.strptime(date, "%Y-%m-%d").date()
    )

    db.session.add(income)
    db.session.commit()

    return jsonify({"message": "Income added successfully"}), 201


# Get All Income
@income_bp.route("/", methods=["GET"])
@jwt_required()
def get_income():

    user_id = get_jwt_identity()

    incomes = Income.query.filter_by(user_id=user_id).all()

    result = []

    for income in incomes:
        result.append({
            "id": income.id,
            "source": income.source,
            "amount": income.amount,
            "date": income.date
        })

    return jsonify(result)


# Update Income
@income_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def update_income(id):

    user_id = get_jwt_identity()

    income = Income.query.filter_by(id=id, user_id=user_id).first()

    if not income:
        return jsonify({"error": "Income not found"}), 404

    data = request.get_json()

    income.source = data.get("source", income.source)
    income.amount = data.get("amount", income.amount)

    if data.get("date"):
        income.date = datetime.strptime(data.get("date"), "%Y-%m-%d").date()

    db.session.commit()

    return jsonify({"message": "Income updated successfully"})


# Delete Income
@income_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_income(id):

    user_id = get_jwt_identity()

    income = Income.query.filter_by(id=id, user_id=user_id).first()

    if not income:
        return jsonify({"error": "Income not found"}), 404

    db.session.delete(income)
    db.session.commit()

    return jsonify({"message": "Income deleted successfully"})