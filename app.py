from flask import Flask, render_template, request
import joblib
from lib.helper.input_converter import prepare_input

app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True

# Load model and model feature
model = joblib.load('model/rf_model.pkl')

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/predict',  methods=['GET', 'POST'])
def get_predict():
    if request.method == 'POST':
        form = request.form
        input_df = prepare_input(form)

        # Predict
        prediction = model.predict(input_df)[0]

        print(prediction)
        return render_template('predict.html', prediction_text=f'Customer Decision: {prediction}')
    
    return render_template('predict.html')

if __name__ == "__main__":
    app.run(debug=True)
