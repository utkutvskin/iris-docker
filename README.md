# Iris App with Docker and GitHub Actions (Delivery 3-4)

[![Iris CI](https://github.com/utkutvskin/iris-docker/actions/workflows/ci.yml/badge.svg)](https://github.com/utkutvskin/iris-docker/actions/workflows/ci.yml)

Iris sınıflandırıcısını (Delivery 1) ve Streamlit arayüzünü (Delivery 2) bir Docker image'ında paketleyen (Delivery 3) ve her push'ta GitHub Actions ile test edip `ghcr.io/utkutvskin/iris-streamlit` adresine yayınlayan (Delivery 4) ödev projesi. Ödev açıklamaları: `Containerize_the_Iris_App_with_Docker.pdf`, `Automate_Tests_and_Docker_Builds_with_GitHub_Actions.pdf`.

## Başka bir cihazda çalıştırma

Gereken tek şey Docker (Mac/Windows'ta Docker Desktop). Python kurmaya gerek yok.

```
git clone https://github.com/utkutvskin/iris-docker.git
cd iris-docker
docker build -t iris-streamlit .
docker run -p 8501:8501 iris-streamlit
```

Sonra http://localhost:8501 adresini aç, dört ölçümü gir ve **Predict Species**'e bas.

## Testi yerelde çalıştırma

```
python3.11 -m venv .venv
.venv/bin/pip install -r requirements.txt pytest==9.2.0
.venv/bin/python -m pytest -v
```

## Dosyalar

| Dosya | Görevi |
| --- | --- |
| `Dockerfile` | Image'ın tarifi |
| `requirements.txt` | Sabitlenmiş paket sürümleri (model scikit-learn 1.9.1 ile kaydedildi) |
| `.dockerignore` | Build'e girmeyecek dosyalar |
| `app/app.py` | Streamlit arayüzü |
| `app/predict.py` | Modeli `/app/model.joblib`'den yükleyip tahmin yapar |
| `model.joblib` | Eğitilmiş LogisticRegression modeli |
| `train_model.py` | Delivery 1 eğitim kodu (image'a girmez) |
| `tests/test_app.py`, `pytest.ini` | `predict()` için pytest testi |
| `.github/workflows/ci.yml` | Her push'ta test, build ve GHCR'a yayın |
