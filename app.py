from flask import Flask, request, jsonify, render_template
import mysql.connector
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r'/*': {'origins': 'http://127.0.0.1:5000'}}) 

# Database connection function
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="fitverse"
    )
    
    
@app.route("/")
def home_page():
    return render_template("main.html")
@app.route("/body-metrics")
def body_metrics():
    return render_template("body.html")

@app.route("/track")
def track_page():
    return render_template("track.html")

@app.route("/exercise")    
def exercise_page():
    return render_template("exercise.html")

@app.route('/exercise/chest')
def chest():
    # Render the chest section
    return render_template('chest.html')

@app.route('/exercise/chest/upper')
def upper_chest():
    # Render the upper chest section
    return render_template('upper_chest.html')

@app.route('/exercise/chest/middle')
def middle_chest():
    # Render the middle chest section
    return render_template('middle_chest.html')

@app.route('/exercise/chest/lower')
def lower_chest():
    # Render the lower chest section
    return render_template('lower_chest.html')

@app.route('/exercise/back')
def back():
    # Render the chest section
    return render_template('back.html')

@app.route('/exercise/back/lats')
def lats():
    # Render the chest section
    return render_template('lats.html')

@app.route('/exercise/back/traps')
def traps():
    # Render the chest section
    return render_template('traps.html')

@app.route('/exercise/back/rhomboids')
def rhomboids():
    # Render the chest section
    return render_template('rhomboids.html')

@app.route('/exercise/back/lowerback')
def lowerback():
    # Render the chest section
    return render_template('Lower_back.html')

@app.route('/exercise/back/tmm')
def tmm():
    # Render the chest section
    return render_template('tm_m.html')

@app.route('/exercise/legs')
def legs():
    # Render the chest section
    return render_template('legs.html')

@app.route('/exercise/legs/quads')
def quads():
    # Render the chest section
    return render_template('quads.html')

@app.route('/exercise/legs/hamstring')
def hamstring():
    # Render the chest section
    return render_template('hamstring.html')

@app.route('/exercise/legs/glutes')
def glutes():
    # Render the chest section
    return render_template('glutes.html')

@app.route('/exercise/legs/calves')
def calves():
    # Render the chest section
    return render_template('calves.html')

@app.route('/exercise/shoulder')
def shoulder():
    # Render the chest section
    return render_template('shoulder.html')

@app.route('/exercise/shoulder/front')
def front():
    # Render the chest section
    return render_template('front.html')

@app.route('/exercise/shoulder/side')
def side():
    # Render the chest section
    return render_template('side.html')

@app.route('/exercise/shoulder/rear')
def rear():
    # Render the chest section
    return render_template('rear.html')

@app.route('/exercise/arms')
def arms():
    # Render the chest section
    return render_template('arms.html')


@app.route('/exercise/arms/biceps')
def biceps():
    # Render the chest section
    return render_template('biceps.html')

@app.route('/exercise/arms/triceps')
def triceps():
    # Render the chest section
    return render_template('triceps.html')

@app.route('/exercise/arms/forearms')
def forearms():
    # Render the chest section
    return render_template('forearms.html')

@app.route('/exercise/HIIT&CARDION')
def hiitcardio():
    # Render the chest section
    return render_template('HIIT&CARDIO.html')

@app.route('/exercise/HIIT&CARDIO/hiit')
def hiit():
    # Render the chest section
    return render_template('HIIT.html')

@app.route('/exercise/HIIT&CARDIO/cardio')
def cardio():
    # Render the chest section
    return render_template('cardio.html')

@app.route('/exercise/HIIT&CARDIO/abs')
def abs():
    # Render the chest section
    return render_template('ABS.html')


@app.route("/api/search-food", methods=["POST", "GET"])
def search_food():
    data = request.json
    print('data: ', data)
    food_name = data.get("food_name", "").strip().lower()
    print('food_name: ', food_name)
    
    if not food_name:
        return jsonify({"error": "Food name required"}), 400
    
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM foods WHERE LOWER(name) = %s", (food_name,))
    food = cursor.fetchone()
    print('food: ', food)
    
    cursor.close()
    conn.close()
    print('sab kuch mil gya')
    if not food:
        return jsonify({"error": "Food not found"}), 404
    
    return jsonify({
        "id": food["id"],
        "name": food["name"],
        "calories": food["calories"],
        "protein": food["protein"],
        "carbs": food["carbs"],
        "fats": food["fats"]
    })


@app.route("/api/add-food", methods=["POST"])
def add_food():
    data = request.json
    print('data: ', data)
    
    food_id = data.get("food_id")
    print('food_id: ', food_id)
    quantity = float(data.get("quantity", 0))
    print('quantity: ', quantity)
    
    if not food_id or quantity <= 0:
        return jsonify({"error": "Invalid food or quantity"}), 400
    
    # Fetch original food values from DB
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM foods WHERE id = %s", (food_id,))
    food = cursor.fetchone()

    print('food: ', food)
    cursor.close()
    conn.close()
    
    if not food:
        return jsonify({"error": "Food not found"}), 404
    
    # Calculate macros based on quantity in grams
    per_gram_cal = food["calories"] / 100
    per_gram_pro = food["protein"] / 100
    per_gram_carb = food["carbs"] / 100
    per_gram_fat = food["fats"] / 100
    
    print('per_gram_cal: ', per_gram_cal)
    print('per_gram_pro: ', per_gram_pro)
    print('per_gram_carb: ', per_gram_carb)
    print('per_gram_fat: ', per_gram_fat)
    
    result = {
        "id": food["id"],
        "name": food["name"],
        "quantity": quantity,
        "unit": "g",
        "calories": per_gram_cal * quantity,
        "protein": per_gram_pro * quantity,
        "carbs": per_gram_carb * quantity,
        "fats": per_gram_fat * quantity
    }
    print('result: ', result)
    
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
