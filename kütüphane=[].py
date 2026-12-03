kütüphane=[]
def kitap_ekleme():
    kitap_adi=input("kitap adini giriniz: ")
    yazar_adi=input("yazar adini giriniz: ")
    yayin_tarihi=input("yayin tarihini giriniz: ")
    kitap_Id=input("kitap id giriniz: ")
    kitapevi=input("kitap evini giriniz: ")
    sayfa_sayisi=input("sayfa sayisini giriniz: ")
    kategori=input("kitap kategorisini giriniz: ") 
    kitap={
        "kitap_adi":kitap_adi,
        "yazar_adi":yazar_adi,
        "yayin_tarihi":yayin_tarihi,
        "kitap_id":kitap_Id,
        "kitapevi":kitapevi,
        "sayfa_sayisi":sayfa_sayisi,
        "kategori":kategori
    }
    kütüphane.append(kitap)
def kitaplari_listele(kitap):
    print("kitap adi: ",kitap["kitap_adi"])
    print("yazar adi: ",kitap["yazar_adi"])
    print("yayin tarihi: ",kitap["yayin_tarihi"])
    print("kitap id: ",kitap["kitap_id"])
    print("kitap evi: ",kitap["kitapevi"])
    print("sayfa sayisi: ",kitap["sayfa_sayisi"])
    print("kategori: ",kitap["kategori"])
 def yazara_gore_kitap_arama():
     yazar_adi=input("yazar adini giriniz: ")
    for kitap in kütüphane:
        if kitap["yazar_adi"]==yazar_adi:
            kitaplari_listele(kitap)
                break
    else:
        print("kitap bulunamadi")
def kategoriye_gore_kitap_arama():
     kategori=input("kategori giriniz: ")
    for kitap in kütüphane:
        if kitap["kategori"]==kategori:
           kitaplari_listele(kitap)
                break
    else:
        print("kitap bulunamadi")
def arama():
    print("1. Yazara göre kitap arama")
    print("2. Kategoriye göre kitap arama")
    secim=input("arama yapmak icin 1'e, cikmak icin 2'ye basin: ")
    if secim=="1":
        yazara_gore_kitap_arama()
    elif secim=="2":
        kategoriye_gore_kitap_arama() 
        
