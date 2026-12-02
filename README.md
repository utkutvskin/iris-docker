# Iris App with Docker and GitHub Actions (Delivery 3-4)

[![Iris CI](https://github.com/utkutvskin/iris-docker/actions/workflows/ci.yml/badge.svg)](https://github.com/utkutvskin/iris-docker/actions/workflows/ci.yml)

A course project that packages the Iris classifier (Delivery 1) and the Streamlit interface (Delivery 2) in a Docker image (Delivery 3), then tests it with GitHub Actions on every push and publishes it to `ghcr.io/utkutvskin/iris-streamlit` (Delivery 4). The assignment descriptions are in `Containerize_the_Iris_App_with_Docker.pdf` and `Automate_Tests_and_Docker_Builds_with_GitHub_Actions.pdf`.

## Running on another device

The only requirement is Docker (Docker Desktop on Mac/Windows). You do not need to install Python.

```
git clone https://github.com/utkutvskin/iris-docker.git
cd iris-docker
docker build -t iris-streamlit .
docker run -p 8501:8501 iris-streamlit
```

Then open http://localhost:8501, enter the four measurements and press **Predict Species**.

## Running the test locally

```
python3.11 -m venv .venv
.venv/bin/pip install -r requirements.txt pytest==9.2.0
.venv/bin/python -m pytest -v
```

## Files

| File | Purpose |
| --- | --- |
| `Dockerfile` | The recipe for the image |
| `requirements.txt` | Pinned package versions (the model was saved with scikit-learn 1.9.1) |
| `.dockerignore` | Files kept out of the build |
| `app/app.py` | Streamlit interface |
| `app/predict.py` | Loads the model from `/app/model.joblib` and makes predictions |
| `model.joblib` | The trained LogisticRegression model |
| `train_model.py` | Delivery 1 training code (not included in the image) |
| `tests/test_app.py`, `pytest.ini` | pytest test for `predict()` |
| `.github/workflows/ci.yml` | Test, build and publish to GHCR on every push |
