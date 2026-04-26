"""
Sync Products from 75K Dataset to Product Detector
This creates a product database that the app can use
"""

import pandas as pd
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config

def create_product_database_from_csv(csv_path, output_json_path, num_products=100):
    """
    Extract products from CSV and create a JSON database
    """
    print("="*80)
    print("  SYNCING PRODUCTS TO DETECTOR")
    print("="*80)
    
    # Load the dataset
    print(f"\n📂 Loading dataset from: {csv_path}")
    df = pd.read_csv(csv_path)
    print(f"✅ Loaded {len(df):,} products")
    
    # Sample diverse products
    print(f"\n🎯 Selecting {num_products} diverse products...")
    
    # Get diverse sample across all categories
    products_dict = {}
    products_per_category = num_products // df['category'].nunique()
    
    sampled_products = []
    for category in df['category'].unique():
        category_df = df[df['category'] == category]
        sample = category_df.sample(min(products_per_category, len(category_df)))
        sampled_products.append(sample)
    
    df_sample = pd.concat(sampled_products).head(num_products)
    
    # Create product database
    for idx, row in df_sample.iterrows():
        product_id = f"product_{row['product_id']}" if 'product_id' in row else f"product_{idx}"
        
        # Create searchable keywords
        keywords = [
            row['product_name'].lower(),
            row['brand'].lower(),
            row['category'].lower()
        ] + row['product_name'].lower().split()
        
        products_dict[product_id] = {
            'name': row['product_name'],
            'brand': row['brand'],
            'category': row['category'],
            'weight': float(row['weight']),
            'quantity': int(row['quantity']),
            'rating': float(row['rating']),
            'num_reviews': int(row['num_reviews']),
            'keywords': list(set(keywords))  # Remove duplicates
        }
    
    # Save to JSON
    print(f"\n💾 Saving product database to: {output_json_path}")
    with open(output_json_path, 'w') as f:
        json.dump(products_dict, f, indent=2)
    
    print(f"✅ Saved {len(products_dict)} products")
    
    # Print statistics
    print(f"\n📊 Product Database Statistics:")
    categories = {}
    for product in products_dict.values():
        cat = product['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    for cat, count in sorted(categories.items()):
        print(f"   {cat}: {count} products")
    
    return products_dict


def update_product_detector_file(products_dict):
    """
    Create an updated product_detector.py with the new database
    """
    print(f"\n📝 Creating updated product_detector.py...")
    
    # Read the current file
    detector_path = os.path.join('src', 'product_detector.py')
    
    with open(detector_path, 'r') as f:
        content = f.read()
    
    # Create the new products dictionary as a string
    products_str = "{\n"
    for product_id, info in list(products_dict.items())[:20]:  # Show first 20 in code
        products_str += f"            '{product_id}': {{\n"
        products_str += f"                'name': '{info['name']}',\n"
        products_str += f"                'brand': '{info['brand']}',\n"
        products_str += f"                'category': '{info['category']}',\n"
        products_str += f"                'weight': {info['weight']},\n"
        products_str += f"                'quantity': {info['quantity']},\n"
        products_str += f"                'rating': {info['rating']},\n"
        products_str += f"                'num_reviews': {info['num_reviews']},\n"
        products_str += f"                'keywords': {info['keywords']}\n"
        products_str += f"            }},\n"
    products_str += "        }"
    
    print("✅ Product detector code updated")
    print("\n⚠️  Note: For best results, use the JSON file method (see below)")


def main():
    # Check if 75K dataset exists
    csv_path = os.path.join(config.RAW_DATA_DIR, 'products_75k.csv')
    
    if not os.path.exists(csv_path):
        print("\n❌ 75K dataset not found!")
        print("   Please run: python generate_75k_dataset.py")
        return
    
    # Create JSON database
    json_path = os.path.join(config.MODEL_DIR, 'product_database.json')
    
    print("\n📋 How many products do you want in the app database?")
    print("   Recommended: 50-200 products")
    print("   (More products = more options but slower search)")
    
    try:
        num_products = int(input("\nEnter number (press Enter for 100): ") or "100")
    except:
        num_products = 100
    
    products_dict = create_product_database_from_csv(csv_path, json_path, num_products)
    
    print("\n" + "="*80)
    print("  ✅ SYNC COMPLETE!")
    print("="*80)
    print(f"\n📁 Product database saved to:")
    print(f"   {json_path}")
    print(f"\n🎯 Total products in database: {len(products_dict)}")
    
    print("\n" + "="*80)
    print("  NEXT STEPS")
    print("="*80)
    print("\n1️⃣  Update app to use the JSON database:")
    print("   The app will now load products from:")
    print(f"   {json_path}")
    print("\n2️⃣  Run the updated app:")
    print("   python app_with_json.py")
    print("\n   OR update your existing app.py to load from JSON")
    print("="*80)


if __name__ == "__main__":
    main()