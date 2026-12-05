import cv2
import numpy as np

circles = np.zeros((4,2),np.int32)
counter = 0

def mousePoints(event,x,y):
    global counter
    if event == cv2.EVENT_LBUTTONDOWN:
        circles[counter] = x,y
        counter +=1
        print(circles)

cv2.namedWindow("original",cv2.WINDOW_NORMAL) 
resim = "kusBakisi.jpeg"
img = cv2.imread(resim)
while True:
    if counter == 4:
        width,height = 470,200
        pts1 = np.float32([circles[0],circles[1],circles[2],circles[3]]) 
        pts2 = np.float32([[0,0],[width,0],[0,height],[width,height]])
        matrix = cv2.getPerspectiveTransform(pts1, pts2) 
        output = cv2.warpPerspective(img, matrix, (width, height))
        cv2.imshow("kusbakisi", output)

    for x in range (0,4):
           cv2.circle(img,(int(circles[x][0]),int(circles[x][1])),5,(255,0,175),cv2.FILLED)
            


    cv2.imshow("original", img)
    cv2.setMouseCallback("original",mousePoints)

    cv2.waitKey(0)
    cv2.destroyAllWindows()