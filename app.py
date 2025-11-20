from flask import Flask, render_template, jsonify, request
from quantum_backend import QuantumProcessor
from llm_backend import LLMInterface
import os

app = Flask(__name__)

quantum_processor = QuantumProcessor()
llm_interface = LLMInterface()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/process', methods=['POST'])
def process():
    data = request.json
    user_input = data.get('input', '')
    
    # 1. Quantum Processing
    quantum_result = quantum_processor.process_thought(user_input)
    
    # 2. LLM Generation based on Quantum State
    llm_response = llm_interface.generate_response(quantum_result['state'])
    
    return jsonify({
        "quantum_state": quantum_result,
        "response": llm_response
    })

if __name__ == '__main__':
    app.run(debug=True)
