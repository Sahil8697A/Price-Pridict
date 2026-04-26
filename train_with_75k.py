"""
Train Price Prediction Model with 75,000 Product Dataset
This will take 5-10 minutes depending on your system
"""

import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.data_preprocessing import DataPreprocessor
from src.model_training import PriceModelTrainer
import config

def main():
    start_time = datetime.now()
    
    print("="*80)
    print("  TRAINING WITH 75,000 PRODUCTS DATASET")
    print("="*80)
    
    # Check if dataset exists
    data_path = os.path.join(config.RAW_DATA_DIR, 'products_75k.csv')
    
    if not os.path.exists(data_path):
        print("\n⚠️  75K dataset not found!")
        print("   Generating it now...\n")
        import subprocess
        subprocess.run([sys.executable, "generate_75k_dataset.py"])
    
    # Preprocess data
    print("\n" + "="*80)
    print("  STEP 1: DATA PREPROCESSING (2-3 minutes)")
    print("="*80)
    
    preprocessor = DataPreprocessor()
    print(f"\n📂 Loading data from: {data_path}")
    X_train, X_test, y_train, y_test, df = preprocessor.preprocess_pipeline(
        filepath=data_path
    )
    
    print(f"\n✅ Data preprocessing complete!")
    print(f"   Training samples: {len(X_train):,}")
    print(f"   Testing samples: {len(X_test):,}")
    
    # Train models
    print("\n" + "="*80)
    print("  STEP 2: MODEL TRAINING (3-5 minutes)")
    print("="*80)
    print("\n⏳ Training 3 different models...")
    print("   This may take several minutes with 75K products...\n")
    
    trainer = PriceModelTrainer()
    results, predictions = trainer.train_all_models(
        X_train, X_test, y_train, y_test)
    
    # Create visualizations
    print("\n" + "="*80)
    print("  STEP 3: CREATING VISUALIZATIONS")
    print("="*80)
    
    feature_names = ['Brand', 'Category', 'Weight', 
                    'Quantity', 'Rating', 'Reviews']
    
    print("\n📊 Generating prediction plots...")
    trainer.plot_predictions(
        y_test, 
        {trainer.best_model_name: predictions[trainer.best_model_name]},
        save_path=os.path.join(config.MODEL_DIR, 'predictions_75k.png')
    )
    
    print("📊 Generating feature importance plot...")
    trainer.plot_feature_importance(
        feature_names,
        save_path=os.path.join(config.MODEL_DIR, 'feature_importance_75k.png')
    )
    
    print("📊 Generating residual plots...")
    trainer.plot_residuals(
        y_test,
        predictions[trainer.best_model_name],
        save_path=os.path.join(config.MODEL_DIR, 'residuals_75k.png')
    )
    
    # Save model
    print("\n" + "="*80)
    print("  STEP 4: SAVING MODEL")
    print("="*80)
    
    trainer.save_model()
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    # Final report
    print("\n" + "="*80)
    print("  ✅ TRAINING COMPLETE!")
    print("="*80)
    
    best_metrics = results[trainer.best_model_name]['metrics']
    
    print(f"\n🏆 Best Model: {trainer.best_model_name}")
    print(f"\n📈 Performance Metrics:")
    print(f"   R² Score: {best_metrics['R2']:.4f} ({best_metrics['R2']*100:.2f}% variance explained)")
    print(f"   RMSE: ${best_metrics['RMSE']:.2f}")
    print(f"   MAE: ${best_metrics['MAE']:.2f}")
    print(f"   MSE: ${best_metrics['MSE']:.2f}")
    
    print(f"\n⏱️  Total Training Time: {duration/60:.1f} minutes")
    print(f"\n📁 Model Files Saved:")
    print(f"   • {config.MODEL_CONFIG['price_model_path']}")
    print(f"   • {config.MODEL_CONFIG['scaler_path']}")
    print(f"   • {config.MODEL_CONFIG['label_encoder_path']}")
    
    print(f"\n📊 Visualization Files:")
    print(f"   • models/predictions_75k.png")
    print(f"   • models/feature_importance_75k.png")
    print(f"   • models/residuals_75k.png")
    
    print("\n" + "="*80)
    print("  🚀 READY TO USE!")
    print("="*80)
    print("\nRun the application:")
    print("   python app.py")
    print("\n" + "="*80)


if __name__ == "__main__":
    main()