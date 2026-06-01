from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    indicadores = {

        "total": 15420,

        "melhor_maquina": "MQ-03",

        "melhor_turno": "Noite",

        "ranking": {
            "MQ-03": 3200,
            "MQ-01": 2800,
            "MQ-02": 2400,
            "MQ-04": 1800
        }
    }

    return render_template(
        "index.html",
        indicadores=indicadores
    )

if __name__ == "__main__":
    app.run(debug=True)