import cv2

def draw_rectangle(frame):
    cv2.rectangle(
        frame,
        (500, 200),
        (1000, 700),
        (0, 255, 0),
        3
    )

    return frame
