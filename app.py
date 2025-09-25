from flask import Flask, request, render_template
from functions import yonkou

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    formulas = []
    numbers = ""
    if request.method == "POST":
        numbers = request.form["numbers"]
        if len(numbers) == 4 and numbers.isdigit():
            a, b, c, d = map(int, list(numbers))
            results = yonkou(a, b, c, d)
            formulas = [expr for val, expr in results if abs(val - 10) < 1e-6]
            if formulas:
                result = "✅ 10を作ることができます！"
            else:
                result = "❌ 10を作ることはできません。"
        else:
            result = "⚠️ 4桁の数字を入力してください。"
    return render_template("index.html", result=result, formulas=formulas, numbers=numbers)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
