import os
from flask import Flask, render_template, request, jsonify, session
from multiprocessing import Array, Semaphore, Manager

app = Flask(__name__)
app.secret_key = "mess_secret_key"

# We define these as None first so they exist globally
shared_counts = None
voted_users = None
mutex = None

@app.route('/')
def index():
    if 'student_id' not in session:
        import uuid
        session['student_id'] = str(uuid.uuid4())[:8]
    return render_template('feedback.html', student_id=session['student_id'])

@app.route('/submit_feedback', methods=['POST'])
def submit():
    # Access the global shared memory objects
    global shared_counts, voted_users, mutex
    
    category = int(request.json.get('category'))
    student_id = session.get('student_id')

    # LOCK: Start of Critical Section
    mutex.acquire()
    try:
        if student_id in voted_users:
            return jsonify({"error": "You already submitted feedback!"}), 403
        
        # Increment the shared memory array
        shared_counts[category] += 1
        # Add student to the shared list of voters
        voted_users.append(student_id)
        
        return jsonify({
            "good": shared_counts[0], 
            "average": shared_counts[1], 
            "poor": shared_counts[2]
        })
    finally:
        # UNLOCK: End of Critical Section
        mutex.release()

@app.route('/get_counts')
def get_counts():
    global shared_counts
    return jsonify({
        "good": shared_counts[0], 
        "average": shared_counts[1], 
        "poor": shared_counts[2]
    })

# --- THIS IS THE PART THAT FIXES YOUR ERROR ---
if __name__ == '__main__':
    # Initialize shared memory ONLY when the script starts directly
    mgr = Manager()
    shared_counts = Array('i', [0, 0, 0]) # Shared array for counts
    voted_users = mgr.list()               # Shared list for voter IDs
    mutex = Semaphore(1)                  # Semaphore for synchronization
    
    print("Module 5: Shared Memory Node is running on port 5005...")
    app.run(host='0.0.0.0', port=5005, debug=False)