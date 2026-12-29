from flask import Flask, request, render_template, jsonify

app = Flask(
     __name__,
     template_folder=r"C:\Users\hyeon\psh\Mock-trading-web\frontend\templates",
     static_folder=r"C:\Users\hyeon\psh\Mock-trading-web\frontend\static"
) # Create Flask instance

stocks = [
            {
                "stock": "NovaChip",
                "price": 50000
            },
            {
                "stock": "CoreSilicon",
                "price": 3000
            },
            {
                "stock": "QuantumSemi",
                "price": 100000
            },
            {
                "stock": "khaTech",
                "price": 75000 
            },
            {
                "stock": "ShieldNet",
                "price": 15000 
            },
            {
                "stock": "ZeroTrust Labs",
                "price": 20000 
            },
            {
                "stock": "RoboDynamics",
                "price": 700 
            },
            {
                "stock": "MotionTech",
                "price": 81000 
            },
            {
                "stock": "NexBot",
                "price": 32000 
            },
            {
                "stock": "BioNova",
                "price": 12000 
            },
            {
                "stock": "GeneCore",
                "price": 23000 
            },
            {
                "stock": "VitaLab",
                "price": 44000 
            },

        ]

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/stocks", methods=["GET"])
def stock_detail():
    symbol = request.args.get("symbol")
    return f"Stock: {symbol}"

@app.route("/orders", methods=["POST"])
def orders():
    data = request.get_json(silent=True)

    if not isinstance(data,dict):
         return "잘못된 JSON 데이터 입니다.", 400

    symbol = data.get("symbol")
    quantity = data.get("quantity")

    stock_item = [item["stock"] for item in stocks]

    if symbol in stock_item and isinstance(quantity,int) and not isinstance(quantity, bool) and quantity > 0:
                return f"Stock: {symbol}, Quantity: {quantity}", 200

    else: return "정상적인 입력이 아닙니다.", 400


@app.route("/portfolio")
def portfolio():    
    return "My Portfolio"

@app.route("/api/stocks", methods=["GET"])
def stock_list():
    return jsonify(stocks),200 


if __name__ == "__main__":
    app.run(port=5001, debug=True)