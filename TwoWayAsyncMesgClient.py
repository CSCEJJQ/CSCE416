# Implementation of the group chat client in python

# Import socket related methods
from socket import *

# Import argv related methods
from sys import *

# Import select method
from select import *

# Import thread API
import threading
from threading import Thread


# lines xxx was added to include the name of the client since we have multiple
# added a third argument for the .py client file to work as you need to add a name so that the 
# server displays a name to the other clients so they can Identify.
# Claude gave the idea of adding these in for line 24 and line 30

# Client needs server's contact information
if len(argv) != 4:
    print("usage:", argv[0], "<server name> <server port> <your name>")
    exit()

# Get server's whereabouts
serverName = argv[1]
serverPort = int(argv[2])
clientName = argv[3]

# Create a socket
sock = socket(AF_INET, SOCK_STREAM)

# Connect to the server
sock.connect((serverName, serverPort))
print(f"Connected to server at ('{serverName}', '{serverPort}')");

sock.send((clientName + "\n").encode())

# Make a file stream out of socket
sockFile = sock.makefile(mode='r')

def send_message(sock, sockFile):
	try:
		while True:
			# Read a line form the keyboard
			line = stdin.readline()
			
			# If EOF ==> client wants to close connection
			if not line:
				print('*** Client closing connection')
				break
			
			# Send the line to server
			sock.send((clientName + ": " + line).encode())
		
		# Close the connection
		sockFile.close()
		sock.close()

	except:
		print('*** Client closing connection')

def receive_message(sock, sockFile):
	try:
		while True:
			# Read a message from the server
			line = sockFile.readline()
			
			# If EOF ==> server closed the connection
			if not line:
				print('*** Server closed connection')
				break
			    
			# Display the line
			print(line, end='')
		
		# Close the connection
		sockFile.close()
		sock.close()

	except:
		print('*** Server closed connection')

Thread(target=send_message, args=(sock, sockFile, )).start()  
Thread(target=receive_message, args=(sock, sockFile,)).start()