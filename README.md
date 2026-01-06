# Credit Risk Scoring Service

This project is an end-to-end Machine Learning service that assesses the creditworthiness of a potential borrower. It predicts the probability of a customer defaulting on a loan based on their financial history.

## Tech Stack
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