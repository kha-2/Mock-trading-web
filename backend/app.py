from flask import Flask, request, render_template

app = Flask(__name__) # Create Flask instance

allow_routes = ["/", "/login","/stocks", "/orders","/portfolio"]

@app.before_request
def check_route():
    if request.path not in allow_routes:
        return "존재하지 않는 경로 입니다.", 404 

@app.route("/", methods=["GET"])
def home():
    return "Hello, MockTrade"

@app.route("/login")
def login():
    return "Login page"

@app.route("/stocks", methods=["GET"])
def stocks():
    symbol = request.args.get("symbol")
    return f"Stock: {symbol}"

@app.route("/orders", methods=["POST"])
def orders():
    data = request.get_json(silent=True)

    if not isinstance(data,dict):
         return "잘못된 JSON 데이터 입니다.", 400

    symbol = data.get("symbol")
    quantity = data.get("quantity")
    stocks = ["NovaChip", "CoreSilicon", "QuantumSemi", "khaTech", "ShieldNet", "ZeroTrust Labs", "RoboDynamics", "MotionTech", "NexBot", "BioNova", "GeneCore", "VitaLab"]

    if symbol in stocks and isinstance(quantity,int) and not isinstance(quantity, bool) and quantity > 0:
                return f"Stock: {symbol}, Quantity: {quantity}", 200

    else: return "정상적인 입력이 아닙니다.", 400


@app.route("/portfolio")
def portfolio():    
    return "My Portfolio"


if __name__ == "__main__":
    app.run(port=5001, debug=True)