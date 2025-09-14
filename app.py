from flask import Flask, render_template, request
app = Flask(__name__)
def Solonnhat(a, b, c):
    if a > b and a > c:
        return a
    elif b > c:
        return b
    else:
        return c
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            a = float(request.form.get("a")) 
            b = float(request.form.get("b"))
            c = float(request.form.get("c"))
            result = Solonnhat(a, b, c)
        except:
            result = "Lỗi nhập dữ liệu!"
    return render_template("index.html", result=result)
if __name__ == "__main__":
    app.run(debug=True)