import subprocess
from flask import Flask, request, jsonify

# ... (other Flask setup)

@app.route('/query', methods=['POST'])
def query_rmi():
    data = request.json
    h_type = data.get('hostel_type')
    r_no = data.get('room_no')

    try:
        # Run the Java client and capture output
        raw_output = subprocess.check_output(['java', 'RMIClient', h_type, str(r_no)], 
                                             stderr=subprocess.STDOUT)
        result = raw_output.decode('utf-8').strip()
        
        # Look for our special marker to ignore system messages
        if "DATA_START|" in result:
            # Get everything after the marker
            clean_data = result.split("DATA_START|")[-1]
            parts = clean_data.split('|')
            return jsonify({
                "room": parts[0], 
                "warden": parts[1]
            })
        
        return jsonify({"error": "No valid data found in Java output"})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500