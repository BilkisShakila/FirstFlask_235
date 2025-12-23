from flask import Flask, render_template, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    hasil = None

    if request.method == "POST":
        nama = request.form.get("name")

        if nama:
            hasil = f"Halo, {escape(nama)}!"
        else:
            hasil = "Nama tidak boleh kosong."

    return render_template("index.html", hasil=hasil)

if __name__ == "__main__":
    app.run(debug=True)
