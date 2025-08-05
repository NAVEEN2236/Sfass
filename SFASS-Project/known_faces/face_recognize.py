import cv2
import face_recognition

# Apna face load karo
your_face = face_recognition.load_image_file("known_faces/your_face.jpg")
your_encoding = face_recognition.face_encodings(your_face)[0]  # [0] lagana hai

# Camera ON karo
cap = cv2.VideoCapture(0)  # Capital 'V' in VideoCapture

while True:
    ret, frame = cap.read()
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Correct: BGR2RGB

    # Face detect karo
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
        # Compare karo
        match = face_recognition.compare_faces([your_encoding], face_encoding)[0]  # [0] lagana hai
        name = "PAHCHANA? NAHI!"  # Default
        color = (0, 0, 255)  # Red

        if match:
            name = "TU HI HAI BOSS! 🔥"  # Recognized
            color = (0, 255, 0)  # Green

        # Box aur naam dikhao
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)  # Correct: rectangle
        cv2.putText(frame, name, (left, top-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

    cv2.imshow("Tera Face Recognizer", frame)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()