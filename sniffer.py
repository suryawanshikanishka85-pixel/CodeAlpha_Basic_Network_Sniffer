#!/usr/bin/env python3
"""
CodeAlpha Internship - Task 1: Basic Network Sniffer

Captures packet metadata from an interface on a network you own or are
explicitly authorised to monitor. Payload previews are OFF by default.
"""

import argparse
import csv
import sys
from datetime import datetime
from pathlib import Path

from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, Raw, get_if_list


def get_packet_details(packet, show_payload_preview=False):
    """Return a privacy-conscious summary of a packet."""
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")

    if IP in packet:
        source = packet[IP].src
        destination = packet[IP].dst
    elif IPv6 in packet:
        source = packet[IPv6].src
        destination = packet[IPv6].dst
    else:
        source = "N/A"
        destination = "N/A"

    if TCP in packet:
        protocol = "TCP"
        source_port = str(packet[TCP].sport)
        destination_port = str(packet[TCP].dport)
    elif UDP in packet:
        protocol = "UDP"
        source_port = str(packet[UDP].sport)
        destination_port = str(packet[UDP].dport)
    elif ICMP in packet:
        protocol = "ICMP"
        source_port = "-"
        destination_port = "-"
    else:
        protocol = packet.lastlayer().name if packet.lastlayer() else "Other"
        source_port = "-"
        destination_port = "-"

    payload_bytes = len(bytes(packet[Raw].load)) if Raw in packet else 0
    preview = ""
    if show_payload_preview and Raw in packet:
        # Short hexadecimal preview for controlled lab traffic only.
        # It is never written to the CSV file.
        preview = bytes(packet[Raw].load[:16]).hex(" ")

    return {
        "timestamp": timestamp,
        "source_ip": source,
        "destination_ip": destination,
        "protocol": protocol,
        "source_port": source_port,
        "destination_port": destination_port,
        "packet_length_bytes": len(packet),
        "payload_length_bytes": payload_bytes,
        "payload_preview_hex": preview,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Capture and summarise packets on an authorised interface."
    )
    parser.add_argument(
        "--iface",
        help="Network interface name. If omitted, Scapy's default interface is used."
    )
    parser.add_argument(
        "--count", type=int, default=25,
        help="Number of packets to capture (default: 25). Use 0 to run until Ctrl+C."
    )
    parser.add_argument(
        "--filter", default="ip or ip6",
        help='BPF capture filter (default: "ip or ip6").'
    )
    parser.add_argument(
        "--output", default="captured_packets.csv",
        help="CSV output filename (default: captured_packets.csv)."
    )
    parser.add_argument(
        "--show-payload-preview", action="store_true",
        help="Show up to 16 payload bytes in hex on screen. Use only with lab traffic."
    )
    parser.add_argument(
        "--list-interfaces", action="store_true",
        help="List available interfaces and exit."
    )
    args = parser.parse_args()

    if args.list_interfaces:
        print("Available network interfaces:")
        for name in get_if_list():
            print(f" - {name}")
        return

    if args.count < 0:
        parser.error("--count must be 0 or a positive number.")

    output_path = Path(args.output)
    fieldnames = [
        "timestamp", "source_ip", "destination_ip", "protocol",
        "source_port", "destination_port", "packet_length_bytes",
        "payload_length_bytes"
    ]

    print("\nCodeAlpha - Basic Network Sniffer")
    print("--------------------------------")
    print("Use only on your own device/network or where you have explicit permission.")
    print(f"Capture filter : {args.filter}")
    print(f"Packet limit   : {'Unlimited (Ctrl+C to stop)' if args.count == 0 else args.count}")
    print(f"CSV output     : {output_path.resolve()}")
    if args.show_payload_preview:
        print("Payload preview: ON (first 16 bytes in hex; lab traffic only)")
    else:
        print("Payload preview: OFF (privacy-friendly default)")
    print("\nStarting capture... Press Ctrl+C to stop.\n")

    captured = 0

    try:
        with output_path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()

            def process_packet(packet):
                nonlocal captured
                details = get_packet_details(packet, args.show_payload_preview)
                captured += 1

                print(
                    f"[{captured:03}] {details['protocol']:<5} "
                    f"{details['source_ip']}:{details['source_port']}  ->  "
                    f"{details['destination_ip']}:{details['destination_port']} | "
                    f"packet={details['packet_length_bytes']} B | "
                    f"payload={details['payload_length_bytes']} B"
                )
                if details["payload_preview_hex"]:
                    print(f"      payload preview (hex): {details['payload_preview_hex']}")

                # Do not store payload contents in the CSV.
                writer.writerow({key: details[key] for key in fieldnames})
                csv_file.flush()

            sniff(
                iface=args.iface,
                filter=args.filter,
                prn=process_packet,
                store=False,
                count=args.count
            )

    except KeyboardInterrupt:
        print("\nCapture stopped by user.")
    except PermissionError:
        print("\nPermission denied. On Windows, reopen Command Prompt/PowerShell as Administrator.")
        sys.exit(1)
    except OSError as error:
        print(f"\nCapture error: {error}")
        print("Check that Npcap is installed and the selected interface name is correct.")
        print("Try: python sniffer.py --list-interfaces")
        sys.exit(1)
    except Exception as error:
        print(f"\nCould not start packet capture: {error}")
        print("Check Scapy, Npcap, administrator permissions, and the capture filter.")
        sys.exit(1)

    print(f"\nFinished. Captured {captured} packet(s).")
    print(f"Packet summary saved to: {output_path.resolve()}")


if __name__ == "__main__":
    main()
