# CodeAlpha Internship - Task 1: Basic Network Sniffer

A beginner-friendly Python packet sniffer using **Scapy**. It captures packet
metadata and displays source/destination IP addresses, protocol, ports, packet
length, and payload length. It can optionally show a very short hexadecimal
payload preview for controlled lab traffic.

## Important: authorised use only

Run this tool only on your own computer/network or on a network for which you
have explicit permission. Do not use it to monitor other people's traffic.
Payload previews can expose private information, so they are disabled by
default. The CSV file stores packet metadata only and never stores payload
contents.

## Features

- Captures IPv4 and IPv6 packets from a selected network interface.
- Identifies TCP, UDP, and ICMP traffic.
- Displays source and destination IP addresses and port numbers.
- Displays packet size and payload size.
- Saves a packet summary to CSV for analysis.
- Payload preview is optional, limited to 16 bytes, and displayed only in the
  terminal (not saved to CSV).

## Requirements

- Windows 10/11, macOS, or Linux.
- Python 3.9 or later.
- Scapy.
- On Windows, Npcap must be installed. During Npcap setup, enable the option
  to install the Npcap driver. Use the official Npcap website:
  https://npcap.com/
- Packet capture may require Administrator/root privileges.

## Installation (Windows)

1. Install Python from https://www.python.org/downloads/ if it is not already
   installed. On the installer screen, enable **Add Python to PATH**.
2. Install Npcap from https://npcap.com/. Use the default installation options.
3. Open Command Prompt in this project folder.
4. (Recommended) Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

5. Install the Python dependency:

   ```powershell
   py -m pip install -r requirements.txt
   ```

## Run the project

Open Command Prompt or PowerShell **as Administrator**, move to this folder,
and activate the virtual environment if you created one.

List interfaces:

```powershell
py sniffer.py --list-interfaces
```

Start a capture of 25 packets using the default interface:

```powershell
py sniffer.py --count 25
```

Choose an interface (copy its exact name from the interface list):

```powershell
py sniffer.py --iface "Wi-Fi" --count 25
```

Save the output to a different CSV filename:

```powershell
py sniffer.py --count 50 --output my_capture.csv
```

Stop an unlimited capture with **Ctrl+C**:

```powershell
py sniffer.py --count 0
```

Optional payload preview for a controlled test/lab only:

```powershell
py sniffer.py --count 10 --show-payload-preview
```

The preview is only the first 16 bytes in hexadecimal. Avoid enabling it during
ordinary browsing because packet contents may contain private data.

## Output

The program prints one summary line per captured packet. It creates
`captured_packets.csv` with these columns:

- `timestamp`
- `source_ip`
- `destination_ip`
- `protocol`
- `source_port`
- `destination_port`
- `packet_length_bytes`
- `payload_length_bytes`

No raw payload is written to the CSV.

## Troubleshooting

**`py` or `python` is not recognised**
- Install Python and enable **Add Python to PATH**, then reopen the terminal.

**Scapy cannot find Npcap / no packets appear (Windows)**
- Confirm Npcap is installed.
- Reopen the terminal as Administrator.
- List interfaces and select the active Wi-Fi/Ethernet interface.
- Generate ordinary traffic on your own device (for example, open a website).
- Some Wi-Fi adapters or VPNs may expose different interface names.

**`No libpcap provider available` (Linux/macOS)**
- Install the platform's packet-capture library and run with the required
  privileges. The exact package name depends on the operating system.

**No traffic is captured**
- Check the interface name and capture filter.
- The default filter captures IPv4 and IPv6. Try a normal web request on your
  own device while the sniffer is running.

## Project limitations

- This is an educational packet-summary tool, not a full protocol analyser.
- Encrypted application traffic (such as HTTPS) cannot be read as plain text
  by this program.
- The tool does not decrypt traffic, bypass security, or capture passwords.
- Packet visibility depends on the operating system, adapter, permissions,
  and network configuration.

## Suggested GitHub repository name

`CodeAlpha_BasicNetworkSniffer`

Before publishing, remove any capture CSV that may contain your own network
addresses or other private metadata. Do not upload private packet captures.
