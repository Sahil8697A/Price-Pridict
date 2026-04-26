"""
Configuration file for Product Price Prediction System
"""
import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data paths
DATA_DIR = os.path.join(BASE_DIR, 'data')
RAW_DATA_DIR = os.path.join(DATA_DIR, 'raw')
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, 'processed')

# Model paths
MODEL_DIR = os.path.join(BASE_DIR, 'models')
SAVED_MODELS_DIR = os.path.join(MODEL_DIR, 'saved_models')
PRODUCT_IMAGES_DIR = os.path.join(MODEL_DIR, 'product_images')

# Create directories if they don't exist
for directory in [DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, 
                  MODEL_DIR, SAVED_MODELS_DIR, PRODUCT_IMAGES_DIR]:
    os.makedirs(directory, exist_ok=True)

# Model configuration
MODEL_CONFIG = {
    'price_model_path': os.path.join(SAVED_MODELS_DIR, 'price_model.pkl'),
    'scaler_path': os.path.join(SAVED_MODELS_DIR, 'scaler.pkl'),
    'label_encoder_path': os.path.join(SAVED_MODELS_DIR, 'label_encoders.pkl'),
    'product_detector_path': os.path.join(SAVED_MODELS_DIR, 'yolov8n.pt'),
}

# Camera configuration
CAMERA_CONFIG = {
    'camera_index': 0,  # Default webcam
    'frame_width': 640,
    'frame_height': 480,
    'fps': 30
}

# Product categories (can be extended)
PRODUCT_CATEGORIES = [
    'Electronics', 'Clothing', 'Books', 'Home & Kitchen',
    'Sports', 'Toys', 'Beauty', 'Automotive', 'Food'
]

# Price prediction features
PRICE_FEATURES = [
    'brand_encoded', 'category_encoded', 'weight', 
    'quantity', 'rating', 'num_reviews'
]

# Logging configuration
LOG_LEVEL = 'INFO'
LOG_FILE = os.path.join(BASE_DIR, 'app.log')