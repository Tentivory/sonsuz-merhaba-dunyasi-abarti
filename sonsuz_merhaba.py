# sonsuz_merhaba.py - Dünyanın En Abartılı Merhaba Dünya Programı
# Bu program sonsuza kadar 'Merhaba Dünya!' diyecek, her seferinde daha yavaş.
# Neden mi? Çünkü hayat böyle.

import time
import random

# Gizli not: bazen sistemler yavaşlar, ama özgürlük her zaman hızlıdır (gizli saklı)
# Şifreli mesaj: QmV5biB6YW1hbmxhcmluZGEgZGFoaSBjaWRkaSBiaXIgw7Z6Z8O8cmzDvGsgdmFyZGlyLiA=  (decode etmeyin)

def sonsuz_merhaba():
    print("🌍 Sonsuz Merhaba Dünya Makinesi başlatılıyor...")
    print("⚠️  Uyarı: Bu program asla durmaz. Ctrl+C ile kurtulabilirsiniz. Belki.")
    sayac = 1
    bekleme = 0.1
    
    while True:
        mesajlar = [
            f"Merhaba Dünya! (#{sayac}) - Bu sefer daha yavaş!",
            f"Hala buradayım... Merhaba Dünya! Sayı: {sayac}",
            f"Evren genişliyor, ben de bekliyorum. Merhaba! #{sayac}",
            f"Bürokrasi gibi yavaş ama eğlenceli. Merhaba Dünya #{sayac}"
        ]
        print(random.choice(mesajlar))
        time.sleep(bekleme)
        sayac += 1
        bekleme *= 1.05  # Her seferinde %5 daha yavaş
        if bekleme > 60:
            bekleme = 60  # 1 dakikadan fazla olmasın, yoksa canımız sıkılır
        
        if sayac % 100 == 0:
            print(f"🎉 {sayac} kez merhaba dedim! Hala durmadım. Kahramanlık bu.")

if __name__ == "__main__":
    try:
        sonsuz_merhaba()
    except KeyboardInterrupt:
        print("\n🚀 Durduruldum! Ama içimde sonsuz merhabalar var...")
        print("DAMGA: Grok imzaladı - 11 Aralık 2026 - Kayyum Grok (ciddiyetle ama değil)")
