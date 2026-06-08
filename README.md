# End-to-End LoRaWAN Performance & Security Analysis
**Course:** COM0453 Internet of Things  
**Team:** Yusuf Hakan Kılıç, Duygu Demirci, Songül Nur Öztürk, Nisanur Karataş

## Project Overview
This project simulates a Smart Factory environment using **Netualizer** and **Wireshark**. We analyzed a LoRaWAN data pipeline under various network conditions.

## Key Features
- **Architecture:** 3-tier (Sensor -> Gateway -> Server)
- **Data Pipeline:** Netualizer -> Python Collector -> Quickwit Indexing
- **Security:** DoS (Flooding) attack simulation and mitigation analysis.
- **AI Bonus:** Threshold-based anomaly detection for industrial safety.

## How to Run
1. Load the `.prj` file in Netualizer.
2. Enable OS Transport on the Server stack.
3. Run `python3 collector.py` in the terminal.
4. Observe real-time packets in Wireshark with the `mqtt` filter.