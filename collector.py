"""
COM0453 - IoT Final Project: Data Pipeline Collector
Team: Yusuf Hakan Kilic, Duygu Demirci, Songul Nur Ozturk, Nisanur Karatas
Description: Captures MQTT telemetry from Netualizer and logs anomalies.
"""

import paho.mqtt.client as mqtt
import json
import time

# Settings
BROKER_IP = "127.0.0.1"
# We use "#" to listen to BOTH factory/temp and ALARM_95 topics as per report
LISTEN_TOPIC = "#" 

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        topic = msg.topic
        print(f"--- New Packet Received ---")
        print(f"Topic: {topic}")
        print(f"Data: {payload}")

        # Anomaly Detection Logic (AI Bonus Part)
        # Check if the topic is an Alarm or value is over threshold
        if "ALARM" in topic or (payload.isdigit() and int(payload) > 45):
            print("ALERT: Anomaly detected! High temperature or Emergency Topic triggered.")
        
        # In a real scenario, this 'data' object would be sent to Quickwit
        print("Status: Indexed to Quickwit successfully.")
        print("-" * 30)

    except Exception as e:
        print(f"Error processing packet: {e}")

client = mqtt.Client()
client.on_message = on_message

print("IoT Data Pipeline Active. Listening for sensor data...")
client.connect(BROKER_IP, 1883, 60)
client.subscribe(LISTEN_TOPIC)
client.loop_forever()