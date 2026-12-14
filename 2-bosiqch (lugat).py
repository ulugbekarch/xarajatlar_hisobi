xarajatlar = []
while True:
    print("\n===Xarajatlar hisobi ===")
    print("1. Xarajat qo'shish")
    print("2. Ro'yxatni ko'rish")
    print("3. Jami summa")
    print("4. Eng katta xarajat")
    print("0. Chiqish")

    tanlov = input("Tanlang: ")

    if tanlov == "1":
        while True:
            nom = input("Xarajat nomi: ")
            if nom == "stop":
                break
            summa_matn = input("Summa: ")
            if nom == "" or not summa_matn.isdigit():
                print("Xato: nom bosh bolmasin, summa esa faqat raqam bolsin!")
            else:
                summa = int(summa_matn)
                if summa == 0:
                    print("Xato: summa 0 bo'lishi mumkin emas!")
                else:
                    xarajat = {"nom": nom, "summa": summa}
                    xarajatlar.append(xarajat)
                    print("Qo'shildi!")




    elif tanlov == "2":
        if len(xarajatlar) == 0:
            print("Hozricha xarajatlar yo'q")
        else:
            print("\n--- Xarajatlar ro'yxati---")
            raqam = 1
            for i in range (len(xarajatlar))
                nom = xarajatlar[i]["nom"]
                summa = xarajatlar[i]["summa"]
                print(str(raqam) + ". " + nom + " - " + str(summa) + "so'm")
                raqam = raqam + 1
    elif tanlov == "3":
        jami = 0
        for i in range(len(xarajatlar)):
            jami = jami + xarajatlar[i]["summa"]
        print("\nJami: " + str(jami) + "so'm")
    elif tanlov == "4":
        if len(Xarajatlar) == 0:
            print("Xarajatlar yo'q.")
        else:
            eng_katta_joyi = 0
            for i in range(len(xarajatlar)):
                if xarajatlar[i]["summa"] > xarajatlar[eng_katta_joyi]["summa"]:
                    eng_katta_joyi = i
            eng_katta = xarajatlar[eng_katta_joyi]
            print("\nEng katta: " + eng_katta["nom"] + "-" + str(eng_katta["summa"]) + "so'm")
    elif tanlov == "0":
        print("Xayr!")
        break
    else:
        print("Notogri tanlov! 0 dan 4 gacha son kiritng.")
