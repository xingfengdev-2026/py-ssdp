import socket
import struct

MCAST_GRP = '234.5.6.7'
MCAST_PORT = 8910

# 1. Setup Multicast Socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', MCAST_PORT))

# 2. Join the group
mreq = struct.pack("4sl", socket.inet_aton(MCAST_GRP), socket.INADDR_ANY)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

print(f"--- RESPONDER ---")
print(f"Standing by on {MCAST_GRP}:{MCAST_PORT}...")

while True:
    try:
        # 3. Wait for request
        data, addr = sock.recvfrom(1024)
        message = data.decode()
        
        if message == "WHO_IS_ONLINE?":
            print(f"Received request from {addr[0]}. Replying...")
            
            # 4. Send back a Unicast response to the Seeker
            # We don't need to 'know' our own IP, the Seeker sees it in the UDP header
            sock.sendto(b"I_AM_ONLINE", addr)
            
    except KeyboardInterrupt:
        break

sock.close()