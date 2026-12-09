FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ .
RUN mkdir -p /db
EXPOSE 8000
CMD ["sh", "-c", "flask createdb && flask addrepos && gunicorn -b 0.0.0.0:8000 --workers=3 website:app"]
