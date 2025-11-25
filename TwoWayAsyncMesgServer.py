# Implementation of a group chat server in python

# Import socket related methods
from socket import *

# Import argv related methods
from sys import *

# Import select method
from select import *

# Import thread API
import threading
from threading import Thread

# Server needs the port number to listen on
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

print('Group chat server is ready...')

# List to store all client sockets 
# I asked Claude Sonnet 4.5 for some ideas on how I should do this portion of the server and it gave me 
# something like storing clients in a list
clients = []

# in the send_message function the for clients in clients loop is one that claude helped me with
# and it loops through all of the clients and doesn't specify which client it loops through and 
# it sends a message to each user aswell lines 53 - 55

def send_message():
	try:
		while True:
			line = stdin.readline()

			if not line:
				print("Server closing")
				break

			for client in clients:
				try:
					client.send(("Server: " + line).encode())
				except:
					pass
	except:
		print("Server closing")

# starts the thread (Claude also helped me with debugging and I forgot about starting the thread)
Thread(target=send_message).start()


# Accept clients in a loop
while True:
	# Wait to receive a connection request
	clientSock, clientAddr = serverSock.accept()
	print('Connected to a client at', clientAddr)
	
	# Add client to the list
	clients.append(clientSock)
	
	# Make a file stream out of client socket
	clientSockFile = clientSock.makefile()
	
	# lines 94-97 I had claude help me because I didn't know how to send a message to everyone
	# I understand it now that it loops through every client and skips the sender and then sends the message to everyone else

	def receive_message(clientSock, clientSockFile):
		try:
			while True:
				# Read a message from the client
				line = clientSockFile.readline()
				
				# If EOF ==> client closed the connection
				if not line:
					print('Client closed connection')
					clients.remove(clientSock)
					break
				
				print(line,end=' ')

				# Relay message to all other clients
				for client in clients:
					if client != clientSock:
						client.send(line.encode())

		# Close the connection
			clientSockFile.close()
			clientSock.close()

		except:
			print('Client closed connection')
			if clientSock in clients:
				clients.remove(clientSock)
	
	Thread(target=receive_message, args=(clientSock, clientSockFile,)).start()