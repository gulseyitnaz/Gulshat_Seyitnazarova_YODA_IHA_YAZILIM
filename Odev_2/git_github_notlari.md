# Git ve GitHub Notlarim

###### Git

&#x20; **Git** **projedeki her değişikliği kaydeden bir sürüm kontrol sistemidir. Yani biraz daha açarsam: Kaydettiğimiz dosyalarda zaman içerisinde yaptığımız her değişikleri kaydeder. Bununla beraber ne değişti, kim değiştirdi, ne zaman değişti görebiliceğimiz mükemmel bir icattır)).** 

&#x20; **Bir mühendisin ne işine yarar? Diyelim bir projeye başladım ilk sürümünü yazdım kaydettim. Sonra o projeye değişiklik ekledim yine kaydettim, ondan sonra yine aynı şeyi birkaç defa tekrarladım ve kaydettim. Sonuç olarak eğer yeni başlayan bir yazılımcıysam kendi gelişimimi görebilmek, ne zaman içerisinde ne kadar geliştiğimi, bu zaman aralığında neleri öğrendiğimi, 6. sürümdeyken 5. 6. sürümdeki metodda yazdığım kodları, kullandığım araçları değiştirmek istersem 0 dan başlamak yerine 4.sürümden başlama imkanı  gibi yararları vardır. Eğer ekipçe  bir projede çalışıyorsam projenin ana kopyası GitHub gibi bir yerde durur. Herkes oradan kendi bilgisayarına bir kopya indirir (clone). Herkes herşeyden (zaman/mekan) bağımsız kendi yerel reposunda alan açıp(branch) maini bozmadan kendi kopyasında çalışır. Sonrasında değişiklikleri yerel repoya kaydeder(commit). Ne zaman isterse yerel repodaki commitleri Githubdaki repoya gönderir(push). Başkalarının repoya eklediklerini yerel repoya indirmek için de pull yapar.** 



**Github**

&#x20;**Github ise Git projelerinin internette durduğu ve aynı proje üzerinde birden fazla kişinin çalışmasına olanak sağlayan internetle çalışan bir servistir.** 



**Repository (repo): Projenin dosyalarının ve geçmişinin durduğu yer.**

**Commit: Projenin o anki hâlinin kaydı. Oyundaki save noktası gibi.**

**Branch (dal): Ana projeyi bozmadan ayrı bir yerde çalışmayı sağlar.**

**Merge: Bir daldaki değişiklikleri başka bir dala birleştirmek.**

**Remote: Projenin internetteki (GitHub’daki) kopyası.**



**Git Terminal komutları**

**git init: Klasörü Git deposuna çevirir.**

**git clone: GitHub’daki repoyu bilgisayara indirir.**

**git status: Hangi dosyalar değişti, gösterir.**

**git add .: Değişiklikleri kayda hazırlar.**

**git commit -m "mesaj": Hazırlananları kaydeder.**

**git push: Kayıtları GitHub’a gönderir.**

**git pull: GitHub’daki yenilikleri bilgisayara indirir.**

**git branch: Dalları gösterir.**

**git switch -c odev\_2: Yeni dal açar ve ona geçer.**

**git merge odev\_2: odev\_2’yi bulunduğum dala birleştirir.**

**git log --oneline: Geçmiş kayıtları listeler.**



**Bunlar dışında da pwd, status, reset, ls, cd, rm.. gibi terminal komutları vardır.**



**terminalde kullandığım komutlardan bir kesit**

**cd Detskop**

**ls**

**cd Gulshat\_Seyitnazarova\_YODA\_IHA\_YAZILIM**

**git branch**

**notepad Odev\_2/26058908\_odev\_2.md**

**Nota ekleme yaptım ctrl+S ile kaydettim ve Notepadi kapattım.**

**git status**

**git add .**

**git commit -m "Odev\_2 notlarinin devami eklendi"**

**git push**

**git status** 

**aynı şekilde git\_github\_notlari bu dosyayı açtım notlarımı yazıyorum ve bittikten sonra aynı şekilde pushlayacağım. Ondan sonra** 

**git switch master** 

**git merge odev\_2**

**git push**

**sonrasında da**

**git branch**

**mkdir Odev\_1 klasörü sonra pdfyi yükleyip commitleyip push yapacağım, tüm yaptığım işlemleri git status ile check out yapacağım ve sizinle bu private repomu paylaşacağım))). Keyifli okumalar.** 

**NOT: Tüm notlarımı doğal dille yazmamın nedeni ileride unuttuğum bir durum olursa kendi notlarımı açıp okumak). İleride Kritik tasarım raporunda tabiki resmi bir dil kullanırım..**



