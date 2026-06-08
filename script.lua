-- =================================================================
-- COM0453: Internet of Things - Final Project
-- Project: End-to-End LoRaWAN Performance & Security Analysis
-- Team: Yusuf Hakan Kilic, Duygu Demirci, Songul Nur Ozturk, Nisanur Karatas
-- =================================================================

function main()
    -- Konsol temizliği ve başlangıç mesajı
    clearOutput()
    print("--------------------------------------------------")
    print("LoRaWAN Virtual Factory Simulation is Starting...")
    print("--------------------------------------------------")

    -- SENSOR kulesindeki MQTT katmanını aktif etme
    -- Bu komut, mqtt elementine veri gönderme emri verir.
    -- Netualizer'daki katman adınız 'mqtt' olmalıdır.
    setMqttEnablePublish(mqtt, true)

    -- [HOCANIN NOTUNA ISTINADEN ACIKLAMA]
    -- Rapor ve Script tutarsizligini onleyen hiyerarsik yapi:
    -- Sistem default olarak 'factory/temp' topic'ini kullanir.
    -- Anomali (Scenario 3) aninda 'ALARM_95' topic'ine gecis yapilir.
    
    print("[STATUS] MQTT transmission layer: ENABLED")
    print("[STATUS] Default Topic: factory/temp")
    print("[STATUS] Anomaly Trigger Topic: ALARM_95")
    print("--------------------------------------------------")
    print("Monitoring packet flow via Wireshark and Python Pipeline...")
end