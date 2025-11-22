from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Leap Year Checker</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f0f0f0;
            padding: 40px;
        }
        .container {
            background: white;
            width: 350px;
            margin: auto;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0px 0px 10px #aaa;
        }
        input[type='number'] {
            width: 100%;
            padding: 10px;
            margin-top: 10px;
        }
        button {
            margin-top: 15px;
            padding: 10px;
            width: 100%;
            background: #4CAF50;
            color: white;
            border: none;
            border-radius: 5px;
        }
        h2 { text-align: center; }
        .result {
            margin-top: 15px;
            padding: 10px;
            background: #e0ffe0;
            border-radius: 6px;
            text-align: center;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Leap Year Checker</h2>
        <form method="POST">
            <label>Enter Year:</label><br>
            <input type="number" name="year" required>
            <button type="submit">Check</button>
        </form>

        {% if result %}
            <div class="result">{{ result }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        try:
            year = int(request.form["year"])
            if is_leap(year):
                result = f"{year} is a Leap Year ✔"
            else:
                result = f"{year} is NOT a Leap Year ✘"
        except:
            result = "Invalid input!"
    return render_template_string(HTML, result=result)

if __name__ == '__main__':
    app.run(debug=True)
