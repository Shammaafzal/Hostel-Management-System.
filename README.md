1. Introduction
Distributed Architecture: A multi-tier system that replaces traditional monolithic designs with a Microservices Architecture.

Core Objectives: To demonstrate distributed computing principles such as Concurrency, Heterogeneity, and Fault Tolerance.

Functional Scope: Manages student complaints, room allocation, administrative notices, and decentralized file sharing.

2. Methodology
Service Decoupling: Each module operates as an independent service on a unique port to ensure that a failure in one does not crash the entire system.

Communication Models:

Client-Server: Used for centralized dashboard management and the Socket-based complaint system.

Hybrid Middleware: A Python-to-Java bridge that invokes remote methods via Java RMI.

Stateless REST: An HTTP-based API for broadcasting notices.

True Peer-to-Peer (P2P): A decentralized model where nodes act as both client and server to transfer files directly.

Concurrency Management: Uses multi-threading to handle simultaneous incoming connections in the Socket and P2P modules.

3. Technologies & Versions
Programming Languages:

Python (v3.12.x): Used for Flask, Socket programming, and the P2P logic.

Java (JDK 17/21): Used for the RMI (Remote Method Invocation) backend.

Frameworks: Flask (v3.0.x) for web routing and RESTful services.

Protocols:

TCP/IP Sockets: For low-level, reliable data streaming.

HTTP: For the web interface and API requests.

JRMP (Java Remote Method Protocol): For RMI communication.

Version Control: Git/GitHub for distributed code management and collaboration.

4. Conclusion
Resilience: The system is fault-tolerant; the P2P and Complaint modules remain functional even if the central Dashboard is offline.

Scalability: New modules or nodes can be added to the network by simply assigning new ports without reconfiguring the entire core.

Successful Integration: Proved that heterogeneous environments (Python and Java) can communicate effectively through middleware bridges.

Decentralization: The P2P module successfully eliminated the central server bottleneck for heavy file transfers.
