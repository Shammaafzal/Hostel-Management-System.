from flask import Flask, render_template

app = Flask(__name__)

# This is the map of all your modules and their respective ports
MODULE_LINKS = [
    # In your main_dashboard.py
{"name": "Module 1: Complaint Chat", "url": "http://127.0.0.1:5000", "port": "5000", "tech": "Sockets / TCP", "desc": "Real-time communication with warden."},
    {"name": "Module 2: Room Management", "port": "8080", "url": "http://127.0.0.1:8080", "tech": "RMI / Java Bridge", "desc": "Query student room allocations via Java RMI."},
    {"name": "Module 3: Notice Board", "port": "8081", "url": "http://127.0.0.1:8081/student", "tech": "REST API", "desc": "Stateless board for student announcements."},
    {"name": "Module 3: Admin Notice", "url": "http://127.0.0.1:8081/admin", "port": "8081", "tech": "REST POST", "desc": "Enter and publish new notices."},
    {"name": "Module 4: P2P Sharing", "port": "5001", "url": "http://127.0.0.1:5001", "tech": "Peer-to-Peer", "desc": "Decentralized academic file sharing system."},
    {"name": "Module 5: Mess Feedback", "port": "5005", "url": "http://127.0.0.1:5005", "tech": "Shared Memory", "desc": "Synchronized feedback counter using Semaphores."}
]

@app.route('/')
def index():
    return render_template('dashboard.html', modules=MODULE_LINKS)

if __name__ == "__main__":
    # Change port=5000 to port=8000
    app.run(port=8000, debug=True)