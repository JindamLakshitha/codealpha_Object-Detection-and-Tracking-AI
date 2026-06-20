from ultralytics import YOLO


class ObjectDetector:

    def __init__(self):

        self.model = YOLO("yolov8n.pt")


    def detect(self,frame):

        results = self.model(frame)

        detections=[]


        for result in results:

            boxes=result.boxes


            for box in boxes:

                x1,y1,x2,y2 = box.xyxy[0]

                confidence=float(box.conf[0])

                class_id=int(box.cls[0])

                label=self.model.names[class_id]


                if confidence > 0.5:

                    detections.append(
                        [
                        int(x1),
                        int(y1),
                        int(x2),
                        int(y2),
                        label
                        ]
                    )


        return detections