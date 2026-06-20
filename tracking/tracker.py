from deep_sort_realtime.deepsort_tracker import DeepSort


class ObjectTracker:


    def __init__(self):

        self.tracker = DeepSort(
            max_age=30
        )


    def update(self,detections):

        tracks=[]


        formatted=[]


        for det in detections:

            x1,y1,x2,y2,label=det

            formatted.append(
                (
                [x1,y1,x2-x1,y2-y1],
                0.9,
                label
                )
            )


        results=self.tracker.update_tracks(
            formatted,
            frame=None
        )


        for track in results:

            if not track.is_confirmed():
                continue


            box=track.to_ltrb()

            tracks.append(
                [
                int(box[0]),
                int(box[1]),
                int(box[2]),
                int(box[3]),
                track.track_id,
                track.get_det_class()
                ]
            )


        return tracks