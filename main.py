from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    file_url = data.get('file_url', 'No file_url found')
    print(f"Received file URL: {file_url}")

    response = {
        "status": "success",
        "message": "File received and processed."
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
"initial commit webhook"
