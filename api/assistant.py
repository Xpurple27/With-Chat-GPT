from flask import Flask, request, jsonify
from assistant import AIAssistant

app = Flask(__name__, static_folder='../', static_url_path='')
assistant = AIAssistant()

@app.get('/')
def index():
    return app.send_static_file('index.html')

@app.post('/')
@app.post('/api/assistant')
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get('message', '')
    response = assistant.handle(message)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
