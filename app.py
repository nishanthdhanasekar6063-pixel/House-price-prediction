from flask import Flask, render_template, request
import pickle

# FIRST create app
app = Flask(__name__)

# THEN load model
model = pickle.load(open("model.pkl", "rb"))

# Home page
@app.route('/')
def home():
    return render_template("index.html")

# Predict function
@app.route('/predict', methods=['POST'])
def predict():

    area = int(request.form['area'])
    bedrooms = int(request.form['bedrooms'])
    bathrooms = int(request.form['bathrooms'])

    result = model.predict([[area, bedrooms, bathrooms]])

    price = round(result[0])

    return render_template("index.html",
                           prediction_text=f"Predicted Price: {price} Lakhs")

# LAST line
app.run(debug=True)