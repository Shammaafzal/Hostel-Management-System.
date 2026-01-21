from flask import Flask, render_template, request, jsonify
import subprocess

# FIX: Initialize 'app' BEFORE using @app.route
app = Flask(__name__)

@app.route('/')
def index():
    # Ensure 'room_info.html' is inside a folder named 'templates'
    return render_template('room_info.html')

@app.route('/get_room_info', methods=['POST'])
def get_room_info():
    data = request.json
    h_type = data.get('hostel_type')
    r_no = data.get('room_no')

    try:
        # Run the Java RMI Client as a background process
        raw_output = subprocess.check_output(
            ['java', 'RMIClient', h_type, str(r_no)], 
            stderr=subprocess.STDOUT
        )
        result = raw_output.decode('utf-8').strip()
        
        # FIX: Filter out JAVA_TOOL_OPTIONS and other system noise
        if "RESULT_MARKER|" in result:
            # Slices the string to take only what is after the marker
            clean_data = result.split("RESULT_MARKER|")[-1]
            parts = clean_data.split('|')
            return jsonify({
                "room_details": parts[0], 
                "warden_details": parts[1]
            })
        
        return jsonify({"error": "No valid data received from RMI Server"})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Running on port 8080 to avoid conflicts
    app.run(debug=True, port=8080)