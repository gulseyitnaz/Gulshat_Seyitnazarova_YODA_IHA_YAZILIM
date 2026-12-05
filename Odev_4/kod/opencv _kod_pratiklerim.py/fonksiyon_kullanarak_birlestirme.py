import cv2
import numpy as np

frameWidth = 800
frameHeight = 800
cap = cv2. VideoCapture(0)
cap.set(3, frameWidth)
cap.set(4, frameHeight)

def stackImages(scale, imgArray):
    rows = len(imgArray)
    cols = len(imgArray[0])
    rowsAvailable = isinstance(imgArray[0], list)
    width = imgArray[0][0].shape[1]
    height = imgArray[0][0].shape[0]

    if rowsAvailable:
        for x in range(0, rows):
            for y in range(0, cols):
                if imgArray[x][y].shape[:2] == imgArray[0][0].shape[:2]:
                    imgArray[x][y] = cv2.resize(imgArray[x][y], (0, 0), None, scale, scale)
                else:
                    imgArray[x][y] = cv2.resize(imgArray[x][y], (imgArray[0][0].shape[1], imgArray[0][0].shape[0]), None, scale, scale)
                if len(imgArray[x][y].shape) == 2:
                    imgArray[x][y] = cv2.cvtColor(imgArray[x][y], cv2.COLOR_GRAY2BGR)
        imageBlank = np.zeros((height, width, 3), np.uint8)
        hor = [imageBlank] * rows
        hor_con = [imageBlank] * rows
        for x in range(0, rows):
            hor[x] = np.hstack(imgArray[x])
        ver = np.vstack(hor)
    else:
        for x in range(0, rows):
            if imgArray[x].shape[:2] == imgArray[0].shape[:2]:
                imgArray[x] = cv2.resize(imgArray[x], (0, 0), None, scale, scale)
            else:
                imgArray[x] = cv2.resize(imgArray[x], (imgArray[0].shape[1], imgArray[0].shape[0]), None, scale, scale)
            if len(imgArray[x].shape) == 2:
                imgArray[x] = cv2.cvtColor(imgArray[x], cv2.COLOR_GRAY2BGR)
        hor = np.hstack(imgArray)
        ver = hor
    return ver # bu fonksiyon youtubedaki eğitmenden alınmıştır(o da yapay zekadan almış)

while True:
    x,img = cap.read() 
    kernel = np.ones((5,5),np.uint8)
    print(kernel)
    #resim = "foto.jpeg"
    #img =cv2.imread(resim)
    img = cv2.resize(img, (frameWidth, frameHeight)) #burada resize yaptım
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #bu fonksiyon tonlama için kullanılır
    imgBlur = cv2.GaussianBlur(img, (5,5),5) #blurlama fonksiyonu , içerideki sayılarla blur efektinin derecesini ayarlayabiliriz
    #imgCanny = cv2.Canny(img, 100,100)      # bu  satır denemeydi
    imgCanny = cv2.Canny(imgBlur, 100,100) # genellikle nesnenin ana hatlarını çıkarmak için kullanılır
    imgGen = cv2.dilate(imgCanny, kernel, 6) # çizgileri kalınlaştrıyor
    imgDar = cv2.erode(imgGen, kernel, 1) # çizgileri inceltiyor

    #ilk başta fonksiyonu kullanarak fotografları birleştirdim. Sonrasında video okuma kullandım)

    StackedImages = stackImages(0.25 ,([img, imgGray, imgBlur],[imgCanny, imgGen, imgDar],[img, imgBlur, imgCanny])) 
    #bu fonksiyondaki sayı değeri resimlerin boyutunu ayarlamak için kullanılır, ve stackImages fonk aracılığıyla birleşti
    cv2.imshow("Stacked Images", StackedImages)
    if cv2.waitKey(1) & 0xFF == ord("e"): #videoyu kapatmak için
        break
cv2.waitKey(0)
cv2.destroyAllWindows()