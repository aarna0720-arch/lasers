import serial
import serial.tools.list_ports
import time

# ------------------------------
# FIND AVAILABLE SERIAL PORTS
# ------------------------------
print("Searching for available ports...")
ports = serial.tools.list_ports.comports()

if not ports:
    print("No serial ports found! Plug in your Arduino.")
    exit()

print("\nAvailable Ports:")
for p in ports:
    print(" -", p.device)

# ------------------------------
# CONNECT TO ARDUINO
# ------------------------------
arduino_port = ports[0].device   # picks first detected port
baud_rate = 9600                 # must match Arduino code

print("\nConnecting to:", arduino_port)

try:
    ser = serial.Serial(arduino_port, baud_rate, timeout=1)
    time.sleep(2)  # wait for Arduino reset
    print("Connected successfully!\n")
except:
    print("Failed to connect to Arduino!")
    exit()

# ------------------------------
# SEND COMMANDS + MEASURE
# ------------------------------

def turn_laser_on():
    ser.write(b"ON\n")
    print("Laser turned ON")

def turn_laser_off():
    ser.write(b"OFF\n")
    print("Laser turned OFF")

def get_measurement():
    ser.write(b"MEASURE\n")   # asks Arduino for measurement
    time.sleep(0.1)
    data = ser.readline().decode().strip()
    if data:
        print("Distance:", data, "cm")
    else:
        print("No data received")

# ------------------------------
# MAIN LOOP (example calls)
# ------------------------------

turn_laser_on()
time.sleep(1)

print("Taking measurements...")
for i in range(5):
    get_measurement()
    time.sleep(0.5)

turn_laser_off()
print("Done!")
