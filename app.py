from flask import Flask, render_template, request

app = Flask(__name__, template_folder=r'D:\bmicalculator\templates')

@app.route("/", methods=["GET", "POST"])
def home():
    bmi = None
    category = None

    if request.method == "POST":
        try:
            height = float(request.form["height"])
            weight = float(request.form["weight"])

            # Convert height from cm to meters
            height_m = height / 100
            bmi = round(weight / (height_m ** 2), 2)

            # Determine category
            if bmi < 18.5:
                category = "Underweight"
            elif 18.5 <= bmi < 24.9:
                category = "Normal"
            elif 25 <= bmi < 29.9:
                category = "Overweight"
            else:
                category = "Obese"

        except ValueError:
            bmi = "Invalid input"
            category = ""

    return render_template("index.html", bmi=bmi, category=category)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
