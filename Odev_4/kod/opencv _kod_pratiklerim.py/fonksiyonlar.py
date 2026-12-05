import cv2
import numpy as np #Görüntü bir matris olduğu için, bu matrisi Python'da saklayacak ve hızlı işleyecek bir yapıya ihtiyaç var.
#NumPy tam olarak bnu sağlayan kütüphanedir.

kernel = np.ones((5,5), np.uint8) #Kernel, piksellere bakıp onlarla işlem yapar ve yeni bir piksel değeri üretir

resim = "foto.jpeg" #burada resme değişken atadım. Böyle yapmak daha iyi çünkü her fonksiyonun 
#içindeki ismi değiştirmek yerine burada isim değiştiriirim tüm fonksiyonlar cuk çalışır))

frameWidth = 400 #resimler büyüktü, çerçevenin enini boyunu manuel olarak değiştirdim
frameHeight = 400

img = cv2.imread(resim) #resmi dosyadan okumak
img = cv2.resize(img, (frameWidth, frameHeight)) #burada resize yaptım
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #bu fonksiyon tonlama için kullanılır
imgBlur = cv2.GaussianBlur(img, (5,5),5) #blurlama fonksiyonu , içerideki sayılarla blur efektinin derecesini ayarlayabiliriz
#imgCanny = cv2.Canny(img, 100,100)      # bu  satır denemeydi
imgCanny = cv2.Canny(imgBlur, 100,100) # genellikle nesnenin ana hatlarını çıkarmak için kullanılır
imgGen = cv2.dilate(imgCanny, kernel, 6) # çizgileri kalınlaştrıyor
imgDar = cv2.erode(imgGen, kernel, 1) # çizgileri inceltiyor


cv2.imshow("original", img)
cv2.imshow("gray", imgGray)
cv2.imshow("blur", imgBlur)
cv2.imshow("canny", imgCanny)
cv2.imshow("genişletilmiş", imgGen)
cv2.imshow("daraltma", imgDar)


cv2.waitKey(0) #resim açıldıktan sonra bekleme süresi
cv2.destroyAllWindows() #pencereleri kapatır