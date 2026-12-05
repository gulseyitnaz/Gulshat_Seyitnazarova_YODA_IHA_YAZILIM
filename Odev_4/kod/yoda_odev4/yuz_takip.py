import cv2
import time

video_yolu = "C:/Users/usk30/kod/yoda_odev4/Head Rotation.mp4" #video dosyasinin yolu (kamera kullanmak icin 0 yazabiliriz)


yuz_dosyasi = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
yuz_bulucu = cv2.CascadeClassifier(yuz_dosyasi)# opencvnin hazir yuz tanima dosyasini yukluyoruz

kamera = cv2.VideoCapture(video_yolu)

noktalar = []

yuz_ilk_gorulme_zamani = None

while True:
    ret, frame = kamera.read()

  
    if ret == False:
        print("Video bitti")  # video bittiyse donguden cik
        break

    gri = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #resmi gri yapiyoruz cunku yuz bulucu gri resimle calisiyor

    yuzler = yuz_bulucu.detectMultiScale(gri, 1.1, 5, minSize=(60, 60)) #yuzleri bul

    if len(yuzler) > 0:
    
        en_buyuk = yuzler[0]
        for yuz in yuzler:
            if yuz[2] * yuz[3] > en_buyuk[2] * en_buyuk[3]: #birden fazla yuz varsa en buyugunu aliyoruz
                en_buyuk = yuz

        x = en_buyuk[0]
        y = en_buyuk[1]
        w = en_buyuk[2]
        h = en_buyuk[3]

        cv2.rectangle(frame, (x, y), (x + w, y + h), (90, 25, 56), 2)  #yuzun etrafina kutu ciz

        merkez_x = x + w // 2
        merkez_y = y + h // 2 #kutunun merkezini hesapla
        cv2.circle(frame, (merkez_x, merkez_y), 4, (45, 67, 236), -1)

        yazi = "Merkez: (" + str(merkez_x) + ", " + str(merkez_y) + ")"
        cv2.putText(frame, yazi, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (34, 127, 67), 2) 
         #merkez koordinatini sol ust koseye yaz

        noktalar.append((merkez_x, merkez_y))
         #noktayi listeye ekle, 60tan fazla olursa en eskisini sil buffer dolup sistemi bozmasın diye
        if len(noktalar) > 60:
            noktalar.pop(0)

        if yuz_ilk_gorulme_zamani == None:  #yuz ilk defa goruldugunde zamani kaydet
            yuz_ilk_gorulme_zamani = time.time()

        gecen_sure = time.time() - yuz_ilk_gorulme_zamani #kutunun merkezini hesapla

    else:
        yuz_ilk_gorulme_zamani = None #yuz kayboldu, sayaci sifirla
        gecen_sure = 0
        cv2.putText(frame, "Yuz yok", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (47, 98, 65), 4)

    for i in range(1, len(noktalar)):  #son 60 noktayi cizgiyle birlestir
        cv2.line(frame, noktalar[i - 1], noktalar[i], (1, 235, 67), 2)

    sure_yazisi = "Sure: " + str(round(gecen_sure, 1)) + " sn"  #sureyi sag ust koseye yaz
    genislik = frame.shape[1]
    cv2.putText(frame, sure_yazisi, (genislik - 200, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (87, 13, 56), 4)

    cv2.imshow("Yuz Takip", frame)

    if cv2.waitKey(30) & 0xFF == ord("e"): #e ywe basınca çıkıcak
        break

kamera.release()
cv2.destroyAllWindows()
# made in gulshat 