import cv2

from detection.detector import ObjectDetector
from tracking.tracker import ObjectTracker
from utils.config import VIDEO_PATH, OUTPUT_PATH


def main():

    detector = ObjectDetector()
    tracker = ObjectTracker()

    video = cv2.VideoCapture(VIDEO_PATH)

    width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = video.get(cv2.CAP_PROP_FPS)

    writer = cv2.VideoWriter(
        OUTPUT_PATH,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height)
    )

    while True:

        ret, frame = video.read()

        if not ret:
            break


        detections = detector.detect(frame)

        tracked_objects = tracker.update(detections)


        for obj in tracked_objects:

            x1,y1,x2,y2,obj_id,label = obj

            cv2.rectangle(
                frame,
                (x1,y1),
                (x2,y2),
                (0,255,0),
                2
            )

            cv2.putText(
                frame,
                f"{label} ID:{obj_id}",
                (x1,y1-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0,255,0),
                2
            )


        writer.write(frame)

        cv2.imshow(
            "Object Detection and Tracking",
            frame
        )


        if cv2.waitKey(1)==27:
            break


    video.release()
    writer.release()
    cv2.destroyAllWindows()


if __name__=="__main__":
    main()