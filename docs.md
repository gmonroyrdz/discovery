# Arquitectura de servicio de descubrimiento

![arquitectura](images\architecture.png)

Esta es la arquitectura de un servicio básico de descrubrimiento de microservicios para Sistemas Distribuidos.

~~~python
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    name = data.get('name')
    ip = data.get('ip')

    if not name or not ip:
        return jsonify({'error': 'nombre e ip requeridas'}),400
    services[name] = {'ip':ip, 'last_seen':time.time()}
    return jsonify({'status':'registered','name':name, 'ip':ip})
~~~