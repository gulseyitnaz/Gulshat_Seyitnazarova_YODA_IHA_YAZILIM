import cv2

frameWidth = 640 # şu iki fonksiyon videonun çerçeve boyutunu ayarlamamız için kullanılır
frameHeight = 400

 #cap = cv2.VideoCapture(0)bilgisayar kamerasını denedimm çok havalı hissetiim öcmnmd
#("")klasörden video gir/(0)bilgisayardan görüntü/(1)bilgisayara takılan kameradan görüntü
cap = cv2.VideoCapture("video.mp4") 
while True:
   x,img = cap.read()
   img = cv2.resize(img,(frameWidth,frameHeight))
   cv2.imshow("video1",img)

   if cv2.waitKey(25) & 0XFF == ord("e"): #bu fonksiyon videoyu kapatmak için 
      break

cap.release()
cv2.destroyAllWindows()