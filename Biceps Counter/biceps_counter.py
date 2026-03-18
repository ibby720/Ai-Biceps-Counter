# Import required libraries
import cv2                # OpenCV for camera and image display
import mediapipe as mp    # MediaPipe for pose detection
import numpy as np        # Used for angle calculations
import time               # Used for timing reps and FPS

# Initialize MediaPipe Pose model
mp_pose = mp.solutions.pose
mp_draw = mp.solutions.drawing_utils

# Open the webcam
cap = cv2.VideoCapture(0)

# Rep counter variables
counter = 0
stage = "down"
last_rep_time = 0
show_image_until = 0

# FPS variables
pTime = 0

# Load rep completion image
rep_img = cv2.imread("biceps.jpg")


# Function to calculate the elbow angle
def calculate_angle(a,b,c):

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(c[1]-b[1],c[0]-b[0]) - np.arctan2(a[1]-b[1],a[0]-b[0])
    angle = np.abs(radians*180.0/np.pi)

    if angle > 180:
        angle = 360-angle

    return angle


# Start pose detection
with mp_pose.Pose(min_detection_confidence=0.5,
                  min_tracking_confidence=0.5) as pose:

    while True:

        # Capture camera frame
        ret, frame = cap.read()
        if not ret:
            break

        # Convert frame to RGB for MediaPipe
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Process pose detection
        results = pose.process(image)

        # Convert back to BGR for OpenCV display
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # If skeleton detected
        if results.pose_landmarks:

            # Draw skeleton
            mp_draw.draw_landmarks(
                image,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

            landmarks = results.pose_landmarks.landmark

            # Get arm joint coordinates
            shoulder = [landmarks[12].x, landmarks[12].y]
            elbow = [landmarks[14].x, landmarks[14].y]
            wrist = [landmarks[16].x, landmarks[16].y]

            # Calculate elbow angle
            angle = calculate_angle(shoulder, elbow, wrist)

            # Display angle on screen
            cv2.putText(image,str(int(angle)),(450,80),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),2)

            current_time = time.time()

            # Detect arm straight position
            if angle > 150:
                stage = "down"

            # Detect curl completion
            if angle < 45 and stage == "down":

                if current_time - last_rep_time > 0.7:

                    stage = "up"
                    counter += 1
                    last_rep_time = current_time

                    # Show rep image
                    show_image_until = current_time + 0.5


        # Draw rep counter UI
        cv2.rectangle(image,(0,0),(250,100),(0,0,0),-1)

        cv2.putText(image,"REPS",(10,30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(255,255,255),2)

        cv2.putText(image,str(counter),(10,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    2,(0,255,0),3)


        # Display rep completion image
        if time.time() < show_image_until and rep_img is not None:

            small_img = cv2.resize(rep_img,(180,180))

            h,w,_ = small_img.shape
            frame_h, frame_w, _ = image.shape

            x_offset = frame_w - w - 20
            y_offset = 20

            image[y_offset:y_offset+h, x_offset:x_offset+w] = small_img


        # -------- FPS CALCULATION --------

        cTime = time.time()
        fps = 1/(cTime - pTime) if pTime != 0 else 0
        pTime = cTime

        cv2.putText(image,f"FPS: {int(fps)}",
                    (10,140),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(0,255,255),2)

        # --------------------------------


        # Display final frame
        cv2.imshow("Biceps Counter",image)

        # Press Q to quit
        if cv2.waitKey(10) & 0xFF == ord('q'):
            break


# Release camera and close windows
cap.release()
cv2.destroyAllWindows()