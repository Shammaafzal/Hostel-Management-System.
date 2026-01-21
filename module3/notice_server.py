from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

notices = []

# This matches your dashboard "Admin" link
@app.route('/admin')
def admin_page():
    return render_template('admin_notice.html')

# This matches your dashboard "Student" link
@app.route('/student')
def student_page():
    return render_template('student_notice.html')

# This matches your fetch('/api/notices') in the HTML script
@app.route('/api/notices', methods=['POST'])
def add_notice():
    data = request.json
    new_notice = {
        "title": data.get('title'),
        "message": data.get('message'),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    notices.insert(0, new_notice)
    return jsonify({"status": "Success"}), 201

@app.route('/api/notices', methods=['GET'])
def get_notices():
    return jsonify(notices)

if __name__ == '__main__':
    app.run(debug=True, port=8081)