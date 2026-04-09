import socket
import struct

MCAST_GRP = '234.5.6.7'
MCAST_PORT = 8910

# 1. Setup UDP Socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
sock.settimeout(5.0) # Wait 5 seconds for replies

# 2. Set TTL to 1 (Local network only)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 1)

print(f"--- SEEKER ---")
print(f"Sending discovery request to {MCAST_GRP}...")

# 3. Send Request
sock.sendto(b"WHO_IS_ONLINE?", (MCAST_GRP, MCAST_PORT))

# 4. Collect Replies
print("Waiting for responses...")
while True:
    try:
        data, addr = sock.recvfrom(1024)
        print(f"FOUND DEVICE: {addr[0]} | Message: {data.decode()}")
    except socket.timeout:
        print("Discovery finished (Timeout).")
        break

sock.close()