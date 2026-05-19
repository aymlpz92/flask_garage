from flask import jsonify, request

from database import Database

class CarService():

    def get_car_list():
        connection = Database.get_connection()
        cursor = connection.cursor()

        cursor.execute('SELECT * FROM car ORDER BY car_id')
        cars = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(cars)
    
    
    def get_car_id(id):
        connection = Database.get_connection()
        cursor = connection.cursor()

        cursor.execute('SELECT * FROM car WHERE car_id = %s', (id,))
        car = cursor.fetchone()

        cursor.close()
        connection.close()

        return jsonify(car)
    

    def get_car_brand(brand):
        connection = Database.get_connection()
        cursor = connection.cursor()

        cursor.execute('SELECT * FROM car WHERE brand = %s', (brand,))
        cars = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(cars)
    

    def add_car(id):
        data = request.get_json()

        brand = data['brand']
        model = data['model']

        connection = Database.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            'INSERT INTO car (brand, model) VALUES (%s, %s) RETURNING *',
            (brand, model)
        )

        car = cursor.fetchone()

        connection.commit()

        cursor.close()
        connection.close()

        return jsonify(car), 201
    

    def update_car(id):
        data = request.get_json()

        brand = data['brand']
        model = data['model']

        connection = Database.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            'UPDATE car SET brand = %s, model = %s WHERE car_id = %s RETURNING *',
            (brand, model, id)
        )

        car = cursor.fetchone()

        connection.commit()

        cursor.close()
        connection.close()

        if car:
            return jsonify(car), 200
        
        return 'Voiture non trouvée', 404
    

    def delete_car(id):
        connection = Database.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            'DELETE FROM car WHERE car_id = %s RETURNING *', (id,)
        )

        car = cursor.fetchone()

        connection.commit()

        cursor.close()
        connection.close()

        if car:
            return 'Voiture supprimée', 200
        
        return 'Voiture non trouvée', 404