from flask import Flask

from car_service import CarService

app = Flask(__name__)


@app.route('/')
def index():
    return 'Bienvenue dans mon API Flask'


@app.route('/cars', methods=['GET'])
def get_car_list():
    return CarService.get_car_list()


@app.route('/cars/<int:id>', methods=['GET'])
def get_car_id(id):
    return CarService.get_car_id(id)


@app.route('/cars/brand/<brand>', methods=['GET'])
def get_car_brand(brand):
    return CarService.get_car_brand(brand)


@app.route('/cars', methods=['POST'])
def add_car():
    return CarService.add_car(id)


@app.route('/cars/<int:id>', methods=['PUT'])
def update_car(id):
    return CarService.update_car(id)


@app.route('/cars/<int:id>', methods=['DELETE'])
def delete_car(id):
    return CarService.delete_car(id)