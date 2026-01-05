
FROM python:3.10-slim

WORKDIR /app


RUN pip install pandas xgboost scikit-learn flask gunicorn


COPY ["predict.py", "credit_risk_model.bin", "./"]

# Expose the port
EXPOSE 9696


ENTRYPOINT ["gunicorn", "--bind=0.0.0.0:9696", "predict:app"]