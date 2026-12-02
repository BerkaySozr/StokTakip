from datetime import datetime

import json

Urunler =[{"ad":"Süt","adet":3,"SKT":"2026-04-20"}]

try:
    with open("Urunler.json","r") as f:
        jason = json.load(f)
        Urunler = jason
except FileNotFoundError:
    pass



while True:
    print("\n1. Ürün Ekle")
    print("2.Ürün Listeleme")
    print("3.Tarihi Yaklaşan Ürünler")
    print("4.Çıkış Yap")


    secimm = input("Seciminiz")
    if secimm == "1":


        while True:
            Urun = input("Ürün Adı Giriniz\n")

            if(Urun != ""):
                break

        while True:
            try:
                Adet= input("Adet:")
                Adet= int(Adet)
            except:
                print("Tam Sayı Giriniz\n")
                continue
            if(Adet > 0):
                break


        while True:
            Son_Kullanma = input("Son Kullanma Giriniz\n")


            try:
                Son_Kullanma = datetime.strptime(Son_Kullanma,"%Y-%m-%d")
                Son_Kullanma = Son_Kullanma.strftime("%Y-%m-%d")
                break

            except ValueError:
                print("Hatalı Tarih\n")

        Urunler.append({"ad": Urun, "adet": Adet, "SKT": Son_Kullanma})
        with open("Urunler.json", "w") as f:
                f.write(json.dumps(Urunler))


    elif secimm == "2":

        for xurun in sorted(Urunler,key=lambda urun:urun["SKT"]):
            print(f"{xurun['ad']} | {xurun['adet']} adet | {xurun['SKT']}")


    elif secimm == "3":

        bugun =datetime.today().date()
        for xurun in Urunler:
            skt = datetime.strptime(xurun["SKT"],"%Y-%m-%d").date()
            kalan_gun = (skt - bugun).days
            if 0 <= kalan_gun <= 7:
                print(f"{xurun['ad']} | {xurun['adet']} adet | {kalan_gun} gün kaldı")


    elif secimm == "4":
        break