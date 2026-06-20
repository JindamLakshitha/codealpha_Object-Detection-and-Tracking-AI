import cv2


def resize_frame(frame,width,height):

    return cv2.resize(
        frame,
        (width,height)
    )


def display_message(frame,text):

    cv2.putText(
        frame,
        text,
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    return frame