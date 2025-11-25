# Implementation of a two way message server in python

# Import socket related methods
from socket import *

# Import argv related methods
from sys import *
import threading

# Server needs the port number
if len(argv) != 2:
    print('usage:', argv[0], '<port>')
    exit()

# Get the port on which server should listen
serverPort = int(argv[1])

# Create the server socket
serverSock = socket(AF_INET, SOCK_STREAM)

# Bind the socket to the given port
serverSock.bind(('', serverPort))

# Set the server for listening
serverSock.listen()

# Wait to receive a connection request
print('Waiting for a client ...')
clientSock, clientAddr = serverSock.accept()
print('Connected to a client at', clientAddr)

# No other clients, close the server socket
serverSock.close()

# Make file streams out of client socket in read and write modes
clientSockFileRead = clientSock.makefile(mode='r')
clientSockFileWrite = clientSock.makefile(mode='w')


# same thing I did in the client code to create a function to receive messages from the client
# just sligtly different to fit the server side implementation but I understood it from the client code and created
# a function to receive messages from the client
# and got a little help from Claude Sonnet 4 to help me with this part in line 58-60
 
# Function to receive messages from client
def receive_from_client():
    try:
        while True:
            # Read a message from the client
            message = clientSockFileRead.readline()
            
            # If no message => client closed the connection
            if not message:
                print('Client closed connection')
                break
            
            # Display with "clientName:"
            print(f'clientName: {message.strip()}')
    except:
        print("Connection lost")

# The same thing I did in the client code to create a thread to handle receiving messages
# line 64-65
receive_thread = threading.Thread(target=receive_from_client, daemon=True)
receive_thread.start()

# Main thread handles sending messages to client
# same thing from the client code kind of just copy and pasting 
# lines 77 and 79-80 were inspired by claude sonnet 4 to help me 
# with sending messages to the client
# in a new line and flushing it to ensure it's sent immediately
try:
    while True:
        message = input()
        if message.lower() == 'quit':
            break
        clientSockFileWrite.write(f"serverName: {message}\n")
        clientSockFileWrite.flush()
except (KeyboardInterrupt, EOFError):
    print("\nExiting...")

# ending the processes
print('Closing connection')
clientSockFileRead.close()
clientSockFileWrite.close()
clientSock.close()



# server code for no threading

# try:
#     while True:
#         print("waiting for client message")
#         message = clientSockFileRead.readline()
#         if not message:
#             print('Client closed connection')
#             break
#         print(f"clientName: {message.strip()}")

#         print("Your message: ", end='', flush=True)
#         message = input()
#         if response.lower() == 'quit':
#             break

#         clientSockFileWrite.write(f"serverName: {message}\n")
#         clientSockFileWrite.flush()
#         print(f"ServerName: {message}")

# except (KeyboardInterrupt, EOFError):
#     print("\nExiting...")

