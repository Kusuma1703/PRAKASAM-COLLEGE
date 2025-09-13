from flask import Flask, request, jsonify
from utils import concatenate_content, generate_answer

app = Flask(__name__)
chat_histories = {}

@app.route('/query', methods=['POST'])
def query():
    data = request.json
    user_query = data.get('query', '')
    session_id = data.get('session_id', 'default')

    if not user_query:
        return jsonify({'error': 'No query provided'}), 400

    if session_id not in chat_histories:
        chat_histories[session_id] = []

    try:
        content = concatenate_content(user_query)
        answer = generate_answer(content, user_query, chat_histories[session_id])
        
        chat_histories[session_id].append({
            "query": user_query,
            "answer": answer
        })

        if len(chat_histories[session_id]) > 20:
            chat_histories[session_id] = chat_histories[session_id][-20:]

        return jsonify({'answer': answer, 'session_id': session_id}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='localhost', port=5001, debug=True)
