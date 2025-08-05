import cv2
import os

# Folder banaye jahan images save hongi
if not os.path.exists("known_faces"):
    os.mkdir("known_faces")

# Camera se 1 photo kheench ke save karo
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera open nahi ho raha!")
    exit()

print("Apna face camera ke saamne rakho...")
input("Ready? Enter dabao...")

ret, frame = cap.read()
if ret:
    cv2.imwrite("known_faces/your_face.jpg", frame)
    print("Photo li gayi! Saved as 'your_face.jpg'")
else:
    print("Photo capture nahi hua!")

cap.release()
cv2.destroyAllWindows()
