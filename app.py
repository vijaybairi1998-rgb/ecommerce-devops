from flask import Flask, render_template, redirect, url_for, session, request

app = Flask(__name__)
app.secret_key = "ecommerce-project-secret-key"

products = [
    {
        "id": 1,
        "name": "Premium Laptop",
        "price": 55000,
        "category": "Electronics",
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600"
    },
    {
        "id": 2,
        "name": "Smartphone",
        "price": 25000,
        "category": "Electronics",
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600"
    },
    {
        "id": 3,
        "name": "Headphones",
        "price": 2000,
        "category": "Accessories",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600"
    },
    {
        "id": 4,
        "name": "Smart Watch",
        "price": 5000,
        "category": "Accessories",
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600"
    }
]


@app.context_processor
def common_data():
    return {"cart_count": sum(session.get("cart", {}).values())}


@app.route("/")
def home():
    return render_template("index.html", products=products)


@app.route("/products")
def product_list():
    search = request.args.get("search", "").lower()
    filtered = [p for p in products if search in p["name"].lower()]
    return render_template("products.html", products=filtered)


@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return "Product not found", 404
    return render_template("product.html", product=product)


@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    if any(p["id"] == product_id for p in products):
        cart = session.get("cart", {})
        key = str(product_id)
        cart[key] = cart.get(key, 0) + 1
        session["cart"] = cart
    return redirect(url_for("cart"))


@app.route("/cart")
def cart():
    cart_items = []
    total = 0

    for product_id, quantity in session.get("cart", {}).items():
        product = next((p for p in products if p["id"] == int(product_id)), None)
        if product:
            item = product.copy()
            item["quantity"] = quantity
            item["subtotal"] = product["price"] * quantity
            total += item["subtotal"]
            cart_items.append(item)

    return render_template("cart.html", cart_items=cart_items, total=total)


@app.route("/remove-from-cart/<int:product_id>")
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)
    session["cart"] = cart
    return redirect(url_for("cart"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    if request.method == "POST":
        session.pop("cart", None)
        return render_template("checkout.html", success=True)
    return render_template("checkout.html", success=False)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
