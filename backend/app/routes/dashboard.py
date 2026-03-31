from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func

from app.models import Expense, Income
from app import db

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/", methods=["GET"])
@jwt_required()
def get_dashboard():

    user_id = get_jwt_identity()

    total_income = db.session.query(
        func.sum(Income.amount)
    ).filter_by(user_id=user_id).scalar() or 0

    total_expense = db.session.query(
        func.sum(Expense.amount)
    ).filter_by(user_id=user_id).scalar() or 0

    balance = total_income - total_expense

    category_summary = db.session.query(
        Expense.category,
        func.sum(Expense.amount)
    ).filter_by(user_id=user_id).group_by(
        Expense.category
    ).all()

    category_data = {}

    for category, amount in category_summary:
        category_data[category] = amount

    return jsonify({
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance,
        "expense_by_category": category_data
    })