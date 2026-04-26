"""
Generate 75,000 Realistic Product Dataset
E-commerce Product Price Prediction System
"""

import pandas as pd
import numpy as np
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config

def generate_75k_products():
    """
    Generate 75,000 realistic product entries with proper pricing patterns
    """
    
    print("="*80)
    print("  GENERATING 75,000 PRODUCT DATASET")
    print("="*80)
    
    np.random.seed(42)
    
    # Comprehensive brand definitions with pricing characteristics
    brands_by_category = {
        'Electronics': {
            'Apple': {'base': 900, 'std': 300, 'quality': 0.95},
            'Samsung': {'base': 700, 'std': 250, 'quality': 0.90},
            'Sony': {'base': 650, 'std': 200, 'quality': 0.88},
            'Dell': {'base': 750, 'std': 250, 'quality': 0.85},
            'HP': {'base': 650, 'std': 200, 'quality': 0.82},
            'Lenovo': {'base': 600, 'std': 180, 'quality': 0.80},
            'Asus': {'base': 680, 'std': 220, 'quality': 0.83},
            'LG': {'base': 550, 'std': 180, 'quality': 0.81},
            'Xiaomi': {'base': 400, 'std': 120, 'quality': 0.75},
            'OnePlus': {'base': 500, 'std': 150, 'quality': 0.78},
            'Google': {'base': 700, 'std': 200, 'quality': 0.87},
            'Microsoft': {'base': 800, 'std': 280, 'quality': 0.89},
            'Bose': {'base': 300, 'std': 100, 'quality': 0.90},
            'JBL': {'base': 150, 'std': 50, 'quality': 0.80},
            'Anker': {'base': 80, 'std': 30, 'quality': 0.78},
            'Generic': {'base': 100, 'std': 40, 'quality': 0.60}
        },
        'Clothing': {
            'Nike': {'base': 120, 'std': 50, 'quality': 0.90},
            'Adidas': {'base': 110, 'std': 45, 'quality': 0.88},
            'Puma': {'base': 90, 'std': 35, 'quality': 0.82},
            'Under Armour': {'base': 85, 'std': 30, 'quality': 0.80},
            'Reebok': {'base': 75, 'std': 30, 'quality': 0.78},
            'Levi\'s': {'base': 70, 'std': 25, 'quality': 0.85},
            'H&M': {'base': 40, 'std': 15, 'quality': 0.70},
            'Zara': {'base': 50, 'std': 20, 'quality': 0.75},
            'Uniqlo': {'base': 45, 'std': 18, 'quality': 0.73},
            'Gap': {'base': 55, 'std': 20, 'quality': 0.76},
            'Ralph Lauren': {'base': 150, 'std': 60, 'quality': 0.92},
            'Tommy Hilfiger': {'base': 120, 'std': 50, 'quality': 0.88},
            'Calvin Klein': {'base': 100, 'std': 40, 'quality': 0.86},
            'Generic': {'base': 25, 'std': 10, 'quality': 0.60}
        },
        'Books': {
            'Penguin': {'base': 18, 'std': 8, 'quality': 0.85},
            'HarperCollins': {'base': 20, 'std': 10, 'quality': 0.85},
            'Random House': {'base': 22, 'std': 10, 'quality': 0.87},
            'Simon & Schuster': {'base': 19, 'std': 9, 'quality': 0.84},
            'Scholastic': {'base': 15, 'std': 7, 'quality': 0.80},
            'McGraw Hill': {'base': 50, 'std': 25, 'quality': 0.88},
            'Pearson': {'base': 60, 'std': 30, 'quality': 0.90},
            'Wiley': {'base': 55, 'std': 28, 'quality': 0.89},
            'Oxford': {'base': 45, 'std': 20, 'quality': 0.92},
            'Cambridge': {'base': 48, 'std': 22, 'quality': 0.91},
            'Self-Published': {'base': 10, 'std': 5, 'quality': 0.65},
            'Generic': {'base': 12, 'std': 6, 'quality': 0.70}
        },
        'Home & Kitchen': {
            'KitchenAid': {'base': 200, 'std': 80, 'quality': 0.90},
            'Cuisinart': {'base': 150, 'std': 60, 'quality': 0.85},
            'OXO': {'base': 80, 'std': 30, 'quality': 0.83},
            'Pyrex': {'base': 40, 'std': 15, 'quality': 0.80},
            'Corelle': {'base': 50, 'std': 20, 'quality': 0.82},
            'Tupperware': {'base': 35, 'std': 15, 'quality': 0.78},
            'IKEA': {'base': 60, 'std': 25, 'quality': 0.75},
            'Dyson': {'base': 400, 'std': 150, 'quality': 0.95},
            'Philips': {'base': 120, 'std': 50, 'quality': 0.85},
            'Black+Decker': {'base': 70, 'std': 30, 'quality': 0.75},
            'Oster': {'base': 60, 'std': 25, 'quality': 0.73},
            'Generic': {'base': 30, 'std': 12, 'quality': 0.60}
        },
        'Sports': {
            'Wilson': {'base': 80, 'std': 35, 'quality': 0.88},
            'Spalding': {'base': 70, 'std': 30, 'quality': 0.85},
            'Yonex': {'base': 90, 'std': 40, 'quality': 0.87},
            'Decathlon': {'base': 50, 'std': 20, 'quality': 0.75},
            'Fitbit': {'base': 150, 'std': 60, 'quality': 0.85},
            'Garmin': {'base': 250, 'std': 100, 'quality': 0.90},
            'Bowflex': {'base': 400, 'std': 150, 'quality': 0.88},
            'NordicTrack': {'base': 500, 'std': 200, 'quality': 0.89},
            'Schwinn': {'base': 300, 'std': 120, 'quality': 0.82},
            'Generic': {'base': 40, 'std': 15, 'quality': 0.65}
        },
        'Toys': {
            'Lego': {'base': 80, 'std': 40, 'quality': 0.92},
            'Mattel': {'base': 40, 'std': 20, 'quality': 0.85},
            'Hasbro': {'base': 45, 'std': 22, 'quality': 0.86},
            'Fisher-Price': {'base': 35, 'std': 18, 'quality': 0.83},
            'Hot Wheels': {'base': 15, 'std': 8, 'quality': 0.80},
            'Nerf': {'base': 30, 'std': 15, 'quality': 0.82},
            'Barbie': {'base': 25, 'std': 12, 'quality': 0.84},
            'Playmobil': {'base': 50, 'std': 25, 'quality': 0.85},
            'Melissa & Doug': {'base': 40, 'std': 20, 'quality': 0.87},
            'Generic': {'base': 10, 'std': 5, 'quality': 0.60}
        },
        'Beauty': {
            'L\'Oreal': {'base': 35, 'std': 15, 'quality': 0.85},
            'Maybelline': {'base': 25, 'std': 12, 'quality': 0.80},
            'MAC': {'base': 60, 'std': 25, 'quality': 0.90},
            'Clinique': {'base': 70, 'std': 30, 'quality': 0.88},
            'Neutrogena': {'base': 20, 'std': 10, 'quality': 0.82},
            'Dove': {'base': 15, 'std': 8, 'quality': 0.78},
            'Olay': {'base': 30, 'std': 15, 'quality': 0.83},
            'Cetaphil': {'base': 22, 'std': 10, 'quality': 0.85},
            'The Ordinary': {'base': 18, 'std': 8, 'quality': 0.87},
            'CeraVe': {'base': 20, 'std': 10, 'quality': 0.84},
            'Generic': {'base': 10, 'std': 5, 'quality': 0.65}
        },
        'Automotive': {
            'Bosch': {'base': 150, 'std': 70, 'quality': 0.92},
            '3M': {'base': 80, 'std': 35, 'quality': 0.88},
            'Mobil 1': {'base': 60, 'std': 25, 'quality': 0.90},
            'Castrol': {'base': 55, 'std': 22, 'quality': 0.87},
            'Michelin': {'base': 200, 'std': 80, 'quality': 0.93},
            'Goodyear': {'base': 180, 'std': 75, 'quality': 0.90},
            'Rain-X': {'base': 25, 'std': 10, 'quality': 0.80},
            'Armor All': {'base': 20, 'std': 10, 'quality': 0.78},
            'Meguiar\'s': {'base': 30, 'std': 15, 'quality': 0.85},
            'Generic': {'base': 15, 'std': 8, 'quality': 0.60}
        },
        'Food': {
            'Nestle': {'base': 12, 'std': 6, 'quality': 0.80},
            'Kellogg\'s': {'base': 10, 'std': 5, 'quality': 0.78},
            'Kraft': {'base': 8, 'std': 4, 'quality': 0.77},
            'General Mills': {'base': 9, 'std': 4, 'quality': 0.79},
            'Unilever': {'base': 11, 'std': 5, 'quality': 0.81},
            'PepsiCo': {'base': 7, 'std': 3, 'quality': 0.76},
            'Coca-Cola': {'base': 7, 'std': 3, 'quality': 0.77},
            'Mars': {'base': 6, 'std': 3, 'quality': 0.75},
            'Mondelez': {'base': 8, 'std': 4, 'quality': 0.76},
            'Organic': {'base': 15, 'std': 7, 'quality': 0.85},
            'Generic': {'base': 5, 'std': 2, 'quality': 0.65}
        }
    }
    
    # Product name templates by category
    product_templates = {
        'Electronics': [
            'Laptop', 'Smartphone', 'Tablet', 'Smartwatch', 'Headphones',
            'Wireless Earbuds', 'Speaker', 'Monitor', 'Keyboard', 'Mouse',
            'Webcam', 'Microphone', 'Router', 'Power Bank', 'USB Cable',
            'HDMI Cable', 'Gaming Console', 'Controller', 'VR Headset',
            'Smart TV', 'Soundbar', 'Camera', 'Drone', 'Fitness Tracker',
            'E-Reader', 'Smart Home Device', 'Charger', 'Memory Card',
            'External Hard Drive', 'SSD', 'RAM', 'Graphics Card', 'Motherboard'
        ],
        'Clothing': [
            'T-Shirt', 'Jeans', 'Jacket', 'Hoodie', 'Sweater', 'Dress',
            'Pants', 'Shorts', 'Skirt', 'Shirt', 'Polo', 'Tank Top',
            'Leggings', 'Joggers', 'Blazer', 'Coat', 'Vest', 'Sweatshirt',
            'Tracksuit', 'Swimwear', 'Underwear', 'Socks', 'Shoes',
            'Sneakers', 'Boots', 'Sandals', 'Formal Shoes', 'Cap', 'Hat',
            'Scarf', 'Gloves', 'Belt', 'Watch'
        ],
        'Books': [
            'Fiction Novel', 'Non-Fiction', 'Biography', 'Cookbook',
            'Self-Help', 'Business', 'Technology', 'Science', 'History',
            'Art', 'Travel Guide', 'Poetry', 'Drama', 'Mystery',
            'Thriller', 'Romance', 'Fantasy', 'Sci-Fi', 'Horror',
            'Children\'s Book', 'Young Adult', 'Textbook', 'Reference',
            'Dictionary', 'Encyclopedia', 'Comic Book', 'Graphic Novel',
            'Magazine', 'Journal', 'Workbook'
        ],
        'Home & Kitchen': [
            'Coffee Maker', 'Blender', 'Toaster', 'Microwave', 'Air Fryer',
            'Pressure Cooker', 'Mixer', 'Food Processor', 'Knife Set',
            'Cutting Board', 'Cookware Set', 'Bakeware', 'Utensil Set',
            'Dinner Set', 'Glassware', 'Storage Container', 'Trash Can',
            'Vacuum Cleaner', 'Iron', 'Fan', 'Heater', 'Humidifier',
            'Air Purifier', 'Bedding', 'Pillow', 'Blanket', 'Curtains',
            'Rug', 'Lamp', 'Clock'
        ],
        'Sports': [
            'Basketball', 'Football', 'Soccer Ball', 'Tennis Racket',
            'Badminton Racket', 'Cricket Bat', 'Golf Club', 'Dumbbell',
            'Kettlebell', 'Yoga Mat', 'Resistance Band', 'Jump Rope',
            'Bicycle', 'Skateboard', 'Scooter', 'Running Shoes',
            'Sports Bag', 'Water Bottle', 'Gym Gloves', 'Treadmill',
            'Exercise Bike', 'Elliptical', 'Boxing Gloves', 'Swimming Goggles',
            'Camping Tent', 'Sleeping Bag', 'Hiking Backpack', 'Fishing Rod'
        ],
        'Toys': [
            'Action Figure', 'Doll', 'Board Game', 'Puzzle', 'Building Blocks',
            'Toy Car', 'Remote Control Car', 'Stuffed Animal', 'Play Set',
            'Educational Toy', 'Musical Toy', 'Baby Toy', 'Outdoor Toy',
            'Arts & Crafts Kit', 'Science Kit', 'Model Kit', 'Card Game',
            'Video Game', 'Gaming Accessory', 'Collectible'
        ],
        'Beauty': [
            'Moisturizer', 'Cleanser', 'Serum', 'Sunscreen', 'Face Mask',
            'Lipstick', 'Foundation', 'Mascara', 'Eyeliner', 'Eyeshadow',
            'Blush', 'Concealer', 'Nail Polish', 'Shampoo', 'Conditioner',
            'Hair Oil', 'Face Wash', 'Body Lotion', 'Body Wash', 'Deodorant',
            'Perfume', 'Cologne', 'Hair Dryer', 'Straightener', 'Trimmer',
            'Razor', 'Makeup Brush Set', 'Makeup Remover', 'Toner'
        ],
        'Automotive': [
            'Engine Oil', 'Oil Filter', 'Air Filter', 'Brake Pads',
            'Wiper Blades', 'Car Battery', 'Spark Plugs', 'Coolant',
            'Transmission Fluid', 'Car Wax', 'Car Polish', 'Car Shampoo',
            'Tire Pressure Gauge', 'Jump Starter', 'Car Charger',
            'Phone Mount', 'Dash Cam', 'GPS', 'Floor Mats', 'Seat Covers',
            'Steering Wheel Cover', 'Car Vacuum', 'Tire Inflator', 'Tool Kit'
        ],
        'Food': [
            'Cereal', 'Snack Bar', 'Chips', 'Cookies', 'Crackers',
            'Pasta', 'Rice', 'Canned Food', 'Sauce', 'Spices',
            'Cooking Oil', 'Flour', 'Sugar', 'Salt', 'Coffee',
            'Tea', 'Juice', 'Soft Drink', 'Energy Drink', 'Chocolate',
            'Candy', 'Gum', 'Nuts', 'Dried Fruit', 'Protein Bar',
            'Protein Powder', 'Vitamins', 'Supplements', 'Baby Food', 'Pet Food'
        ]
    }
    
    # Generate products
    products = []
    chunk_size = 5000
    total_chunks = 75000 // chunk_size
    
    for chunk in range(total_chunks):
        print(f"\n📦 Generating chunk {chunk + 1}/{total_chunks} ({chunk * chunk_size} to {(chunk + 1) * chunk_size})...")
        
        chunk_products = []
        
        for i in range(chunk_size):
            # Select category and brand
            category = np.random.choice(list(brands_by_category.keys()))
            brand = np.random.choice(list(brands_by_category[category].keys()))
            
            brand_info = brands_by_category[category][brand]
            
            # Select product type
            product_type = np.random.choice(product_templates[category])
            product_name = f"{brand} {product_type}"
            
            # Generate base features
            weight = np.random.lognormal(0, 1)  # Log-normal for realistic weights
            weight = np.clip(weight, 0.05, 15.0)
            
            quantity = np.random.choice([1]*70 + list(range(2, 21))*2)  # Most single items
            
            # Rating influenced by brand quality
            base_rating = brand_info['quality'] * 5
            rating = np.random.normal(base_rating, 0.3)
            rating = np.clip(rating, 1.0, 5.0)
            
            # Reviews influenced by popularity
            popularity_factor = brand_info['quality']
            num_reviews = int(np.random.exponential(1000 * popularity_factor))
            num_reviews = np.clip(num_reviews, 0, 50000)
            
            # Calculate realistic price
            base_price = brand_info['base']
            price_std = brand_info['std']
            
            # Start with base price with variation
            price = np.random.normal(base_price, price_std)
            
            # Weight influence (heavier products cost more)
            if category in ['Electronics', 'Home & Kitchen', 'Automotive', 'Sports']:
                price += weight * np.random.uniform(10, 30)
            else:
                price += weight * np.random.uniform(2, 8)
            
            # Quantity discount
            if quantity > 1:
                discount = 1 - (0.03 * np.log(quantity))
                price *= discount
            
            # Quality/Rating influence
            rating_multiplier = 0.7 + (rating / 5.0) * 0.6
            price *= rating_multiplier
            
            # Popularity influence
            if num_reviews > 100:
                popularity_mult = 1 + np.log1p(num_reviews / 1000) * 0.1
                price *= popularity_mult
            
            # Random market fluctuation
            price *= np.random.uniform(0.85, 1.20)
            
            # Ensure minimum viable price
            min_price = 5.0 if category in ['Food', 'Beauty'] else 10.0
            price = max(price, min_price)
            
            # Round appropriately
            if price < 20:
                price = round(price, 2)
            elif price < 100:
                price = round(price / 5) * 5 - 0.01  # $X.99 pricing
            else:
                price = round(price / 10) * 10 - 0.01
            
            chunk_products.append({
                'product_id': chunk * chunk_size + i + 1,
                'product_name': product_name,
                'brand': brand,
                'category': category,
                'weight': round(weight, 2),
                'quantity': quantity,
                'rating': round(rating, 1),
                'num_reviews': num_reviews,
                'price': round(price, 2)
            })
        
        products.extend(chunk_products)
        print(f"   ✅ Chunk {chunk + 1} complete ({len(products)} total products)")
    
    df = pd.DataFrame(products)
    
    # Add statistics
    print("\n" + "="*80)
    print("  DATASET STATISTICS")
    print("="*80)
    print(f"\n📊 Total Products: {len(df):,}")
    print(f"\n💰 Price Statistics:")
    print(f"   Min Price: ${df['price'].min():.2f}")
    print(f"   Max Price: ${df['price'].max():.2f}")
    print(f"   Mean Price: ${df['price'].mean():.2f}")
    print(f"   Median Price: ${df['price'].median():.2f}")
    print(f"\n🏷️  Categories: {df['category'].nunique()}")
    for cat in df['category'].unique():
        count = len(df[df['category'] == cat])
        print(f"   {cat}: {count:,} products")
    print(f"\n🏢 Brands: {df['brand'].nunique()}")
    print(f"\n⭐ Rating Range: {df['rating'].min():.1f} - {df['rating'].max():.1f}")
    print(f"   Average Rating: {df['rating'].mean():.2f}")
    print(f"\n💬 Reviews: {df['num_reviews'].min():,} - {df['num_reviews'].max():,}")
    print(f"   Average Reviews: {int(df['num_reviews'].mean()):,}")
    
    return df


def main():
    start_time = datetime.now()
    
    # Generate dataset
    df = generate_75k_products()
    
    # Save to CSV
    output_path = os.path.join(config.RAW_DATA_DIR, 'products_75k.csv')
    print(f"\n💾 Saving dataset...")
    df.to_csv(output_path, index=False)
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print(f"\n✅ Dataset saved to: {output_path}")
    print(f"   File size: {os.path.getsize(output_path) / (1024*1024):.2f} MB")
    print(f"   Generation time: {duration:.1f} seconds")
    
    print("\n" + "="*80)
    print("  NEXT STEPS")
    print("="*80)
    print("\n1️⃣  Train model with this dataset:")
    print("   python train_with_75k.py")
    print("\n2️⃣  Or manually update model_training.py:")
    print("   filepath='data/raw/products_75k.csv'")
    print("\n" + "="*80)


if __name__ == "__main__":
    main()