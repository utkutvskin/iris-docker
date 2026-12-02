# Iris App with Docker (Delivery 3)

Iris sınıflandırıcısını (Delivery 1) ve Streamlit arayüzünü (Delivery 2) bir Docker image'ında paketleyen ödev projesi. Ödev açıklaması: `Containerize_the_Iris_App_with_Docker.pdf`.

## Başka bir cihazda çalıştırma

Gereken tek şey Docker (Mac/Windows'ta Docker Desktop). Python kurmaya gerek yok.

```
git clone https://github.com/utkutvskin/iris-docker.git
cd iris-docker
docker build -t iris-streamlit .
docker run -p 8501:8501 iris-streamlit
```

Sonra http://localhost:8501 adresini aç, dört ölçümü gir ve **Predict Species**'e bas.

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
