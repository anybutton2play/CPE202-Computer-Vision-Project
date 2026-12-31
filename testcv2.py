import cv2

from modules.detection import detect_objects

cap =  cv2.VideoCapture(r"C:\Users\user\CPE202-Computer-Vision-Project\assets\12207144_1920_1080_30fps.mp4")   

if not cap.isOpened(): #if the video cannot be opened, exit the program
    print("Error: Cannot open video")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS) #get fps of the video

# Get video properties
total_frames = cap.get(
    cv2.CAP_PROP_FRAME_COUNT
)

width = cap.get(
    cv2.CAP_PROP_FRAME_WIDTH
)

height = cap.get(
    cv2.CAP_PROP_FRAME_HEIGHT
)

duration = total_frames / fps if fps > 0 else 0

#display video information
print("FPS:", fps)
print("Total frames:", total_frames)
print("Width:", width)
print("Height:", height)
print("Duration:", duration, "seconds")
print("to exit press 'q'")

#display video frames in a loop
while True:
    
    # Read the next frame
    ret, frame = cap.read()


    # Stop when video ends
    if not ret:
        break
    
    from modules.detection import detect_objects
    frame = detect_objects(frame)

    #from modules.drawing import draw_rectangle (Commented out to show detection instead of rectangle)
    #frame = draw_rectangle(frame)
    # Display current frame
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    #cv2.imshow("grayscaled video", gray) #grayscaled video (commeted out to show normal colored video)
    cv2.imshow("Video Player", frame) #normal colored video

    # Press Q to exit
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break



# Release video
cap.release()
cv2.destroyAllWindows()