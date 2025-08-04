from flask import Flask , render_template , request
import numpy as np
import pickle

app = Flask(__name__)
model = pickle.load(open("xgbModel","rb"))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict")
def home1():
    return render_template("predict.html")

@app.route("/submit")
def home2():
    return render_template("result.html")


@app.route("/predict_data",methods=["POST"])
def predict():
    quarter = request.form['quarter']
    day = request.form['day']
    targeted_productivity = request.form['targeted_productivity']
    over_time = request.form['over_time']
    idle_time = request.form['idle_time']
    no_of_style_change = request.form['no_of_style_change']
    month = request.form['month']
    department = request.form['department']
    team = request.form['team']
    smv = request.form['smv']
    incentive = request.form['incentive']
    idle_men = request.form['idle_men']
    no_of_workers = request.form['no_of_workers']

    total = [[int(quarter),int(department),int(day),int(team),
              float(targeted_productivity),float(smv),int(over_time),int(incentive),float(idle_time),
              int(idle_men), int(no_of_style_change),float(no_of_workers),int(month)]
              ]
    print(total)
    prediction = model.predict(total)
    print(prediction)
    text = ""
    if(prediction <=0.3):
        text = "The Employee is Averagely Productive"
    elif(prediction>0.3 and prediction<=0.8):
        text = "The Employee is Medium Productive"
    else:
        text = "The Employee is Highly Productive"

    return render_template("result.html",text=text)


if __name__ == "__main__":
    app.run(debug=True)