from flask import Flask, request, jsonify
import pickle
import numpy as np

# Initialiser l'application Flask
app = Flask(__name__)

# Charger le modèle et le scaler préalablement sauvegardés
with open('models/model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('models/scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

# Mapping entre les noms de colonnes en anglais (de la requête Postman) et en français (attendus par ton modèle)
column_mapping = {
    'price': 'prix',
    'bedrooms': 'chambres',
    'bathrooms': 'salles de bain',
    'living_area': 'surface habitable',
    'lot_area': 'surface du terrain',
    'floors': 'nombre d\'étages',
    'waterfront': 'en bord de mer (0 = non, 1 = oui)',
    'view': 'view',
    'condition': 'condition',
    'construction_quality': 'qualité de la construction',
    'sqft_basement': 'sqft_basement',
    'zipcode': 'code postal',
    'latitude': 'latitude',
    'longitude': 'longitude',
    'sqft_living15': 'sqft_living15',
    'sqft_lot15': 'sqft_lot15',
    'sale_year': 'annee_vente',
    'sale_month': 'mois_vente',
    'house_age': 'age_maison',
    'renovated': 'maison_renovee'
}

# Route pour prédiction
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()  # Récupère les données envoyées en JSON

    # Vérification de la présence de toutes les colonnes attendues (les colonnes en anglais)
    expected_columns = list(column_mapping.keys())
    
    missing_columns = [col for col in expected_columns if col not in data]
    
    if missing_columns:
        return jsonify({'error': f'Missing columns: {", ".join(missing_columns)}'}), 400

    # Mapper les colonnes de la requête JSON (en anglais) vers les noms français du modèle
    input_data = [data[col] for col in expected_columns]
    
    # Appliquer le scaling sur les données en utilisant le scaler chargé
    input_data_scaled = scaler.transform([input_data])  # Appliquer le même scaling que pendant l'entraînement

    # Prédiction
    prediction = model.predict(input_data_scaled)
    return jsonify({'prediction': prediction[0]})


if __name__ == '__main__':
    app.run(debug=True)
