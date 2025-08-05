import cv2

# Camera ON karo
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()  # Frame capture karo
    cv2.imshow('Webcam Live', frame)  # Display karo
    
    # 'q' dabaye toh band ho
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()  # Camera release karo
cv2.destroyAllWindows()