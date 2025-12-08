from flask import Flask, Response
import cv2
from ultralytics import YOLO
from picamera2 import Picamera2
import lgpio
import time
import threading

# ------------------- Servo Setup -------------------
SERVO_PIN = 12   # GPIO12 = Pin 32 on Pi 5
FREQ = 50        # 50Hz for servo control

chip = lgpio.gpiochip_open(0)
lgpio.gpio_claim_output(chip, SERVO_PIN)

# Function to move servo
def move_servo(position):
    """Move servo to a given position"""
    duty = position  # duty directly in %
    lgpio.tx_pwm(chip, SERVO_PIN, FREQ, duty)
    time.sleep(0.5)
    lgpio.tx_pwm(chip, SERVO_PIN, 0, 0)  # Stop sending PWM after move

# Start with servo at leftmost position (2.5%)
move_servo(2.5)

# ------------------- Servo Movement -------------------
last_detection_time = 0
COOLDOWN = 5
servo_moving = False

def rotate_servo():
    global servo_moving
    if servo_moving:
        return

    servo_moving = True
    print("Servo moving RIGHT ? LEFT")

    # Move to RIGHT-most (12.5%)
    move_servo(12.5)
    time.sleep(2)

    # Back to LEFT-most (2.5%)
    move_servo(2.5)
    servo_moving = False


# ------------------- Camera + YOLO -------------------
model = YOLO("last1.pt")
picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"format": "RGB888", "size": (640, 480)})
picam2.configure(config)
picam2.start()

app = Flask(__name__)

def generate_frames():
    global last_detection_time
    while True:
        frame = picam2.capture_array()
        results = model(frame, conf=0.5)
        annotated_frame = results[0].plot()

        # Trigger servo only once per detection with cooldown
        current_time = time.time()
        for box in results[0].boxes:
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]
            if (cls_name == 'bottle' or cls_name == 'PAPE' or cls_name == 'PLASTIC') and (current_time - last_detection_time > COOLDOWN):
                threading.Thread(target=rotate_servo).start()
                last_detection_time = current_time

        _, buffer = cv2.imencode('.jpg', annotated_frame)
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')

@app.route('/')
def index():
    return "<h1>Go to /video_feed to see detection</h1>"

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    print("?? Starting server at http://0.0.0.0:5000/video_feed")
    app.run(host="0.0.0.0", port=5000, debug=False)
