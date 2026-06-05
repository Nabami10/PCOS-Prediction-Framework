# PCOS Prediction App

![Patient Information Input](app_input.jpeg)
![PCOS Risk Level Output](app_output.jpeg)

## Overview

This project implements a PCOS risk prediction application with a Streamlit front end and a CatBoost machine learning model. The system is designed to collect patient clinical and lifestyle information, compute a risk probability for Polycystic Ovary Syndrome (PCOS), and generate a PDF summary report.

The main goals are:

- Provide a simple web app interface for entering patient data.
- Use a trained CatBoost classifier for risk prediction.
- Render a visual risk gauge and risk category.
- Generate a downloadable PDF report with patient details, prediction results, and precautions.

## Project Structure

- `app.py`
  - Entry point for the Streamlit web application.
  - Loads the trained model and feature list from `pcos_catboost_model.pkl`.
  - Collects input data through form fields.
  - Performs prediction and probability scoring.
  - Displays risk visualization with Plotly.
  - Generates a PDF report using FPDF.

- `train_model.py`
  - Data preparation and model training script.
  - Loads `PCOS_data.csv`, processes numeric columns, fills missing values, and selects training features.
  - Trains a `CatBoostClassifier` and saves the trained model and feature list.

- `PCOS_data.csv`
  - Dataset used for model training.
  - Contains clinical attributes and PCOS diagnosis labels.

- `pcos_catboost_model.pkl`
  - Serialized object containing the CatBoost model and the ordered feature list.
  - Required by `app.py` for prediction and input formatting.

- `catboost_info/`
  - CatBoost training logs and TensorBoard event files.
  - Includes training progress, metric history, and model learning information.

- `PCOS_Prediction_Report.pdf`, `PCOS_Professional_Report.pdf`, `PCOS_Report.pdf`
  - Sample generated reports created by the application.

- `prediction_graph.png`
  - Example graph file generated during report creation.

## Application Workflow

1. The app loads the trained CatBoost model and the list of feature names from `pcos_catboost_model.pkl`.
2. The Streamlit UI displays patient input fields and categorical selections.
3. Categorical inputs such as hair growth, skin darkening, weight gain, fast food consumption, and exercise are converted to numeric values (`0` or `1`).
4. A DataFrame is built using the expected feature order.
5. The model predicts the binary PCOS risk label and calculates the probability of high risk.
6. The risk probability is converted to a percentage and mapped to one of three risk categories:
   - Low risk: less than 30%
   - Mid risk: 30% to 69%
   - High risk: 70% and above
7. A Plotly gauge chart is displayed to visualize the predicted risk percentage.
8. The app generates a PDF report containing patient information, prediction results, a bar chart summary, and precaution advice.

## Input Fields and Feature Mapping

The app accepts the following inputs:

- Age (years)
- Weight (kg)
- BMI
- Cycle length (days)
- Hair growth (Yes/No)
- Skin darkening (Yes/No)
- Weight gain (Yes/No)
- Fast food consumption (Yes/No)
- Regular exercise (Yes/No)

The corresponding numeric feature names used by the model are:

- `Age (yrs)`
- `Weight (Kg)`
- `BMI`
- `Cycle length(days)`
- `hair growth(Y/N)`
- `Skin darkening (Y/N)`
- `Weight gain(Y/N)`
- `Fast food (Y/N)`
- `Reg.Exercise(Y/N)`

## Model Training Details

The `train_model.py` script performs the following operations:

- Reads the dataset from `PCOS_data.csv`.
- Converts object columns such as `AMH(ng/mL)` and `II    beta-HCG(mIU/mL)` to numeric values.
- Fills missing numeric values with column means.
- Selects the following features for training:
  - ` Age (yrs)`
  - `Weight (Kg)`
  - `BMI`
  - `Cycle length(days)`
  - `FSH/LH`
  - `AMH(ng/mL)`
  - `Weight gain(Y/N)`
  - `hair growth(Y/N)`
  - `Pimples(Y/N)`
- Splits the data into training and test sets using a 70/30 ratio.
- Trains a `CatBoostClassifier` with 200 iterations, learning rate of 0.05, and depth 5.
- Saves the model and feature list into `pcos_catboost_model.pkl` using `joblib`.

## Dependencies

Install the required Python packages using pip:

```bash
pip install streamlit pandas joblib plotly fpdf matplotlib scikit-learn catboost
```

If the dataset or the model file is missing, the app will not start correctly. Ensure `PCOS_data.csv` and `pcos_catboost_model.pkl` are present in the project root.

## Run the App

Use the following command from the project directory:

```bash
streamlit run app.py
```

Then open the local URL displayed in the terminal to access the app.

## Generate or Retrain the Model

To retrain the CatBoost model from the dataset, run:

```bash
python train_model.py
```

This creates an updated `pcos_catboost_model.pkl` file with the trained model and feature metadata.

## Output and Report Generation

When a prediction is made, the app also creates:

- `PCOS_Professional_Report.pdf` as the PDF output file
- `risk_graph.png` as the risk visualization included in the report

The report includes:

- Patient details
- Risk category and probability
- Risk analysis graph
- Recommended precautions
- Disclaimer note

## Notes

- This application is intended for educational and demonstration purposes only.
- It is not a substitute for clinical diagnosis or professional medical advice.
- Always consult a qualified healthcare provider for any medical concerns.
