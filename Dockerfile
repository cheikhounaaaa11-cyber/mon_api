# Utilise une image Python légère
FROM python:3.11-slim

# Définir le répertoire de travail
WORKDIR /app

# Copier tout le code dans le conteneur
COPY . .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Render définit la variable d'environnement PORT automatiquement
ENV PORT=5000

# Démarrer l'app avec Gunicorn (serveur de production)
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:5000"] 





# #Image de base Python
# FROM python:3.11-slim

# #Définir le répertoire de travail dans le conteneur
# WORKDIR /app

# #Copier les fichiers nécessaires
# COPY requirements.txt .
# COPY . .

# #Installer les dépendances
# RUN pip install --no-cache-dir -r requirements.txt

# #Définir la variable d'environnement pour Flask
# ENV FLASK_APP=app.py
# ENV FLASK_RUN_HOST=0.0.0.0
# ENV FLASK_RUN_PORT=5000

# #Exposer le port utilisé par Flask
# EXPOSE 5000

# #Lancer l'application Flask
# CMD ["flask", "run"]
