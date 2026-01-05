import pickle
import xgboost as xgb
from flask import Flask, request, jsonify

# Load the model and vectorizer
input_file = 'credit_risk_model.bin'

with open(input_file, 'rb') as f_in:
    dv, model = pickle.load(f_in)

app = Flask('credit_risk')

@app.route('/predict', methods=['POST'])
def predict():
    # Get the customer data from the web request
    customer = request.get_json()

 
    X = dv.transform([customer])
    
    
    feature_names = list(dv.get_feature_names_out())
    dtest = xgb.DMatrix(X, feature_names=feature_names)

   
    y_pred = model.predict(dtest)[0]
    
    
    churn = y_pred >= 0.5
    
    result = {
        'probability': float(y_pred),
        'default': bool(churn),
        'decision': 'REJECT' if churn else 'APPROVE'
    }

    return jsonify(result)

if __name__ == "__main__":
    
    app.run(debug=True, host='0.0.0.0', port=9696)