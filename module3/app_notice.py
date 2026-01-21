from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Technical Requirement: In-memory list of notices
notices = [
    {"title": "Welcome", "message": "Welcome to the new hostel portal!", "date": "2026-01-15"},
    {"title": "Maintenance", "message": "Electricity will be cut for 1 hour tomorrow.", "date": "2026-01-16"}
]

# REST API: GET all notices (For Students)
@app.route('/api/notices', methods=['GET'])
def get_notices():
    return jsonify(notices)

# REST API: POST a new notice (For Admin)
@app.route('/api/notices', methods=['POST'])
def add_notice():
    data = request.json
    if not data or 'title' not in data or 'message' not in data:
        return jsonify({"error": "Invalid data"}), 400
        
    new_notice = {
        "title": data.get('title'),
        "message": data.get('message'),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    # Add to the beginning of the list so newest shows first
    notices.insert(0, new_notice)
    return jsonify({"status": "Notice Posted Successfully"}), 201

# UI Routes
@app.route('/admin')
def admin_page():
    return render_template('admin_notice.html')

@app.route('/student')
def student_page():
    return render_template('student_notice.html')

if __name__ == '__main__':
    # Running on port 8081 to avoid conflict with Module 1 and 2
    app.run(debug=True, port=8081)