🏨 Distributed Hostel Management System
A multi-modular distributed system designed to handle hostel operations using various communication protocols including TCP Sockets, Java RMI, REST APIs, and Peer-to-Peer (P2P) networking.

🚀 System Architecture
This project follows a Microservices Architecture. Each module is decoupled and runs on its own independent port, ensuring fault tolerance and scalability.

🛠 Modules & Technologies
1. Main Dashboard (Central Gateway)
Technology: Python / Flask

Port: 8000

Description: The primary user interface that acts as a bridge to all distributed services.

2. Module 1: Complaint System (Client-Server)
Technology: TCP Sockets

Port: 9999

Description: A real-time socket-based system for students to stream complaints directly to the warden's server.

3. Module 2: Room Management (Java RMI Bridge)
Technology: Java RMI + Python Subprocess

Port: 1099 (RMI) & 8080 (Bridge)

Description: Uses Remote Method Invocation to handle sensitive room data logic. A Flask bridge captures Java output using a RESULT_MARKER| system.

4. Module 3: Notice Board (REST API)
Technology: HTTP / REST

Port: 8081

Description: A stateless service allowing wardens to broadcast notices via JSON payloads.

5. Module 4: Decentralized File Sharing (True P2P)
Technology: Multi-threaded TCP Sockets

Ports: 5006, 5007 (Dynamic)

Description: A Peer-to-Peer network where every node acts as both a client and a server. It uses threading to listen for and send files simultaneously without a central authority.

💻 Installation & Setup
Prerequisites
Python 3.12+

Java JDK 17+

pip install flask flask-cors

Running the System
To demonstrate the distributed nature, open separate terminals for each:

Start RMI Server:

Bash

cd module2 && javac *.java && java RMIServer
Start RMI Bridge:

Bash

python rmi_bridge.py
Start P2P Nodes:

Bash

# Terminal 1
python p2p_node.py 5006
# Terminal 2
python p2p_node.py 5007
Start Dashboard:

Bash

python main_dashboard.py
📈 Key Distributed Concepts Demonstrated
Decentralization: Demonstrated in Module 4 (P2P).

Heterogeneity: Integrating Python and Java via RMI.

Concurrency: Using threading to handle multiple socket connections.

Transparency: The RMI client calls methods as if they were local, hiding the network complexity.
