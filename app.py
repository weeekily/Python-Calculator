from flask import Flask, render_template, request

app = Flask(__name__)

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        first = float(request.form["first"])
        operator = request.form["operator"]
        second = float(request.form["second"])

        # LOGIKA OPERACIJA
        if operator == "+":
            result = add(first, second)
        elif operator == "-":
            result = sub(first, second)
        elif operator == "*":
            result = mul(first, second)
        elif operator == "/":
            if second == 0:
                result = "Error: cannot divide by zero"
            else:
                result = div(first, second)

        # Vrati stranu + rezultat
        return render_template("index.html", result=result)

    # Prvi put (GET)
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
