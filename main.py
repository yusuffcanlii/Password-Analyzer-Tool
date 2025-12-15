import re 

def check_password_strength(password):
    score = 0
    feedback = []
    
    
    if len(password) >= 8:
        score += 20
        feedback.append("✅ Uzunluk yeterli.")
    else:
        feedback.append("❌ Şifre çok kısa (En az 8 karakter olmalı).")

    
    if re.search(r"\d", password):
        score += 20
        feedback.append("✅ Rakam içeriyor.")
    else:
        feedback.append("❌ Hiç rakam yok.")

    
    if re.search(r"[A-Z]", password):
        score += 20
        feedback.append("✅ Büyük harf içeriyor.")
    else:
        feedback.append("❌ Büyük harf eksik.")

    
    if re.search(r"[a-z]", password):
        score += 20
        feedback.append("✅ Küçük harf içeriyor.")
    else:
        feedback.append("❌ Küçük harf eksik.")

    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
        feedback.append("✅ Özel karakter içeriyor.")
    else:
        feedback.append("❌ Özel karakter eksik (Guvenlik icin sart).")

    return score, feedback


if __name__ == "__main__":
    print("=== SIBER GUVENLIK: SIFRE ANALIZ ARACI ===")
    print("Cikis icin 'q' tusuna basin.\n")

    while True:
        user_pass = input("Analiz edilecek sifreyi girin: ")
        
        if user_pass.lower() == 'q':
            print("Guvenli gunler dileriz! 👋")
            break

        print("-" * 30)
        puan, yorumlar = check_password_strength(user_pass)

        
        for yorum in yorumlar:
            print(yorum)
        
        print("-" * 30)
        print(f"🔒 GUVENLIK PUANI: {puan} / 100")

        if puan == 100:
            print("SONUC: 🛡️ MUKEMMEL (Kirilmasi Cok Zor)")
        elif puan >= 60:
            print("SONUC: ⚠️ ORTA (Gelistirilebilir)")
        else:
            print("SONUC: ⛔ ZAYIF (Hemen Degistir!)")
        print("\n")