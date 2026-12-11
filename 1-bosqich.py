nomlar = []
summalar = []

while True:
    print("\n===Xarajatlar hisobi ===")
    print("1. Xarajat qo'shish")
    print("2. Ro'yxatni ko'rish")
    print("3. Jami summa")
    print("4. Eng katta xarajat")
    print("0. Chiqish")

    tanlov = input("Tanalng: ")

    if tanlov == "1":
        nom = input("Xarajat nomi: ")
        summa_matn = input("Summa (so'm): ")
        if nom == " " or not summa_matn.isdigit():
            print("Xato: nom bosh bolishi mumkin emas summa esa faqat raqam bolsin!")
        else:
            summa = int(summa_matn)
            if summa == 0:
                print("XAto: summa 0 bolsihi mumkin emas")
            else:
                nomlar.append(nom)
                summalar.append(summa)
                print("Qoshildi!")
    elif tanlov == "2":
        if len(nomlar) == 0:
            print("hozircha harajatlar yoq.")
        else:
            print("\n---Xarajatlar royxati---")
            raqam = 1
            for i in range(len(nomlar)):
                print(str(raqam) + ". " + nomlar[i] + " - " + str(summalar[i]) + "so'm")
                raqam = raqam + 1

    elif tanlov == "3":
        jami = 0
        for i in range(len(summalar)):
            jami = jami + summalar[i]
        print("\nJami: " + str(jami) + "so'm")

    elif tanlov == "4":
        if len(nomlar) == 0:
            print("Xarajatlar yoq")
        else:
            eng_katta = 0
            for i in range(len(summalar)):
                if summalar[i] > summalar[eng_katta]:
                    eng_katta = i
            print("\nEng katta: " + nomlar[eng_katta] + " - " + str(summalar[eng_katta]) + " so'm")

    elif tanlov == "0":
        print("xayr!")
        break
    else:
        print("notogri tanlov 0 dan 4 gaca kiritng")



