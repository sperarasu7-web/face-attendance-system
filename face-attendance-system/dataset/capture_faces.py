import cv2
import os

name = input("Enter your name: ")

dataset_path = "dataset/" + name

if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

cam = cv2.VideoCapture(0)

count = 0

while True:
    ret, frame = cam.read()

    if not ret:
        print("Camera not detected")
        break

    cv2.imshow("Capture Faces", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        img_name = dataset_path + "/img_" + str(count) + ".jpg"
        cv2.imwrite(img_name, frame)
        print("Image saved:", img_name)
        count += 1

    elif key == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()