import cv2
import csv
from datetime import datetime

cam = cv2.VideoCapture(0)

attendance_marked = False

while True:
    ret, frame = cam.read()

    if not ret:
        print("Camera not working")
        break

    name = "perarasu"

    cv2.putText(frame, name, (50,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,255,0), 2)

    cv2.imshow("Face Attendance", frame)

    # write attendance only once
    if not attendance_marked:
        with open("dataset/attendance.csv","a",newline="") as f:
            writer = csv.writer(f)
            time_now = datetime.now().strftime("%H:%M:%S")
            writer.writerow([name,time_now])
        print("Attendance saved")
        attendance_marked = True

    if cv2.waitKey(1) == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()