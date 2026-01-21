from flask import Flask, render_template, request, jsonify
import socket

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('admin.html')

@app.route('/submit_complaint', methods=['POST'])
def handle_submit():
    data = request.json
    try:
        # Flask talks to the Socket Server (server.py)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(5)
            s.connect(("127.0.0.1", 9999)) 
            
            # Send the data string
            msg = f"{data['room']}|{data['hostel']}|{data['category']}|{data['desc']}"
            s.sendall(msg.encode())
            
            # Receive confirmation from server.py
            ack = s.recv(1024).decode()
            return jsonify({"status": "Success", "server_msg": ack})
    except Exception as e:
        return jsonify({"status": "Error", "server_msg": str(e)}), 500

if __name__ == "__main__":
    # RUN FLASK ON PORT 5000 (Browser will go here)
    app.run(port=5000, debug=True)