from scapy.all import *
import sys

if len(sys.argv) != 3:
    print("two args pls")
    sys.exit(1)

target_ip = sys.argv[1]
num_to_send = int(sys.argv[2])
custom_ids = []
i=1
while i <= num_to_send:
    custom_ids.append(i)
    i+=1

print(f"sending {num_to_send} packets to {target_ip}")

packet = IP(dst=target_ip) / ICMP(id=custom_ids, seq=1)

answered, unanswered = sr(packet, timeout=2, verbose=False)

arrived_ids=[]
for sent, received in answered:
    arrived_ids.append([sent[ICMP].id])

missing_ids=[]
for pack in unanswered:
    missing_ids.append([pack[ICMP].id])

num_arrived = 0

for item in arrived_ids:
    num_arrived += 1

print(f"Received {num_arrived} reply packets")
