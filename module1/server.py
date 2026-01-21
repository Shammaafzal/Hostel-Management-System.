import socket

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # ADD THIS LINE: Allows the port to be reused immediately after closing
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind(("127.0.0.1", 9999))
        server.listen(5)
        print("✅ [MODULE 1] Socket Server waiting for data on Port 9999...")

        while True:
            conn, addr = server.accept()
            data = conn.recv(1024).decode()
            if data:
                print(f"📩 Socket Received: {data}")
                # Acknowledge back to trigger the popup in the UI
                conn.send("SUCCESS: Complaint Logged".encode())
            conn.close()
    except Exception as e:
        print(f"❌ Server Error: {e}")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()