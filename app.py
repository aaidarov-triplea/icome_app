from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    salary = request.args.get('salary', type=float)
    norm = request.args.get('norm', type=float)
    fact = request.args.get('fact', type=float)

    # Значения по умолчанию
    norm_days = fact_days = fund = tax = avance = result = total = None
    error = None

    if salary is not None and norm is not None and fact is not None:
        if norm == 0:
            error = "Норма не может быть 0"
        else:
            norm_days = salary / norm
            fact_days = norm_days * fact
            fund = fact_days * 0.1
            tax = (fact_days - fund - 650) * 0.1
            avance = salary * 0.4
            result = fact_days - fund - tax - avance
            total = result + avance

    return render_template(
        "index.html",
        salary=salary,
        norm=norm,
        fact=fact,
        norm_days=norm_days,
        fact_days=fact_days,
        fund=fund,
        tax=tax,
        avance=avance,
        result=result,
        total=total,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
