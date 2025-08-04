from flask import Flask, request, jsonify
from flask_cors import CORS
import time
import sys

app = Flask(__name__)
CORS(app) # Habilitar todas las rutas
services = {}
TIMEOUT = 15

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    name = data.get('name')
    ip = data.get('ip')

    if not name or not ip:
        return jsonify({'error': 'nombre e ip requeridas'}),400
    services[name] = {'ip':ip, 'last_seen':time.time()}
    return jsonify({'status':'registered','name':name, 'ip':ip})

@app.route('/heartbeat', methods=['POST'])
def heartbeat():
    data = request.json
    name = data.get('name')

    if name in services:
        services[name]['last_seen'] = time.time()
        return jsonify({'status':'heartbeat recibido'})
    else:
        return jsonify({'error':'service no encontrado'}),404

@app.route('/services', methods=['GET'])
def all_services():
    now = time.time()
    active = {}

    for name, info in services.items():
        delta = now - info['last_seen']
        if delta < TIMEOUT:
            active[name] = {
                'ip': info['ip'],
                'last_seen': round(delta, 2)
            }
    return jsonify(active)

@app.route('/services/<name>',methods=['GET'])
def get_service_by_name(name):
    now = time.time()
    if services and now - services['last_seen'] < TIMEOUT:
            active = {
                'name': name,
                'ip': services['ip'],
                'last_seen': round(now - services['last_seen'], 2) 
            }
            return jsonify(active);    
    return jsonify({'error':'Servicio no disponible'}), 404



if __name__ == '__main__':
    if len(sys.argv) == 2:
        PORT = sys.argv[1]
        app.run(port=PORT)
    else:
        print("Uso: python discovery_server.py [PORT]")
