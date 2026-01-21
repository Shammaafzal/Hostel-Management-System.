import os
from flask import Flask, render_template, request, send_from_directory, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

SHARED_DIR = "shared_files"
if not os.path.exists(SHARED_DIR):
    os.makedirs(SHARED_DIR)

# Simulated Network Index (Decentralized Discovery)
network_files = [] 

@app.route('/')
def upload_page():
    # Page 1: For uploading your own files
    return render_template('upload.html')

@app.route('/view')
def view_page():
    # Page 2: For seeing everyone's files
    return render_template('view_files.html')

@app.route('/upload_action', methods=['POST'])
def upload_action():
    file = request.files['file']
    my_ip = request.host 
    if file:
        filename = file.filename
        file.save(os.path.join(SHARED_DIR, filename))
        network_files.append({"filename": filename, "owner_ip": my_ip})
        return jsonify({"message": "Successfully shared to the network!"})

@app.route('/network_list')
def get_network_list():
    return jsonify(network_files)

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(SHARED_DIR, filename)

if __name__ == '__main__':
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5006
    app.run(host='0.0.0.0', port=port)