# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import json
import numpy as np
import re
import spacy
from werkzeug.utils import secure_filename
import os
import PyPDF2

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'txt'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load model and feature names
model = joblib.load('heart_disease_model.pkl')
with open('feature_names.json', 'r') as f:
    feature_names = json.load(f)

with open('feature_stats.json', 'r') as f:
    feature_stats = json.load(f)

# Feature mapping for medical report extraction
FEATURE_MAPPING = {
    'age': ['age', 'years old', 'yrs'],
    'sex': ['sex', 'gender', 'male', 'female'],
    'cp': ['chest pain', 'angina', 'cp type'],
    'trestbps': ['blood pressure', 'bp', 'resting bp', 'trestbps', 'systolic'],
    'chol': ['cholesterol', 'chol', 'serum cholesterol'],
    'fbs': ['fasting blood sugar', 'fbs', 'glucose'],
    'restecg': ['ecg', 'electrocardiogram', 'resting ecg'],
    'thalch': ['max heart rate', 'maximum heart rate', 'thalch', 'heart rate'],
    'exang': ['exercise induced angina', 'exang', 'exercise angina'],
    'oldpeak': ['st depression', 'oldpeak', 'st segment'],
    'slope': ['slope', 'st slope'],
    'ca': ['fluoroscopy', 'major vessels', 'ca'],
    'thal': ['thalassemia', 'thal'],
    'dataset': ['dataset']
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(file_path):
    """Extract text from PDF file"""
    text = ""
    with open(file_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def extract_features_from_text(text):
    """Extract medical features from text using pattern matching"""
    text_lower = text.lower()
    extracted_features = {}
    
    # Pattern matching for different features
    patterns = {
        'age': r'age[:\s]+(\d+)',
        'sex': r'(?:sex|gender)[:\s]+(male|female|m|f)',
        'trestbps': r'(?:blood pressure|bp|resting bp)[:\s]+(\d+)',
        'chol': r'(?:cholesterol|chol)[:\s]+(\d+)',
        'fbs': r'(?:fasting blood sugar|fbs|glucose)[:\s]+(\d+)',
        'thalch': r'(?:max heart rate|maximum heart rate|heart rate)[:\s]+(\d+)',
        'oldpeak': r'(?:st depression|oldpeak)[:\s]+(\d+\.?\d*)',
        'ca': r'(?:major vessels|ca)[:\s]+(\d)',
        'cp': r'(?:chest pain|cp)[:\s]+(\d)',
        'exang': r'(?:exercise angina|exang)[:\s]+(\d)',
        'restecg': r'(?:resting ecg|restecg|ecg)[:\s]+(\d)',
        'slope': r'slope[:\s]+(\d)',
        'thal': r'thal[:\s]+(\d)'
    }
    
    for feature, pattern in patterns.items():
        match = re.search(pattern, text_lower)
        if match:
            value = match.group(1)
            if feature == 'sex':
                extracted_features[feature] = 1 if value in ['male', 'm'] else 0
            else:
                extracted_features[feature] = float(value)
    
    return extracted_features

def normalize_features(features):
    """Normalize extracted features using training statistics"""
    normalized = {}
    for feature in feature_names:
        if feature in features:
            # Simple standardization
            mean = feature_stats['means'].get(feature, 0)
            std = feature_stats['stds'].get(feature, 1)
            normalized[feature] = (features[feature] - mean) / std if std > 0 else 0
        else:
            normalized[feature] = 0  # Default value for missing features
    return normalized

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and prediction"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Extract text
        if filename.endswith('.pdf'):
            text = extract_text_from_pdf(file_path)
        else:
            with open(file_path, 'r') as f:
                text = f.read()
        
        # Extract features
        raw_features = extract_features_from_text(text)
        
        if not raw_features:
            return jsonify({
                'error': 'Could not extract medical features from report',
                'text_preview': text[:500]
            }), 400
        
        # Normalize features
        normalized_features = normalize_features(raw_features)
        
        # Prepare input for model
        feature_array = np.array([[normalized_features[f] for f in feature_names]])
        
        # Make prediction
        prediction = model.predict(feature_array)[0]
        risk_probability = model.predict_proba(feature_array)[0]
        
        # Clean up
        os.remove(file_path)
        
        return jsonify({
            'diagnosis': 'Heart Disease' if prediction == 1 else 'No Heart Disease',
            'prediction': int(prediction),
            'risk_score': float(risk_probability[1]),
            'confidence': float(max(risk_probability)),
            'extracted_features': raw_features,
            'normalized_features': normalized_features,
            'feature_stats': feature_stats,
            'feature_names': feature_names
        })
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/predict', methods=['POST'])
def predict_manual():
    """Manual prediction with provided features"""
    data = request.json
    features = data.get('features', {})
    
    # Normalize features
    normalized_features = normalize_features(features)
    
    # Prepare input
    feature_array = np.array([[normalized_features[f] for f in feature_names]])
    
    # Predict
    prediction = model.predict(feature_array)[0]
    risk_probability = model.predict_proba(feature_array)[0]
    
    return jsonify({
        'diagnosis': 'Heart Disease' if prediction == 1 else 'No Heart Disease',
        'prediction': int(prediction),
        'risk_score': float(risk_probability[1]),
        'confidence': float(max(risk_probability)),
        'normalized_features': normalized_features
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)