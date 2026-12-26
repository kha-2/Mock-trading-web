from flask import Flask

app = Flask(__name__) # Create Flask instance

@app.route("/", methods=["GET"])
def home():
    return "Hello, MockTrade"

@app.route("/login")
def login():
    return "Login page"
@app.route("/stocks")
def stocks():
    return "Stock List"
@app.route("/portfolio")
def portfolio():    
    return "My Portfolio"

if __name__ == "__main__":
    app.run(port=5001, debug=True)