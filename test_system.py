"""
System Testing Script
Tests all components of the system
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test if all modules can be imported"""
    print("\n" + "="*60)
    print("Testing Module Imports")
    print("="*60)
    
    modules = [
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('sklearn', 'Scikit-learn'),
        ('cv2', 'OpenCV'),
        ('matplotlib', 'Matplotlib'),
        ('joblib', 'Joblib')
    ]
    
    all_passed = True
    
    for module, name in modules:
        try:
            __import__(module)
            print(f"✅ {name} imported successfully")
        except ImportError as e:
            print(f"❌ {name} import failed: {e}")
            all_passed = False
    
    return all_passed

def test_project_structure():
    """Test if all required directories exist"""
    print("\n" + "="*60)
    print("Testing Project Structure")
    print("="*60)
    
    required_dirs = [
        'data/raw',
        'data/processed',
        'models/saved_models',
        'src'
    ]
    
    all_passed = True
    
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"✅ {directory} exists")
        else:
            print(f"❌ {directory} missing")
            all_passed = False
    
    return all_passed

def test_data_preprocessing():
    """Test data preprocessing module"""
    print("\n" + "="*60)
    print("Testing Data Preprocessing")
    print("="*60)
    
    try:
        from data_preprocessing import DataPreprocessor
        
        preprocessor = DataPreprocessor()
        
        # Create sample data
        df = preprocessor.create_sample_dataset(num_samples=100)
        print(f"✅ Created sample dataset with {len(df)} samples")
        
        # Clean data
        df_clean = preprocessor.clean_data(df)
        print(f"✅ Data cleaning successful")
        
        # Encode features
        df_encoded = preprocessor.encode_features(df_clean)
        print(f"✅ Feature encoding successful")
        
        print("✅ Data preprocessing module working correctly!")
        return True
        
    except Exception as e:
        print(f"❌ Data preprocessing test failed: {e}")
        return False

def test_model_loading():
    """Test if trained model can be loaded"""
    print("\n" + "="*60)
    print("Testing Model Loading")
    print("="*60)
    
    try:
        from price_predictor import PricePredictor
        
        predictor = PricePredictor()
        
        if predictor.load_model():
            print("✅ Model loaded successfully!")
            
            # Test prediction
            test_product = {
                'name': 'Test Product',
                'brand': 'Dell',
                'category': 'Electronics',
                'weight': 2.0,
                'quantity': 1,
                'rating': 4.5,
                'num_reviews': 1000
            }
            
            price = predictor.predict_price(test_product)
            print(f"✅ Test prediction successful: ${price:.2f}")
            
            return True
        else:
            print("⚠️  Model not found. Please train the model first.")
            print("   Run: python src/model_training.py")
            return False
            
    except Exception as e:
        print(f"❌ Model loading test failed: {e}")
        return False

def test_camera():
    """Test camera functionality"""
    print("\n" + "="*60)
    print("Testing Camera")
    print("="*60)
    
    try:
        import cv2
        
        camera = cv2.VideoCapture(0)
        
        if camera.isOpened():
            ret, frame = camera.read()
            
            if ret:
                print(f"✅ Camera working! Frame size: {frame.shape}")
            else:
                print("❌ Could not capture frame")
                return False
            
            camera.release()
            print("✅ Camera test successful!")
            return True
        else:
            print("❌ Could not open camera")
            print("   Make sure your webcam is connected and not in use")
            return False
            
    except Exception as e:
        print(f"❌ Camera test failed: {e}")
        return False

def test_product_detector():
    """Test product detector module"""
    print("\n" + "="*60)
    print("Testing Product Detector")
    print("="*60)
    
    try:
        from product_detector import ProductDetector
        
        detector = ProductDetector()
        print("✅ Product detector initialized")
        
        # List products
        products = detector.list_all_products()
        print(f"✅ Product database loaded with {len(products)} products")
        
        return True
        
    except Exception as e:
        print(f"❌ Product detector test failed: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("PRODUCT PRICE PREDICTOR - SYSTEM TEST")
    print("="*60)
    
    results = {
        'Imports': test_imports(),
        'Project Structure': test_project_structure(),
        'Data Preprocessing': test_data_preprocessing(),
        'Product Detector': test_product_detector(),
        'Model Loading': test_model_loading(),
        'Camera': test_camera()
    }
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    print("-"*60)
    print(f"Results: {passed}/{total} tests passed")
    print("="*60)
    
    if passed == total:
        print("\n🎉 All tests passed! Your system is ready to use.")
        print("Run: python app.py")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        if not results['Model Loading']:
            print("\n💡 Tip: Train the model first with:")
            print("   python src/model_training.py")

if __name__ == "__main__":
    run_all_tests()