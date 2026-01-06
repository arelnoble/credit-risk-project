# Credit Risk Scoring Service

This project is an end-to-end Machine Learning service that assesses the creditworthiness of a potential borrower. It predicts the probability of a customer defaulting on a loan based on their financial history.

The dataset used for this project was sourced from Kaggle.
* **Source:** [(Kaggle)](https://www.kaggle.com/datasets/laotse/credit-risk-dataset)

##  Tech Stack
* **Model:** Scikit-Learn (XGBoost)
* **Containerization:** Docker
* **Cloud:** AWS Elastic Beanstalk
* **API Framework:** Flask
* **Dependency Management:** Pipenv

##  Project Structure
* `train.py` - Script to train the model
* `predict.py` - The Flask API application
* `Dockerfile` - Instructions for building the container
* `Pipfile` & `Pipfile.lock` - Python dependencies

##  How to Run

### 1. Run with Docker
Build the image:
```bash
docker build -t credit-risk-model .
```

Run the container:
```bash
docker run -it -p 9696:9696 credit-risk-model:latest
```

### 2. Local Setup (without Docker)
Install dependencies:
```bash
pip install pipenv
pipenv install
```

Run the app:
```bash
pipenv run gunicorn --bind 0.0.0.0:9696 predict:app
```

## Deployment
This service is configured for deployment on **AWS Elastic Beanstalk**.

Initialize the application:
```bash
eb init -p docker -r us-east-1 credit-risk-serving
```

Deploy to the cloud:
```bash
eb create credit-risk-serving-env
```

Terminate (Stop) the environment:
```bash
eb terminate credit-risk-serving-env
```