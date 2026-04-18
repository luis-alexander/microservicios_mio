from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return jsonify({'mensaje':'Hola, bienvenido a la API iventada'})

@app.route('/info', methods=['GET'])
def info():
    return jsonify({
        'Nombre':'Alexxxander',
        'User':'4LEX'
    })

@app.route('/auth', methods=['POST'])
def auth():
    data = request.get_json()
    pin = data.get('pin')
    key = data.get('key')

    if pin is None or key is None:
        return jsonify({'Error':'Los parametros pin y key deben existir'}), 400
    
    if type(pin) != int or type(key) != str:
        return jsonify({'Error':'El parametro pin debe ser un numero, el parametro key debe ser una cadena'}), 400
    
    return jsonify({'resultado':'Autenticacion superada con exito'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)