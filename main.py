import cv2
import cvzone
import math
import time
import requests
from ultralytics import YOLO

BOT_TOKEN = "8511176974:AAHqJqBqKuXRli3sKYdBjB0gJPQK7KYGgiM"
CHAT_ID = "7107289129"

def send_telegram_alert(img_path):
    """Ye function Telegram par photo bhejta hai"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
    with open(img_path, "rb") as photo:
        payload = {"chat_id": CHAT_ID, "caption": "🚨 OPTIMUS ALERT: Mobile Phone Detected!"}
        files = {"photo": photo}
        try:
            requests.post(url, data=payload, files=files)
        except Exception as e:
            print(f"Telegram bhejne mein error: {e}")

# 1.(Webcam)
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

# 2. Loading the Research Model
print("Initializing Optimus AI Engine...")
model = YOLO("best.pt")
classNames = ['Optimus: Mobile-Phone'] 

# 3. Anti-Spam Timer
cooldown_seconds = 10

while True:
    success, img = cap.read()
    if not success:
        break

    results = model(img, stream=True)
    phone_detected_this_frame = False

    for r in results:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

            # Confidence Level
            conf = math.ceil((box.conf[0] * 100)) / 100

            # Agar 50% se zyada sure hai
            if conf > 0.5:
                phone_detected_this_frame = True
                
                # Stylish RED Box (Kyunki threat hai)
                cvzone.cornerRect(img, (x1, y1, x2-x1, y2-y1), t=3, colorR=(0, 0, 255), colorC=(255, 255, 255))
                cvzone.putTextRect(img, f'{classNames[0]} {int(conf*100)}%', 
                                   (max(0, x1), max(35, y1)), scale=1.5, thickness=2, 
                                   colorR=(0, 0, 255), offset=10)
    current_time = time.time()
    if phone_detected_this_frame and (current_time - last_alert_time) > cooldown_seconds:
        print("🚨 Threat Detected! Sending photo to Telegram...")
        
        # Frame ki photo save karo
        cv2.imwrite("temp_alert.jpg", img)
        
        # Telegram par bhejo
        send_telegram_alert("temp_alert.jpg")
        
        # Timer ko reset karo
        last_alert_time = current_time

    # Display Window
    cv2.imshow("Optimus AI - Live Surveillance", img)

    # Press 'q' to Exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()