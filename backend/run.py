from app import create_app

app = create_app()

@app.route("/")
def home():
    return {"message": "Smart Expense Tracker API Running"}