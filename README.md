# 🛍️ E-Commerce Product Price Prediction System

An intelligent ML-powered system that detects products through your camera and predicts their optimal prices based on various features.

## 📋 Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Training Your Own Model](#training-your-own-model)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- **Real-time Camera Integration**: Use your webcam to detect products
- **ML Price Prediction**: Advanced machine learning models predict optimal prices
- **Multiple Algorithms**: Compares Linear Regression, Random Forest, and Gradient Boosting
- **Feature Importance Analysis**: Understand which factors influence pricing
- **Confidence Intervals**: Get price ranges with statistical confidence
- **Product Database**: Extensible database of products
- **Interactive UI**: Easy-to-use camera interface with overlays

## 🔧 Requirements

- Python 3.8 or higher
- Webcam
- 4GB RAM minimum
- Operating System: Windows, macOS, or Linux

## 📦 Installation

### Step 1: Clone or Download the Project

```bash
# Create project directory
mkdir product-price-predictor
cd product-price-predictor
```

### Step 2: Set Up Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
python -c "import cv2, sklearn, pandas; print('Installation successful!')"
```

## 📁 Project Structure

```
product-price-predictor/
│
├── data/                          # Data directory
│   ├── raw/                       # Raw data files
│   │   └── products.csv          # Product dataset
│   └── processed/                 # Processed data
│
├── models/                        # Model directory
│   ├── saved_models/             # Trained models
│   │   ├── price_model.pkl       # Main prediction model
│   │   ├── scaler.pkl            # Feature scaler
│   │   └── label_encoders.pkl    # Category encoders
│   └── product_images/           # Product reference images
│
├── src/                          # Source code
│   ├── __init__.py               # Package initialization
│   ├── data_preprocessing.py     # Data preprocessing
│   ├── model_training.py         # Model training
│   ├── product_detector.py       # Product detection
│   └── price_predictor.py        # Price prediction
│
├── app.py                        # Main application
├── config.py                     # Configuration
├── requirements.txt              # Dependencies
└── README.md                     # Documentation
```

## 🚀 Usage

### Quick Start (3 Steps)

#### 1️⃣ Train the Model

First, train the price prediction model:

```bash
python src/model_training.py
```

This will:
- Generate sample product data
- Train multiple ML models
- Select the best performing model
- Save the trained model and preprocessors
- Generate performance visualizations

**Expected Output:**
```
Starting preprocessing...
Creating sample dataset...
Cleaning data...
Training linear...
Training random_forest...
Training gradient_boosting...

==================================================
Best Model: random_forest
R² Score: 0.9234
==================================================
```

#### 2️⃣ Run the Application

Start the camera application:

```bash
python app.py
```

#### 3️⃣ Use the Application

**Camera Interface Controls:**
- **Q** - Quit application
- **C** - Capture and predict price
- **L** - List all available products
- **R** - Reset current detection

**How to Predict Price:**
1. Press `C` to capture
2. Enter product name or number from the list
3. System will display the predicted price on screen

## 🧠 How It Works

### 1. Data Collection & Preprocessing

The system uses multiple features to predict prices:
- **Brand**: Product manufacturer (encoded)
- **Category**: Product type (encoded)
- **Weight**: Physical weight in kg
- **Quantity**: Number of items
- **Rating**: Customer rating (1-5)
- **Reviews**: Number of customer reviews

### 2. Feature Engineering

- Categorical variables (brand, category) are encoded using Label Encoding
- Numerical features are scaled using Standard Scaler
- Features are normalized to improve model performance

### 3. Model Training

Three algorithms are trained and compared:
- **Linear Regression**: Baseline model
- **Random Forest**: Ensemble tree-based model
- **Gradient Boosting**: Advanced boosting algorithm

The best model is automatically selected based on R² score.

### 4. Price Prediction

When you show a product:
1. System detects the product (or you select manually)
2. Product features are extracted
3. Features are encoded and scaled
4. Model predicts the optimal price
5. Confidence intervals are calculated

## 🎓 Training Your Own Model

### Using Your Own Data

Create a CSV file with the following columns:

```csv
product_name,brand,category,weight,quantity,rating,num_reviews,price
Laptop Pro,Dell,Electronics,2.5,1,4.5,1250,899.99
Running Shoes,Nike,Sports,0.8,1,4.3,3400,129.99
```

Update the file path in `src/data_preprocessing.py`:

```python
preprocessor = DataPreprocessor()
X_train, X_test, y_train, y_test, df = preprocessor.preprocess_pipeline(
    filepath='path/to/your/data.csv'
)
```

### Adding New Products

You can add products to the database in `src/product_detector.py`:

```python
detector.add_product_to_database('new_product', {
    'name': 'New Product Name',
    'brand': 'Brand Name',
    'category': 'Category',
    'weight': 1.0,
    'quantity': 1,
    'rating': 4.5,
    'num_reviews': 100,
    'keywords': ['keyword1', 'keyword2']
})
```

### Improving Model Performance

1. **Collect More Data**: More samples = better predictions
2. **Add Features**: Include more relevant attributes
3. **Feature Engineering**: Create new features from existing ones
4. **Hyperparameter Tuning**: Optimize model parameters
5. **Ensemble Methods**: Combine multiple models

## 🔍 Troubleshooting

### Camera Not Working

```python
# In config.py, try different camera index
CAMERA_CONFIG = {
    'camera_index': 1,  # Try 1, 2, etc.
    ...
}
```

### Model Not Found Error

```bash
# Ensure you've trained the model first
python src/model_training.py
```

### Import Errors

```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Poor Price Predictions

- Train with more data
- Check if product features are realistic
- Verify brand and category are in training data

### OpenCV Window Issues

```python
# Add this at the end of app.py if windows don't close
cv2.destroyAllWindows()
cv2.waitKey(1)
```

## 📊 Understanding the Output

### Model Performance Metrics

- **RMSE** (Root Mean Squared Error): Average prediction error in dollars
- **MAE** (Mean Absolute Error): Average absolute prediction error
- **R²** (R-squared): Percentage of variance explained (0-1, higher is better)

### Visualizations

The training script generates three plots:

1. **predictions.png**: Actual vs Predicted prices
2. **feature_importance.png**: Which features matter most
3. **residuals.png**: Prediction error distribution

## 🎯 Future Enhancements

- [ ] Deep learning for image-based product recognition
- [ ] Real-time object detection using YOLO
- [ ] Web API for price predictions
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Competitive price analysis
- [ ] Market trend analysis
- [ ] Mobile app integration

## 📝 License

This project is created for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and enhance this project!

## 📧 Support

If you encounter issues:
1. Check the Troubleshooting section
2. Review error messages carefully
3. Ensure all dependencies are installed
4. Verify Python version compatibility

## 🎓 Learning Resources

- **Scikit-learn Documentation**: https://scikit-learn.org/
- **OpenCV Python Tutorials**: https://docs.opencv.org/
- **Pandas Documentation**: https://pandas.pydata.org/
- **Machine Learning Course**: https://www.coursera.org/learn/machine-learning

## 👨‍💻 Author

Created with ❤️ for e-commerce price optimization

---

**Happy Predicting! 🚀**