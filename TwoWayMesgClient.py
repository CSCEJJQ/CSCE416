# Implementation of the two way message client in python

# Import socket related methods
from socket import *

# Import argv related methods
from sys import *
import threading

# Client needs server's contact information
if len(argv) != 3:
    print("usage:", argv[0], "<server name> <server port>")
    exit()

# Get server's whereabouts
serverName = argv[1]
serverPort = int(argv[2])

# Create a socket
sock = socket(AF_INET, SOCK_STREAM)

# Connect to the server
sock.connect((serverName, serverPort))
print(f"Connected to server at ('{serverName}', '{serverPort}')")

# Make a file stream for both reading and writing
sockFileRead = sock.makefile(mode='r')
sockFileWrite = sock.makefile(mode='w')


# I asked Claude Sonnet 4 to help me add in specific lines like 
# Function to receive messages from server and print them like
# line 46 - 48 and what improvements could be made from 41 - 43
def receive_messages():
    try:
        while True:
            # Read a message from the server
            message = sockFileRead.readline()
            
            # If there no message then the server closed the connection
            if not message:
                print('Server closed connection')
                break
            
            # Print the received message
            print(message.strip())
    except: 
        print("An error occurred while receiving messages.")

# I asked claude sonnet 4 to give me ideas on how to create a thread to handle receiving messages
# and so it came up with the following code. line 54-55. I had to understand what daemon was in the first place
# a daemon thread is a thread that runs in the background and does not prevent the program from exiting.

receive_thread = threading.Thread(target=receive_messages, daemon=True)
receive_thread.start()

# keep reading lines from stdin and send to server
# lines 66-69 were suggested by Claude Sonnet 4 and it helps with sending the messages
# to the server in a new line and flushing it to ensure it's sent immediately
try:
    for line in stdin:                      # reads each line the user types
        line = line.strip()                 # removes whitespace and newlines
        if line.lower() == 'quit':          # if user types 'quit', exit the loop
            break
        # send the line to server using file stream
        sockFileWrite.write(line + '\n')    # send to server with new line
        sockFileWrite.flush()               # flush to ensure it's sent immediately
except KeyboardInterrupt:
    print("\nExiting")

# done
print("Closing connection")
sockFileRead.close()
sockFileWrite.close()
sock.close()



# Implementation of the two way message server in python without Threading
# try:
#     while True:
#         print("Your message: ", end='', flush=True)
#         message = input()
#         if message.lower() == 'quit':
#             break

#         socketFileWrite.write(message + '\n')
#         socketFileWrite.flush()
#         print(f"clientName: {Message}")

#         print("Waiting for server...")
#         response = sockFileRead.readline()
#         if not response:
#             print("Server closed connection")
#             break
#         print(response.strip())
# except (KeyboardInterrupt, EOFError):
#     print("\nExiting...")
# and I think this is quite similar to threading vs no threading in both .py files



