import cv2
import numpy as np

resim = "kusBakisi.jpeg"
#width,height = 400,400

img =cv2.imread(resim)
#img = cv2.resize(img, (width,height))
#width,height = 400,400
#print(img.shape)
width,height = 470,200
pts1 = np.float32([[544,668],[760,595],[611,737],[843,658]]) #bu ana fotograftaki çerçevenin koordinatları
pts2 = np.float32([[0,0],[width,0],[0,height],[width,height]]) # çerçevenin piksel sayısı
matrix = cv2.getPerspectiveTransform(pts1, pts2) 
output = cv2.warpPerspective(img, matrix, (width, height))
# bu iki fonksiyon birlikte yamuk görünen görüntüyü hesplayıp dikdortgene çevirir
print(pts1) #bu noktaları paint kullanarak elde ettim
 

for x in range (0,4):
 cv2.circle(img,(int(pts1[x][0]),int(pts1[x][1])),5,(255,0,175),cv2.FILLED)#döngü ile belirlediğim noktalrı daire içine aldım
 #daire fonk(değişken,merkez,radius,renk,dairenin içini doldurma fonk)

cv2.imshow("original", img)
cv2.imshow("kusbakisi", output)

cv2.waitKey(0)
cv2.destroyAllWindows()