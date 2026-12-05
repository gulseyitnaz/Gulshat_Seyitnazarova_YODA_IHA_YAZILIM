import cv2

img = cv2.imread("vesikalik.jpeg")  #dosyadan remsi okuyor,uzantısı şart örn jpg/jpeg/jpg.jpeg
img2 = cv2.imread("vesikalikgri.jpeg",0)
cv2.imwrite("vesikalikgri.jpeg",img)  #resimde değişiklik yapıp onu kaydetmek için kullanılır
cv2.imshow("vesikalikgri",img2)  #resmi göstermek için
cv2.imshow("vesikalik", img) 
cv2.waitKey(0)  #ne kadar süre açık kalacağı
cv2.destroyAllWindows()#bu waitKey() ile kullanılır tüm pencereleri kapatır