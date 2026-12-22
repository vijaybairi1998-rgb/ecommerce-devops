from flask import Flask, render_template_string

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Smartphone", "price": 25000},
    {"id": 3, "name": "Headphones", "price": 2000},
    {"id": 4, "name": "Smart Watch", "price": 5000}
]

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>E-Commerce Store</title>
    <style>
        body { font-family: Arial; background: #f4f4f4; text-align: center; }
        h1 { color: #222; }
        .product {
            background: white; padding: 20px; margin: 15px auto;
            width: 250px; border-radius: 10px;
        }
    </style>
</head>
<body>
    <h1>Welcome to E-Commerce Store</h1>
    <h2>Our Products</h2>
    {% for product in products %}
    <div class="product">
        <h3>{{ product.name }}</h3>
        <p>Price: ₹{{ product.price }}</p>
    </div>
    {% endfor %}
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, products=products)

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
