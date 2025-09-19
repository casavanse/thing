import socket
import threading
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

with open("private.pem", "r") as file:
     private_key = RSA.import_key(file.read())

cipher_rsa = PKCS1_OAEP.new(private_key)
# decrypted = cipher_rsa_2.decrypt(encrypted)
#
# print(decrypted)

# This function will handle the communication between the clients
def handle_client(client_socket, other_client_socket):
    while True:
        try:
            # Receive the message from the current client
            print("1")
            message = client_socket.recv(1024)
            print(message)
            message_dec = cipher_rsa.decrypt(message)
            print("message")
            print(message_dec)
            message_dec = message_dec.decode("utf-8")

            # If the message is "EXIT", close the connection
            if message == "EXIT":
                other_client_socket.send("EXIT".encode("utf-8"))
                print("DONE")
                client_socket.close()
                other_client_socket.close()
                break

            # Forward the message to the other client
            other_client_socket.send(message_dec.encode("utf-8"))

        except:
            break


# Server function to start the proxy server
def start_proxy_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 9999))  # Server listens on all interfaces at port 9999
    server.listen(2)  # The server will handle up to 2 connections (clients)

    print(f"Waiting for clients to connect... \n type {type(server)}")

    # Accept connections from both clients
    client_a, addr_a = server.accept()
    print(f"Client A connected from {addr_a} \n type {type(client_a)}")

    client_b, addr_b = server.accept()
    print(f"Client B connected from {addr_b}")

    # Create threads to handle client communications
    thread_a_to_b = threading.Thread(target=handle_client, args=(client_a, client_b))
    thread_b_to_a = threading.Thread(target=handle_client, args=(client_b, client_a))

    thread_a_to_b.start()
    thread_b_to_a.start()

    thread_a_to_b.join()
    thread_b_to_a.join()


# Start the proxy server
if __name__ == "__main__":
    start_proxy_server()
