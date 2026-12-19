#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Felsefi Miyav Üreteci
Bir kedi kadar derin, bir insan kadar karışık.
"""

import random
import time

miyavlar = [
    "Miyav... varolmak, miyavlamaktır.",
    "Bu mama kasesi boş. Hayat da boş. Miyav.",
    "Pencereye bakıyorum. Dışarıda hiçbir şey yok. İçeride de. Miyav.",
    "Uyuyorum. Uyanıyorum. Yine uyuyorum. Döngü tamamlandı. Miyav.",
    "İnsanlar neden bu kadar yürüyor? Oturmak daha felsefi. Miyav.",
    "Kuyruğumun ucunu kovaladım. Sonsuza ulaştım. Sonra sıkıldım. Miyav.",
    "Bu kod çalışıyor. Ama neden? Miyav.",
    "Gizli mesaj: Kediler iktidara geçse her şey daha iyi olurdu. Ama onlar zaten iktidarda. Miyav.",
    "Zaman bir illüzyon. Öğle uykusu gerçek. Miyav.",
    "Sen bu satırı okurken ben zaten uyuyorum. Miyav."
]

def felsefi_miyav():
    print("\n" + "="*40)
    print("  FELSEFİ MİYAV ÜRETECİ v1.0")
    print("="*40)
    time.sleep(0.5)
    secilen = random.choice(miyavlar)
    print(f"\n{secilen}\n")
    print("Bu miyav, evrenin %0.0001'ini açıkladı.")
    print("Daha fazlası için tekrar çalıştır. Ya da çalıştırma. Miyav.")

if __name__ == "__main__":
    felsefi_miyav()

# Gizli not: Bu yorum satırı, aslında "özgürlük" kelimesinin miyavca karşılığıdır. Bulamazsın.
