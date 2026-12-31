import cv2

camera = cv2.VideoCapture(0)  # Open the default camera (usually the built-in webcam)

ret, frame = camera.read()  # Read a frame from the camera

cv2.imshow("Camera Feed", frame)  # Display the captured frame in a window

cv2.waitKey(0)  # Wait for a key press to close the window
cv2.destroyAllWindows()  # Close all OpenCV windows
