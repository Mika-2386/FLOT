from flask import Flask, request, jsonify, abort

app = Flask(__name__)

# Хранилища объектов
spaceships = []
missions = []

# Вспомогательные функции
def find_spaceship(spaceship_id):
    return next((s for s in spaceships if s['spaceship_id'] == spaceship_id), None)

def find_mission(mission_id):
    return next((m for m in missions if m['mission_id'] == mission_id), None)

# Эндпоинты для космических кораблей

@app.route('/api/v1/spaceships', methods=['GET'])
def get_spaceships():
    return jsonify(spaceships), 200

@app.route('/api/v1/spaceships', methods=['POST'])
def add_spaceship():
    data = request.get_json()
    required_fields = ['spaceship_id', 'name', 'type_']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Некорректные данные'}), 400
    if find_spaceship(data['spaceship_id']):
        return jsonify({'error': 'Корабль с таким ID уже существует'}), 400
    spaceship = {
        'spaceship_id': data['spaceship_id'],
        'name': data['name'],
        'type_': data['type_'],
        'status': data.get('status', 'доступен')
    }
    spaceships.append(spaceship)
    return jsonify(spaceship), 201

@app.route('/api/v1/spaceships/<int:spaceship_id>', methods=['PUT'])
def update_spaceship_status(spaceship_id):
    spaceship = find_spaceship(spaceship_id)
    if not spaceship:
        return jsonify({'error': 'Корабль не найден'}), 404
    data = request.get_json()
    if 'status' not in data:
        return jsonify({'error': 'Отсутствует статус'}), 400
    spaceship['status'] = data['status']
    return jsonify(spaceship), 200

@app.route('/api/v1/spaceships/<int:spaceship_id>', methods=['DELETE'])
def delete_spaceship(spaceship_id):
    spaceship = find_spaceship(spaceship_id)
    if not spaceship:
        return jsonify({'error': 'Корабль не найден'}), 404
    spaceships.remove(spaceship)
    return jsonify({'message': 'Корабль удален'}), 200

# Шаг 3. Эндпоинты для миссий

@app.route('/api/v1/missions', methods=['GET'])
def get_missions():
    return jsonify(missions), 200

@app.route('/api/v1/missions', methods=['POST'])
def create_mission():
    data = request.get_json()
    required_fields = ['mission_id', 'name', 'goal']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Некорректные данные'}), 400
    if find_mission(data['mission_id']):
        return jsonify({'error': 'Миссия с таким ID уже существует'}), 400
    mission = {
        'mission_id': data['mission_id'],
        'name': data['name'],
        'goal': data['goal'],
        'status': data.get('status', 'запланирована'),
        'spaceships': []
    }
    missions.append(mission)
    return jsonify(mission), 201

@app.route('/api/v1/missions/<int:mission_id>/add_spaceship', methods=['POST'])
def add_spaceship_to_mission(mission_id):
    mission = find_mission(mission_id)
    if not mission:
        return jsonify({'error': 'Миссия не найдена'}), 404
    data = request.get_json()
    if 'spaceship_id' not in data:
        return jsonify({'error': 'Некорректные данные'}), 400
    spaceship = find_spaceship(data['spaceship_id'])
    if not spaceship:
        return jsonify({'error': 'Корабль не найден'}), 404
    # Проверка, чтобы корабль не был уже в миссии
    if spaceship in mission['spaceships']:
        return jsonify({'error': 'Корабль уже в миссии'}), 400
    # Добавляем корабль
    mission['spaceships'].append(spaceship)
    return jsonify({'message': 'Корабль добавлен в миссию'}), 200

# Обработка ошибок по умолчанию
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Объект не найден'}), 404

@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Некорректный запрос'}), 400

if __name__ == '__main__':
    app.run(port=5000)