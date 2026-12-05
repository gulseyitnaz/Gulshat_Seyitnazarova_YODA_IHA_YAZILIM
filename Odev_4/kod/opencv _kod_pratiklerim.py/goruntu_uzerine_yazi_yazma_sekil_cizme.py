import cv2
import numpy as np

width, height = 400,400
img = np.zeros((width,height,3), np.uint8) #bu fonksiyonu siyah bi görüntü elde etmek için kullandım

'''
img[:] = 23,200,90 #elde ettiğim siyah görüntünün rengini buradan ayarlayabliyorum BGR'den 0 dan 255e kadar sayıyla oynayarak
img[25:100,234:400] = 23,200,90
#üstteki matris 400e 400 olan resmin belirlediğim noktalarını boyamak için kullanıldı(geri kalanı siyah)
'''
cv2.line(img,(0,0),(89,345),(23,200,90),4)
#çizgi çizmek için kullanılan fonksiyon(değişken,başlangıç nokatsı,bitiş noktası,çzginin rengi, kalınlığı)

cv2.rectangle(img,(200,290),(300,389),(45,67,108),4)
#dikdörtken çizmek için kullanılır (değişken,başalngıç noktası,bitiş noktası,çizginin rengi,kalınlığı)
#cv2.FILLED = herhangi bir şeklin içini doldurmak için kullanılır ve kalınlık kısmına yazılır
cv2.rectangle(img,(200,290),(300,389),(45,67,108),cv2.FILLED) # örn dikdörtgen içi dolu

cv2.circle(img,(356,234),80,(56,98,250),cv2.FILLED)
#daire çizmek için kullanılır(değişken, merkez, radius, renk ve kalınlık yada doldurma fonk)

cv2.putText(img,"YODA",(125,350),cv2.FONT_HERSHEY_COMPLEX,2,(125,34,134),2)
#yazı yazmak için kullanılır(değişken,yazı,baslangıç noktası,font seçimi,font boyutu,renk seçimi,kalınlığı)

cv2.imshow("original", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
