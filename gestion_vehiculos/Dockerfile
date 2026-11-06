FROM python:3.11-slim

WORKDIR /app

# Instalamos flet para que la app funcione
RUN pip install flet==1.1.0 flet-web==1.1.0

COPY . .

# Exponemos el puerto que elegimos en main.py
EXPOSE 8088

CMD ["python", "main.py"]