# Project Report
## Basic Network Sniffer
### CodeAlpha Cyber Security Internship - Task 1

**Student name:** Kanishka sachin suryawanshi  
**College / department:** snd college of engineering and research center yeola (ENC DEPARTMENT)
**Internship domain:** Cyber Security  
**Project language:** Python  
**Library:** Scapy  
**Date:**19/12/2026



## 1. Introduction

A network sniffer is a tool that observes network packets travelling through
a network interface. This project uses Python and the Scapy library to capture
packets on an authorised interface and display useful packet information.

The project is intended for learning the basics of network traffic and common
protocols. It should only be used on a device or network that the user owns or
has permission to monitor.

## 2. Objectives

- Understand how data is transmitted in the form of network packets.
- Capture packets using Python and Scapy.
- Identify source and destination IP addresses.
- Identify common protocols such as TCP, UDP, and ICMP.
- Display port numbers, packet size, and payload size.
- Export packet metadata to a CSV file for later analysis.

## 3. Tools and Technologies

| Tool / technology | Purpose |
|---|---|
| Python | Main programming language |
| Scapy | Packet capture and packet analysis |
| Npcap (Windows) | Packet-capture driver used by Scapy on Windows |
| CSV | Stores packet summaries |
| Command Prompt / PowerShell | Runs the program |

## 4. Working Principle

1. The user starts the program and selects a network interface if required.
2. Scapy listens for packets on that interface.
3. The program checks each packet for IPv4 or IPv6 information.
4. It identifies TCP, UDP, ICMP, or another protocol.
5. It extracts source/destination addresses, ports, packet length, and payload
   length.
6. The packet summary is displayed in the terminal and saved to a CSV file.

**Basic flow:**

Start  
↓  
Select network interface  
↓  
Capture packet  
↓  
Read IP addresses and protocol  
↓  
Read ports and packet/payload length  
↓  
Display packet summary  
↓  
Save metadata to CSV  
↓  
Stop capture

## 5. Implementation

The program is written in `sniffer.py`. Scapy's `sniff()` function captures
packets. The program uses packet-layer checks to identify IP, IPv6, TCP, UDP,
and ICMP information. Python's `csv` module writes the packet summaries to a
CSV file.

Payload contents are not saved. A short hexadecimal preview can optionally
be displayed for controlled lab traffic, but it is disabled by default to
protect privacy.

## 6. How to Execute

1. Install Python.
2. Install Npcap on Windows.
3. Install the required Python package using `py -m pip install -r
   requirements.txt`.
4. Open the terminal as Administrator on Windows.
5. List available interfaces with `py sniffer.py --list-interfaces`.
6. Run `py sniffer.py --count 25` or specify an interface using `--iface`.
7. Review the terminal output and `captured_packets.csv`.

Refer to `README.md` for full installation and troubleshooting instructions.

## 7. Testing

Complete the following tests on your own device/network and record the actual
results. Do not claim a test passed until you have run it.

| Test | Action | Expected result | Actual result |
|---|---|---|---|
| 1 | List interfaces | Available interface names are displayed | __________ |
| 2 | Capture 25 packets | Packet summaries appear in terminal | __________ |
| 3 | Check protocol field | TCP/UDP/ICMP or another protocol is identified where present | __________ |
| 4 | Check CSV file | A CSV file is created with packet metadata | __________ |
| 5 | Stop unlimited capture using Ctrl+C | Capture stops and a summary is shown | __________ |

## 8. Sample Output Format

The following is an illustrative format only, not a record from a real capture:

```text
[001] TCP   192.0.2.10:51520  ->  198.51.100.20:443 | packet=60 B | payload=0 B
[002] UDP   192.0.2.10:5353   ->  224.0.0.251:5353 | packet=78 B | payload=20 B
```

The addresses above are documentation-only example addresses. Replace this
section with your own screenshot and real output after running the program.

## 9. Result

The project is designed to capture packets on an authorised network interface,
identify basic packet information, display it, and save metadata in CSV format.
The final result should be confirmed by running the program and recording the
actual test results.

## 10. Conclusion

This project provides practical experience with network packet structure,
IP addressing, common network protocols, and basic packet analysis using
Python. It also demonstrates how captured packet metadata can be organised
for further study.

## 11. Ethical and Privacy Considerations

- Capture only traffic on networks where permission has been granted.
- Do not monitor other people's communications.
- Keep payload previews disabled during normal use.
- Do not publish packet captures or CSV files containing private information.
- This tool does not decrypt encrypted traffic.
