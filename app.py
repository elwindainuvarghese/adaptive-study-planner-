from flask import Flask, render_template, request, jsonify, session
from agent.manager import ManagerAgent
from agent.memory import MemoryBank
import uuid

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_demo'

# Initialize Singletons
memory = MemoryBank()
manager = ManagerAgent(memory)

@app.route('/')
def home():
    if 'user_id' not in session:
        session['user_id'] = str(uuid.uuid4())
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    user_id = session.get('user_id')
    data = request.json
    message = data.get('message')
    
    if not message:
        return jsonify({"error": "No message provided"}), 400
        
    response = manager.process_request(user_id, message)
    return jsonify(response)

@app.route('/api/history', methods=['GET'])
def history():
    user_id = session.get('user_id')
    if not user_id:
        return jsonify([])
    
    context = memory.get_user_context(user_id)
    return jsonify(context.get("history", []))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
