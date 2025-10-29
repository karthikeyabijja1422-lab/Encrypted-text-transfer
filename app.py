from flask import Flask, render_template, request, jsonify
from Crypto.Cipher import Blowfish
from base64 import b64encode, b64decode
from hashlib import sha256
from pyngrok import ngrok, conf

# Configure ngrok
conf.get_default().auth_token = "PIWX7SGMPHVBUKYP4NLSV6FP55SZVOPD"

app = Flask(__name__)

SECRET_KEY = b"MySecretKey1234"  # can change but must be 16 bytes

def pad_text(text):
    # Blowfish requires multiples of 8 bytes
    while len(text) % 8 != 0:
        text += " "
    return text

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt_text():
    data = request.get_json()
    message = data.get('message', '')
    try:
        cipher = Blowfish.new(sha256(SECRET_KEY).digest()[:16], Blowfish.MODE_ECB)
        padded = pad_text(message)
        encrypted = cipher.encrypt(padded.encode())
        encoded = b64encode(encrypted).decode()
        return jsonify({'encrypted': encoded})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/decrypt', methods=['POST'])
def decrypt_text():
    data = request.get_json()
    encrypted = data.get('encrypted', '')
    try:
        cipher = Blowfish.new(sha256(SECRET_KEY).digest()[:16], Blowfish.MODE_ECB)
        decoded = b64decode(encrypted)
        decrypted = cipher.decrypt(decoded).decode().rstrip()
        return jsonify({'decrypted': decrypted})
    except Exception as e:
        return jsonify({'error': str(e)})

from pyngrok import ngrok

if __name__ == '__main__':
    # Start ngrok
    public_url = ngrok.connect(5001)
    print("🚀 Starting Flask application...")
    print("Local URL: http://127.0.0.1:5001")
    print(f"Public URL: {public_url}")
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5001)
