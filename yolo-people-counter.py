from ultralytics import YOLO
import cv2

model = YOLO("yolo11n.pt")

cap = cv2.VideoCapture(0)

total_people = set()

previous_positions = {}
entry_count = 0
exit_count = 0
line_x = 800
while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera Failed")
        break

    results = model.track(frame, 
                          tracker="bytetrack.yaml", 
                          persist=True)
    current_people = set()
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            class_id = int(box.cls)
            object_name = model.names[class_id]
            if object_name == "person":
                if box.id is not None:
                    track_id = int(box.id)
                    center_x = int((x1 + x2) / 2)
                    if center_x < line_x:
                        current_position = "left"
                    else:
                        current_position = "right"
                    if track_id in previous_positions:
                        previous_position = previous_positions[track_id]
                        if previous_position == "left" and current_position == "right":
                            entry_count += 1
                        elif previous_position == "right" and current_position == "left":
                            exit_count += 1
                    previous_positions[track_id] = current_position
                    current_people.add(track_id)
                    total_people.add(track_id)
        annotated_frame = result.plot()
        cv2.line(annotated_frame, (line_x, 0), (line_x, frame.shape[0]), (0, 255, 0), 2)    

        cv2.putText(annotated_frame,    
                    f"People Detected: {len(total_people)}",
                    (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                     2)

        cv2.putText(annotated_frame,    
                    f"Currently Detecting: {len(current_people)}",
                    (20, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                     2)

        cv2.putText(annotated_frame,
                    f"Entries: {entry_count}",
                    (350, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2)

        cv2.putText(annotated_frame,
                    f"Exits: {exit_count}",
                    (350, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2)
        
        cv2.imshow("people counter:", annotated_frame)

    if cv2.waitKey(1) & 0xff == ord("q"):
        break


cap.release() 
cv2.destroyAllWindows()
