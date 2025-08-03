
import cv2
from pyzbar.pyzbar import decode
import datetime

cap = cv2.VideoCapture(0)

print("Press 'q' to quit")

while True:
    ret, frame = cap.read()
    for code in decode(frame):
        data = code.data.decode('utf-8')
        print(f"Scanned: {data} at {datetime.datetime.now()}")
        cv2.putText(frame, data, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("QR Scanner", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
