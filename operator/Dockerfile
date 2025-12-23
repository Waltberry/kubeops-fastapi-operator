FROM python:3.11-slim

WORKDIR /operator
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["kopf", "run", "--standalone", "operator.py"]
