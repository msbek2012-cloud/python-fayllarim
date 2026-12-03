# Do'kon cheki dasturi (funksiyalar bilan)


# --- AI yordamida yozilgan funksiyalar ---

def jami_hisobla():
    """3 ta mahsulot narxi va sonini so'rab, jami summani hisoblab qaytaradi."""
    jami_summa = 0
    for i in range(1, 4):
        print(f"\n--- Mahsulot {i} ---")
        narx = float(input(f"  Narxini kiriting (so'm): "))
        soni = int(input(f"  Sonini kiriting: "))
        mahsulot_summasi = narx * soni
        jami_summa += mahsulot_summasi
        print(f"  Mahsulot {i} summasi: {mahsulot_summasi:,.0f} so'm")
    return jami_summa


def qqs_hisobla(jami):
    """Jami summa ichidagi 12% QQS ni hisoblab qaytaradi."""
    qqs = jami * 12 / 112
    return qqs


def chek_chiqar(jami, qqs, chegirma_summasi=0, foiz=0):
    """Chek yakunini ekranga chiqaradi."""
    print("\n" + "=" * 40)
    print("           CHEK YAKUNI")
    print("=" * 40)
    print(f"  Jami summa:   {jami:,.0f} so'm")  
    print(f"  Shu jumladan QQS (12%): {qqs:,.0f} so'm")
    if chegirma_summasi > 0:
        print(f"  Chegirma ({foiz}%): -{chegirma_summasi:,.0f} so'm")
        yakuniy = jami - chegirma_summasi
        print(f"  To'lov summasi: {yakuniy:,.0f} so'm")
    print("=" * 40)
    print("    Xaridingiz uchun rahmat!")
    print("=" * 40)


# --- O'zim yozgan funksiya (AI'siz) ---

def chegirma_hisobla(jami, foiz):
    """Chegirma summasini hisoblab qaytaradi.
    jami - umumiy summa
    foiz - chegirma foizi (masalan, 10)
    """
    chegirma = jami * foiz / 100
    return chegirma


# === Asosiy dastur ===

print("=" * 40)
print("      🛒  CODIIAL DO'KONI  🛒")
print("=" * 40)

# 1. Jami summani hisoblash
jami = jami_hisobla()

# 2. QQS ni hisoblash
qqs = qqs_hisobla(jami)

# 3. Chegirmani hisoblash
foiz = float(input("\nChegirma foizini kiriting (0 = chegirmasiz): "))
chegirma = chegirma_hisobla(jami, foiz)

# 4. Chekni chiqarish
chek_chiqar(jami, qqs, chegirma, foiz)
