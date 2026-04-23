from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
openai.api_key = 'your_openai_api_key'

@app.route('/')
def home():
	return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
	user_message = request.json.get('message')
	response = openai.Completion.create(
		engine="text-davinci-003",
		prompt=user_message,
		max_tokens=150
	)
	return jsonify({'response': response.choices[0].text.strip()})

if 	__name__ == '__main__':
	app.run(debug=True)