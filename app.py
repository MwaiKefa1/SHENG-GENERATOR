from flask import Flask, render_template
import random

app = Flask(__name__)

sheng = [
    "Hii kiki inakaa fire lakini wallet yangu iko kwa ICU",
    "Wasee wa X wako tu busy kuchorea box hadi server inacrash",
    "Mimi niko tu chill hadi pesa i-decide kunicall",
    "Hustle iko offline leo, nitaskia kesho",
    "Dem amekuwa ghost hadi Gmail inamark kama spam",
    "Si uachie stress iende 4G, wewe chill kwa 2G",
    "Life ni movie lakini mimi niko tu kwa trailer",
    "Pesa ikuje tu haraka kama Wi-Fi ya neighbor",
]

@app.route("/")
def home():
    return render_template("index.html", sentence=random.choice(sheng))

if __name__ == "__main__":
    app.run(debug=True)


