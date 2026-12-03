import os
import sys
import streamlit as st

# Add the app directory to sys.path to allow importing predict.py cleanly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from predict import predict

st.title("🌸 Iris Species Predictor 2")
st.write(
    "Enter the flower measurements in centimeters to predict the Iris species."
)

st.divider()

# Input widgets for the four features (in the exact order used during training)
sepal_length = st.number_input(
    "Sepal Length (cm)", min_value=0.0, max_value=10.0, value=5.1, step=0.1
)
sepal_width = st.number_input(
    "Sepal Width (cm)", min_value=0.0, max_value=10.0, value=3.5, step=0.1
)
petal_length = st.number_input(
    "Petal Length (cm)", min_value=0.0, max_value=10.0, value=1.4, step=0.1
)
petal_width = st.number_input(
    "Petal Width (cm)", min_value=0.0, max_value=10.0, value=0.2, step=0.1
)

st.divider()

if st.button("Predict Species", type="primary"):
  # Call the prediction function from predict.py
  predicted_species = predict(
      sepal_length, sepal_width, petal_length, petal_width
  )

  st.success(f"**Predicted Species:** {predicted_species.capitalize()}")