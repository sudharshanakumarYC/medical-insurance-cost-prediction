from flask import Flask,render_template,request
import pandas as pd
import pickle

app = Flask(__name__)
with open("D:\\insurence project\\venv\\model\\insurences.pkl","rb") as file :
    load_model=pickle.load(file)

@app.route('/')
def home():
    return render_template("home.html")
    
@app.route('/predict',methods=["POST"])
def predict():
    Age=int(request.form["age"])
    Gender = int(request.form["sex"])
    bmi = float(request.form["bmi"])
    children = int(request.form["children"])
    smoker = int(request.form["smoker"])
    region = request.form["region"]

    region_northwest = 1 if region == "northwest" else 0
    region_southeast = 1 if region == "southeast" else 0
    region_southwest = 1 if region == "southwest" else 0

    input_data = pd.DataFrame([{
        "age": Age,
        "sex": Gender,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region_northwest": region_northwest,
        "region_southeast": region_southeast,
        "region_southwest": region_southwest
    }])

    
    prediction = load_model.predict(input_data)[0]
    prediction = round(prediction, 2)

    return render_template("result.html", prediction=prediction)

if __name__=="__main__":
    app.run(debug=True)