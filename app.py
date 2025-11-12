from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/echo', methods=['GET'])
def echo():
    text = request.args.get('text', '')
    response = f"{text} - Texto devuelto con API Flask"
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)