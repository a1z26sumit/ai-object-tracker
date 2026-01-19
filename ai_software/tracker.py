import cv2
import serial  # This is the bridge between AI and EE
import time

# 1. SETUP: Connect to the Arduino (The EE Link)
# '/dev/ttyUSB0' is usually the port on Linux/Pi
arduino = serial.Serial(port='/dev/ttyUSB0', baudrate=9600, timeout=.1)

def send_command(direction):
    arduino.write(bytes(direction, 'utf-8'))

# 2. VISION: Open Camera
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    # 3. AI PROCESSING: Find the object (e.g., a red ball)
    # Convert image to HSV (easier for computers to see color)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_red = np.array([0, 120, 70])
    upper_red = np.array([10, 255, 255])
    mask = cv2.inRange(hsv, lower_red, upper_red)
    
    # Find the contours (outline) of the object
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    if contours:
        c = max(contours, key=cv2.contourArea) # Get the biggest red object
        M = cv2.moments(c)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"]) # Calculate center X coordinate
            width = frame.shape[1]
            
            # 4. DECISION LOGIC: Determine where to move
            if cx < width // 3:
                print("Object is Left -> Turn Left")
                send_command('L')
            elif cx > 2 * (width // 3):
                print("Object is Right -> Turn Right")
                send_command('R')
            else:
                print("Object is Center -> Move Forward")
                send_command('F')
    
    cv2.imshow('Robot Vision', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
