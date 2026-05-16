#!/usr/bin/env python3
from flask import Flask, render_template, request, jsonify
import sqlite3
import random

app = Flask(__name__)

# Initialize SQLite database
conn = sqlite3.connect('gifts.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS gifts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        description TEXT,
        category TEXT,
        min_price REAL,
        max_price REAL,
        occasion TEXT
    )
''')

# Insert mock data
cursor.execute('''
    INSERT OR IGNORE INTO gifts 
    (name, description, category, min_price, max_price, occasion)
    VALUES
    ('Personalized Journal', 'A custom journal with the recipient''s name embossed on the cover.', 'Stationery', 15.0, 30.0, 'Birthday'),
    ('Wireless Earbuds', 'High-quality wireless earbuds with noise cancellation.', 'Electronics', 50.0, 100.0, 'Christmas'),
    ('Cooking Class', 'A voucher for a local cooking class.', 'Experience', 40.0, 80.0, 'Anniversary'),
    ('Custom Illustration', 'A digital illustration of the recipient''s pet or family.', 'Art', 20.0, 50.0, 'Birthday'),
    ('Smartwatch', 'A smartwatch with fitness tracking and heart rate monitoring.', 'Electronics', 100.0, 200.0, 'Graduation'),
    ('Book Subscription', 'A 3-month subscription to a book club.', 'Books', 30.0, 60.0, 'Christmas'),
    ('Plant', 'A low-maintenance indoor plant in a decorative pot.', 'Home', 20.0, 40.0, 'Housewarming'),
    ('Board Game', 'A strategy board game for 2-4 players.', 'Games', 25.0, 50.0, 'Birthday')
''')
conn.commit()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/suggest', methods=['GET'])
def suggest():
    category = request.args.get('category', '')
    occasion = request.args.get('occasion', '')
    min_price = request.args.get('min_price', 0, type=float)
    max_price = request.args.get('max_price', 1000, type=float)
    
    query = "SELECT * FROM gifts WHERE 1=1"
    params = []
    
    if category:
        query += " AND category = ?"
        params.append(category)
    if occasion:
        query += " AND occasion = ?"
        params.append(occasion)
    if min_price:
        query += " AND max_price >= ?"
        params.append(min_price)
    if max_price:
        query += " AND min_price <= ?"
        params.append(max_price)
    
    cursor.execute(query, params)
    results = cursor.fetchall()
    
    gifts = []
    for row in results:
        gifts.append({
            'id': row[0],
            'name': row[1],
            'description': row[2],
            'category': row[3],
            'min_price': row[4],
            'max_price': row[5],
            'occasion': row[6]
        })
    
    # Mock AI suggestion: pick a random gift if no results
    if not gifts:
        cursor.execute("SELECT * FROM gifts")
        all_gifts = cursor.fetchall()
        random_gift = random.choice(all_gifts)
        gifts.append({
            'id': random_gift[0],
            'name': random_gift[1],
            'description': f"AI Suggestion: {random_gift[2]}",
            'category': random_gift[3],
            'min_price': random_gift[4],
            'max_price': random_gift[5],
            'occasion': random_gift[6]
        })
    
    return jsonify(gifts)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5016, debug=True)