import cv2

resim = "bayrak.jpeg"


img = cv2.imread(resim)
print(img.shape) #(1259(yukseklik), 1080(genişlik),3(bgr yani kullanılan renk kanalı))

 
width, height = 400,400
imgRes = cv2.resize(img, (width, height)) #bu fonksiyonda genişlik ilk önce sonra yükseklik yazılır
imgCrop = img[200:450, 300:700] #resimler matrisler üzerinden oluştugu için kırpma için fonk kullanmıyoruz
imgCropRes = cv2.resize(imgCrop,(img.shape[1],img.shape[0])) #img.shape[1]=genişlik, img.shape[0]=yükseklik
#burada croplayıp elde ettiğim fotoyu orijinal fotonun boyutuna getirdim


cv2.imshow("original",img)
cv2.imshow("resized", imgRes)
cv2.imshow("cropped",imgCrop)
cv2.imshow("imgCropRes",imgCropRes)

cv2.waitKey(0)
cv2.destroyAllWindows()