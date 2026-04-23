from flask import Blueprint, request, jsonify
from services.openai_service import generate_response

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message')

        if not user_message:
            return jsonify({"error": "Message is required"}), 400

        response = generate_response(user_message)

        return jsonify({"response": response})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

