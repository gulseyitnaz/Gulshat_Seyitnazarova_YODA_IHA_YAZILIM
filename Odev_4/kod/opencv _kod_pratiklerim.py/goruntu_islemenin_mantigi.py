import cv2

img = cv2.imread("vesikalik.jpeg")
cv2.imshow("vesikalik",img)
"""
3lü matrislerle çalışır ve 3 renk kanalı vardır (blue, green,red) ve 255e kadar renk kodu vardır 



"""
print(img) #renk matrisi
print(type(img))
print(img.shape)# (350(yükseklik), 295(genişlik),3(renk kanalı bgr(mavi,yeşil,kırmızı)))
print(img.size)#bu da o üçünün çarpımı 350*295*3=kaç tane piksel oldugunu gösterir
print(img.dtype)# data tipini gösterir unsigned int 8 byte

cv2.waitKey(0)
cv2.destroyAllWindows()
