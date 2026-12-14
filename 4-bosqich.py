def menyu_korsatish():
    print("\n===Xarajatlar hisobi ===")
    print("1. Xarajat qo'shish")
    print("2. Ro'yxatni ko'rish")
    print("3. Jami summa")
    print("4. Eng katta xarajat")
    print("5. Xarajatni ochirish")
    print("0. Chiqish")
def xarajat_qoshish(xarajatlar):
    print("\nXarajat kiritish.To'ztatish uchun nom orniga 'stop' yozing!")
    while True:
        nom = input("\nXarajat nomi: ")
        if nom == "stop":
            break
        summa_matn = input("Summa (so'm): ")
        if nom == "" or not summa_matn.isdigit():
            print("Xato:nom bosh bolmasin")
        else:
            summa = int(summa_matn)
            if summa == 0:
                print("Xato: summa nol bolishi mumkin emas")
            else:
                xarajatlar.append({"nom": nom, "summa": summa})
                print(f"Qoshildi: {nom} - {summa} so'm")
def royxatni_korsatish(xarajatlar):
    if len(xarajatlar) == 0:
        print("Hozircha xarajatlar yoq.")
    else:
        print("\n---Xarajatlar royxati---")
        for raqam, x in enumerate(xarajatlar, start = 1):
            print(f"{raqam}. {x['nom']} - {x['summa']} som")

def xarajat_ochirish(xarajatlar):
    if len(xarajatlar) == 0:
        print("Ochiradigan xarajat yoq")
    else:
        royxatni_korsatish(xarajatlar)
        raqam_matn = input("\nOchirish kerak bolgan xaraajtni raqamini kiritng(bekor qilish uchn 0 ni kiritng")

        if not raqam_matn.isdigit():
            print("raqam kiritng")
        else:
            raqam = int(raqam_matn)
            if raqam == 0:
                print("Bekor qilindi")
            elif raqam > len(xarajatlar):
                print(f"Xato: 1 dan {len(xarajatlar)} gacha bolgan raqam kiriting")
            else:
                x = xarajatlar.pop(raqam - 1)
                print(f"O'chirildi: {x['nom']} - {x['summa']} so'm")

def summalar_royxati(xarajatlar):
    summalar = []
    for x in xarajatlar:
        summalar.append(x["summa"])
    return  summalar

def jami_hisoblash(xarajatlar):
    return sum(summalar_royxati(xarajatlar))

def eng_katta_topsih(xarajatlar):
    eng_katta_summa = max(summalar_royxati(xarajatlar))
    for x in xarajatlar:
        if x["summa"] == eng_katta_summa:
            return x
def asosiy():
    xarajatlar = []
    while True:
        menyu_korsatish()
        tanlov = input("Tanlang: ")

        if tanlov == "1":
            xarajat_qoshish(xarajatlar)
        elif tanlov == "2":
            royxatni_korsatish(xarajatlar)
        elif tanlov == "3":
            print(f"\nJami: {jami_hisoblash(xarajatlar)} so'm")
        elif tanlov == "4":
            if len(xarajatlar) == 0:
                print("Xarajatlar yo'q.")
            else:
                x = eng_katta_topsih(xarajatlar)
                print(f"\nEng katta: {x['nom']} - {x['summa']} so'm")
        elif tanlov == "5":
            xarajat_ochirish(xarajatlar)
        elif tanlov == "0":
            print("Xayr!")
            break
        else:
            print("notogri tanlov")
asosiy()