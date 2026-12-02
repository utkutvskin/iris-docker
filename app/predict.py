import os
import joblib
import numpy as np

# Find the path of model.joblib located in the parent directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "model.joblib")
model = joblib.load(MODEL_PATH)

# Class names corresponding to target labels (0: setosa, 1: versicolor, 2: virginica)
SPECIES_NAMES = ["setosa", "versicolor", "virginica"]

def predict(sepal_length, sepal_width, petal_length, petal_width):
  """Accepts four numeric feature measurements, calls the model, and returns
  the predicted species name.
  """
  # Model expects a 2D array: [[sepal_length, sepal_width, petal_length, petal_width]]
  features = np.array(
      [[sepal_length, sepal_width, petal_length, petal_width]]
  )

  prediction_index = model.predict(features)[0]

  # Map prediction index to species name
  return SPECIES_NAMES[prediction_index]