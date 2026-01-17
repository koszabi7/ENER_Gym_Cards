# Használjunk stabil Python alapot
FROM python:3.13-slim

# Környezeti változók: ne írjon .pyc fájlokat, és azonnal küldje a logokat
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Függőségek telepítése
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# A teljes projekt másolása
COPY . .

# Futtatási jog a migrate scriptre
RUN chmod +x migrate.py

# A port, amin a Django fut
EXPOSE 8000

# Indításkor migráció, majd szerver indítás
CMD ["sh", "-c", "python migrate.py && python manage.py runserver 0.0.0.0:8000"]