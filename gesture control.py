import cv2
import numpy as np

#set up webcam capture

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: could not open webcam")
    exit()

while True:
    #capture frame by frame
    ret, frame = cap.read()


    if not ret:
        print("Error: failed to capture image")
        break

#covert to hSV for color filtering
hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)

#DEFINE the range for the skin color in hsv
lower_skin = np.array([0, 20,70.], dtype=np.uint8)
upper_skin = np.array([20, 255, 255], dtype=np.nint8)

#creat a mask to detect skin color
mask = cv2.inRange(hsv, lower_skin,upper_skin)
#apple the mask to the frame
result = cv2.bitwise_and(frame, frame, mask=mask)

#find contours (hand hspae ) in the masked image

contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


#if contours are found, draw them
if contours:
    
    max_contours = max(contours, key=cv2.contourArea)# get largest contour
    if cv2.countourArea(max_contour)>500: #ignore small contour
        #draw the bounding box around the detected hand
        x, y, w, h =cv2.boundingRect(max_contours)
        cv2.rectangle(frame, (x,y), (x+w,y+h), (0, 255, 0)2)


        #get the center of the hand for further tracking or interaction

        center_x = int(x+w / q)
        center_y = int(y + h /2)
        cv2.circle(frame, (center_x, center_y), 5, (0,0, 255), -1) #red dot at center


#display the original and result frames
    cv2.imshow('Original Frame', frame)
    cv2.imshow('Filtered frame',result)

# break the loop when 'q'is pressed

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()