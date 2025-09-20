def sayi_oku(sayi_str):                                                                              #         Binlere kadar tam sayı ve ondalık sayı okuyan fonksiyon        #
    from decimal import Decimal                                                                      # Matematiksel kesinlik için decimal import ettik.
    negatif = False                                                                                  # Girilen sayının eksi ya da artı olup olmamasına göre yazıyı değiştireceğiz.
    if sayi_str.startswith("-"):                                                                     # Başında - varsa negatif.
        negatif = True                                                                               # Başında - varsa negatif True çevirdik.
        sayi_str = sayi_str[1:]                                                                      # - dışındakileri alıyoruz sayi_str içine negatif ise.
    if "," in sayi_str:
        ayirici = ","
    elif "." in sayi_str:
        ayirici = "."
    else:                                                                                           # Nokta ve virgülü belirttik küsurat okurken araya koymak için.
        ayirici = None
    if ayirici:
        tam_str, kesir_str = sayi_str.split(ayirici, 1)                                             # Ayırıcı varsa sayiyi ayirici ile bölüyoruz.
    else:
        tam_str, kesir_str = sayi_str, ""
    if kesir_str:
        num_str = tam_str + "." + kesir_str
    else:
        num_str = tam_str                                                                           # Kesir varsa şöyle yap yoksa böyle yap yazdık buraya kadar.
    numeric_value = Decimal(num_str)                                                                # Kesir varsa . ile birleştirilir (çünkü Decimal nokta tanır). numeric_value → gerçek matematiksel değeri tutar.
    birler = ["", "Bir", "İki", "Üç", "Dört", "Beş", "Altı", "Yedi", "Sekiz", "Dokuz"]
    onlar  = ["", "On", "Yirmi", "Otuz", "Kırk", "Elli", "Altmış", "Yetmiş", "Seksen", "Doksan"]    # Sayıları okuyabilmek için hazır listeler: birler ve onlar.

    tam_sayi = int(tam_str) if tam_str else 0 
    tam_okunus = [] 
    if tam_sayi == 0:
        tam_okunus.append("Sıfır")                                                                  # Tam sayı yeri boş ise sıfır yazalım. Sıfır virgül beş mesela.
    else:
        if tam_sayi // 1000>0:
            if tam_sayi // 1000 == 1:
                tam_okunus.append("Bin") 
            else:
                tam_okunus.append(birler[tam_sayi // 1000])
                tam_okunus.append("Bin")
            tam_sayi %= 1000
        if tam_sayi // 100>0:
            if tam_sayi // 100 == 1:
                tam_okunus.append("Yüz")
            else:
                tam_okunus.append(birler[tam_sayi // 100])
                tam_okunus.append("Yüz")
            tam_sayi %=100
        if tam_sayi // 10>0:
            tam_okunus.append(onlar[tam_sayi // 10])
            tam_sayi %=10
        if tam_sayi > 0:
            tam_okunus.append(birler[tam_sayi])                                                   # Yerine göre bin ve yüz ekledik
    kesir_okunus = []
    if kesir_str:
        ayirici_kelime = "Virgül" if ayirici == "," else "Nokta"
        kesir_sayi = int(kesir_str.lstrip("0") or "0")                                            # lstrip("0") → baştaki sıfırlar atılır. (012 → 12) Her sayının solunda zaten hayali olarak sonsuz sıfır var o yüzden onları şutluyoruz agalar.
        parca = []

        if kesir_sayi ==0:
            parca.append("Sıfır")
        else:
            if kesir_sayi // 100>0:
                if kesir_sayi // 100 == 1:
                   parca.append("Yüz")
                else:
                   parca.append(birler[kesir_sayi // 100])
                   parca.append("Yüz")
                kesir_sayi %=100
            if kesir_sayi // 10 > 0:
                parca.append(onlar[kesir_sayi // 10])
                kesir_sayi %=10
            if kesir_sayi >0:
                parca.append(birler[kesir_sayi])
        kesir_okunus.append(ayirici_kelime + " " + " ".join(parca))                              # Kesir sayıyı tanımladık ve // taban bölme işlemine göre yerini belirledik.

    parcalar=[]                                                                                  # Parcalar listesine sırasıyla girilen veriyi atıyoruz ve okunuşu elde ediyoruz.
    if negatif:                                                             
        parcalar.append("Eksi")                                                                  # Negatif True ise başına Eksi yazdırdık ve sonrasında okunuşu sırasına göre yazdık.
    parcalar.append(" ".join(tam_okunus))     
    if kesir_okunus:
        parcalar.append(" ".join(kesir_okunus))
    okunus = " ".join([p for p in parcalar if p])                                                # Parçalar listesini öğe öğe geziyoruz ve sırasıyla varsa "eksi" yoksa basamak basamak yazıyor.
    return f"Girilen sayının okunusu: {okunus}"

print(sayi_oku("-99.19"))                                                                        #        Örnek Kullanım