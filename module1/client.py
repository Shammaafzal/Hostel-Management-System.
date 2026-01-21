import socket

def submit_complaint():
    # Take input from user
    room = input("Enter Room Number: ")
    hostel_name = input("Enter Hostel Name:(Yagnavalkya Bhavanam/Gargi Bhavanam/kaustikha bhavanam ) ")
    category = input("Enter Category (Water/Electricity/Cleanliness/Other): ")
    description = input("Enter Problem Description: ")

    # Format data
    complaint_data = f"{room}|{hostel_name}|{category}|{description}"

    # Create socket
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    HOST = "127.0.0.1"
    PORT = 6000

    try:
        client.connect((HOST, PORT))
        client.send(complaint_data.encode())

        # Receive acknowledgment
        response = client.recv(1024).decode()
        print("\n[SERVER RESPONSE]:", response)

    except Exception as e:
        print("Error:", e)

    finally:
        client.close()

# Run client
submit_complaint()
