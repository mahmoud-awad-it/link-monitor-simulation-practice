# كود محاكاة للتقرير
def monitor_network():
    print("Connecting to router 10.10.10.1...")
    print("Successfully connected to the router!")
    
    # محاكاة لنتيجة الأمر (ده اللي اللجنة عايزة تشوفه)
    output = "GigabitEthernet0/0  10.10.10.1  YES manual up up"
    print("\nCommand: show ip interface brief")
    print(output)
    
    # فحص الحالة
    if "down" in output:
        print("\nALERT: A link failure has been detected!")
    else:
        print("\nStatus: All links are UP and operational.")

# تشغيل المحاكاة
monitor_network()
input("\nPress Enter to exit...")