from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import socket
import threading


# message = "hello".encode("utf-8")
#
with open("public.pem", "r") as file:
     public_key = RSA.import_key(file.read())
cipher_rsa = PKCS1_OAEP.new(public_key)
# encrypted = cipher_rsa.encrypt(message)
#
# print(encrypted)
#



# This function will handle receiving messages from the server (proxy)
def receive_messages(client_socket):
    while True:
        try:
            # Receive the message from the server (other client's message)
            message = client_socket.recv(1024).decode("utf-8")

            # If the message is "EXIT", break the loop and close the client
            if message == "EXIT":
                print("The other client has exited. Closing connection.")
                break

            # Print the received message from the other client
            print(f"Received message: {message}")

        except:
            print("Error receiving message.")
            break


# This function will handle sending messages to the server (proxy)
def send_messages(client_socket):
    while True:
        # Get input from the user (message to send to the other client)
        message = input("Enter message to send (or 'EXIT' to quit): ")
        message = message.encode("utf-8")
        enc_message = cipher_rsa.encrypt(message)


        # Send the message to the server
        client_socket.send(enc_message)

        # If the user enters 'EXIT', break the loop and close the client
        if message == "EXIT":
            break


# Client function to handle communication with the server
def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", 9999))  # Connect to the proxy server at localhost:9999

    print("Connected to Proxy Server!")

    # Create a thread to continuously receive messages from the server (other client)
    receive_thread = threading.Thread(target=receive_messages, args=(client,))
    receive_thread.start()

    # Create a thread to send messages to the server
    send_thread = threading.Thread(target=send_messages, args=(client,))
    send_thread.start()

    # Wait for both threads to finish
    receive_thread.join()
    send_thread.join()

    # Close the client socket when done
    client.close()


# Start the client
if __name__ == "__main__":
    start_client()
