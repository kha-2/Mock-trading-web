const stocks = [
            {
                "name": "NovaChip",
                "price": 50000
            },
            {
                "name": "CoreSilicon",
                "price": 3000
            },
            {
                "name": "QuantumSemi",
                "price": 100000
            },
            {
                "name": "khaTech",
                "price": 75000 
            },
            {
                "name": "ShieldNet",
                "price": 15000 
            },
            {
                "name": "ZeroTrust Labs",
                "price": 20000 
            },
            {
                "name": "RoboDynamics",
                "price": 700 
            },
            {
                "name": "MotionTech",
                "price": 81000 
            },
            {
                "name": "NexBot",
                "price": 32000 
            },
            {
                "name": "BioNova",
                "price": 12000 
            },
            {
                "name": "GeneCore",
                "price": 23000 
            },
            {
                "name": "VitaLab",
                "price": 44000 
            },

        ];


function calculateOrder(price, quantity){
    return price * quantity;
};

const quantity = 3;
const total = calculateOrder(stocks[0].price, quantity);

console.log(`종목명: ${stocks[0].name}`);
console.log(`주당 가격: ${stocks[0].price}`);
console.log(`주문 수량: ${quantity}`);
console.log(`총 주문 금액: ${total}`);