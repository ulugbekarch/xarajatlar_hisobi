def menyu_korsatish():
    print("\n===Xarajatlar hisobi ===")
    print("1. Xarajat qo'shish")
    print("2. Ro'yxatni ko'rish")
    print("3. Jami summa")
    print("4. Eng katta xarajat")
    print("0. Chiqish")
def xarajat_qoshish(xarajatlar):
    print("\nXarajatlarni kiritish. To'xtatish uchun non o'rniga 'stop' yozing.")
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


def royxatni_korsatish(xarajatlar):
    if len(xarajatlar) == 0:
        print("Hozircha xarajatla yoq")
    else:
        print("\n---Xarajatlar ro'yxati---")
        raqam = 1
        for i in range(len(xarajatlar)):
            nom = xarajatlar[i]["nom"]
            summa = xarajatlar[i]["summa"]
            print(str(raqam) + ". " + nom + " - " + str(summa) + "so'm")
            raqam = raqam + 1
def xarajat_ochirish(xarajatlar):
    if len(xarajatlar) == 0:
        print("Ochiriladigan harajat yo'q")
    else:
        royxatni_korsatish(xarajatlar)
        raqam_matn = input("\nO'chirmoqchi bolgan raqamni kiriting. Bekor qilish uchun: 0")
        if not raqam_matn.isdigit()
            print("XATO raqam kiritng")
        else:
            raqam = input(raqam_matn)
            if raqam == 0:
                print("bekor qilindi")
            elif raqam > len(xarajatlar)
                print("XATO: 1 dan  "+ str(len(xarajatlar)) + " gachga raqam kiritng")
            else:
                joyi = raqam - 1
                ochirilgan = xarajatlar.pop(joyi)
                print("ochirildi")
def jami_hisoblash(xarajatlar):
    jami = 0
    for i in range(len(xarajatlar)):
        jami = jami + xarajatlar[i]["summa"]
    return  jami

def eng_katta_topish(xarajatlar):
    eng_katta_joyi = 0
    for i in range(len(xarajatlar))
        if xarajatlar[i]["summa"] > xarajatlar[eng_katta_joyi]["summa"]
            eng_katta_joyi = i
    return xarajatlar[eng_katta_joyi]

def asosiy():
    xarajatlar = []

    while True:
        menyu_korsatish()
        tanlov = input("Tanlang: ")

        if tanlov == "1":
            xarajat_qoshish(xarajatlar)
        elif tanlov == "2"
            royxatni_korsatish(xarajatlar)
        elif tanlov = "3":
            jami = jami_hisoblash(xarajatlar)
            print("\nJami: ")
        elif tanlov = "4"
            if len(xarajatlar) == 0:
            print("Xarajatlar yoq")
            else:











