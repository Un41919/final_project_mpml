import pandas as pd

# Hardcode kolom fitur sesuai training data
FEATURE_COLUMNS = [
    'Age', 'Family_size', 'latitude', 'longitude', 'Pin_code',
    'Gender_Female', 'Gender_Male',
    'Marital_Status_Married', 'Marital_Status_Prefer_not_to_say', 'Marital_Status_Single',
    'Occupation_Employee', 'Occupation_House_wife', 'Occupation_Self_Employeed', 'Occupation_Student',
    'Monthly_Income_Below_Rs.10000', 'Monthly_Income_10001_to_25000', 'Monthly_Income_25001_to_50000', 'Monthly_Income_More_than_50000', 'Monthly_Income_No_Income',
    'Educational_Qualifications_Graduate', 'Educational_Qualifications_Post_Graduate', 'Educational_Qualifications_Ph.D', 'Educational_Qualifications_School', 'Educational_Qualifications_Uneducated','Feedback_Positive', 'Feedback_Negative'
]

def safe_set(input_dict, key):
    if key in input_dict:
        input_dict[key] = 1

def prepare_input(form):
    input_dict = {col: 0 for col in FEATURE_COLUMNS}
    input_dict['Age'] = int(form['Age'])
    input_dict['Family_size'] = int(form['Family_size'])
    input_dict['latitude'] = float(form['latitude'])
    input_dict['longitude'] = float(form['longitude'])
    input_dict['Pin_code'] = int(form['Pin_code'])

    safe_set(input_dict, f'Gender_{form["Gender"]}')
    safe_set(input_dict, f'Marital_Status_{form["Marital_Status"]}')
    safe_set(input_dict, f'Occupation_{form["Occupation"]}')
    safe_set(input_dict, f'Monthly_Income_{form["Monthly_Income"]}')
    safe_set(input_dict, f'Educational_Qualifications_{form["Educational_Qualifications"]}')
    safe_set(input_dict, f'Feedback_{form["Feedback"]}')
    return pd.DataFrame([input_dict])