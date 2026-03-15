from flask import Flask, render_template, request
from models.food import FoodItem
from models.customer import RegularCustomer, VIPCustomer, StudentCustomer
app = Flask(__name__)
foods = {
    "burger": FoodItem("Burger", 200),
    "pizza": FoodItem("Pizza", 500),
    "pasta": FoodItem("Pasta", 300)
}

@app.route("/")
def home():
    return render_template("index.html", foods=foods)

@app.route("/order", methods=["POST"])
def order():
    selected_foods = request.form.getlist("food")
    customer_type = request.form.get("customer")
    if customer_type == "regular":
        customer = RegularCustomer(1, "User")
    elif customer_type == "vip":
        customer = VIPCustomer(2, "User")
    else:
        customer = StudentCustomer(3, "User")
    for food in selected_foods:
        customer.add_to_cart(foods[food])
    total = customer.calculate_bill()
    return render_template("result.html",
                           selected=selected_foods,
                           total=total,
                           type=customer_type)

if __name__ == "__main__":
    app.run(debug=True)