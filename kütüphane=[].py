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