import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Could not access webcam")
    exit()

while True:
    ret, frame = cap.read()
    
    from modules.detection import detect_objects
    frame = detect_objects(frame)

    if not ret:
        print("Couldn't read frame")
        break

    cv2.imshow("iPhone Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()