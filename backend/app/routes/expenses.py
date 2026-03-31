from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

from app import db
from app.models import Expense

expenses_bp = Blueprint("expenses", __name__)


# Add Expense
@expenses_bp.route("/", methods=["POST"])
@jwt_required()
def add_expense():
    data = request.get_json()
    user_id = get_jwt_identity()

    category = data.get("category")
    amount = data.get("amount")
    description = data.get("description")
    date = data.get("date")

    if not category or not amount or not date:
        return jsonify({"error": "Missing required fields"}), 400

    expense = Expense(
        user_id=user_id,
        category=category,
        amount=amount,
        description=description,
        date=datetime.strptime(date, "%Y-%m-%d").date()
    )

    db.session.add(expense)
    db.session.commit()

    return jsonify({"message": "Expense added successfully"}), 201


# Get All Expenses
@expenses_bp.route("/", methods=["GET"])
@jwt_required()
def get_expenses():
    user_id = get_jwt_identity()

    expenses = Expense.query.filter_by(user_id=user_id).all()

    result = []

    for expense in expenses:
        result.append({
            "id": expense.id,
            "category": expense.category,
            "amount": expense.amount,
            "description": expense.description,
            "date": expense.date
        })

    return jsonify(result)


# Update Expense
@expenses_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def update_expense(id):
    user_id = get_jwt_identity()

    expense = Expense.query.filter_by(id=id, user_id=user_id).first()

    if not expense:
        return jsonify({"error": "Expense not found"}), 404

    data = request.get_json()

    expense.category = data.get("category", expense.category)
    expense.amount = data.get("amount", expense.amount)
    expense.description = data.get("description", expense.description)

    if data.get("date"):
        expense.date = datetime.strptime(data.get("date"), "%Y-%m-%d").date()

    db.session.commit()

    return jsonify({"message": "Expense updated successfully"})


# Delete Expense
@expenses_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_expense(id):
    user_id = get_jwt_identity()

    expense = Expense.query.filter_by(id=id, user_id=user_id).first()

    if not expense:
        return jsonify({"error": "Expense not found"}), 404

    db.session.delete(expense)
    db.session.commit()

    return jsonify({"message": "Expense deleted successfully"})