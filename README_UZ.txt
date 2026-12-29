KRAVATPRO — RENDER UCHUN TAYYORLASH

LOCAL (PYDROID):
1. pip install -r requirements.txt
2. run_web.py faylini ishga tushiring.
3. Brauzerda http://127.0.0.1:8000 ni oching.

RENDER:
1. GitHub repositoriyga ushbu papkadagi fayllarni yuklang.
2. Render’da Web Service yarating va repozitoriyni ulang.
3. Build Command: pip install -r requirements.txt
4. Start Command: gunicorn app:app
5. Environment Variables qo‘shing: SECRET_KEY (uzun tasodifiy maxfiy qiymat), ADMIN_PASSWORD (kuchli admin paroli), BOT_TOKEN (Telegram bot tokeni), BASE_URL (saytning https manzili).
6. Deploy tugagach, /admin/login orqali admin panelga kiring.

MUHIM:
- BOT_TOKENni kodga yozmang va GitHub’ga yuklamang. Render Environment Variables’da saqlang.
- Hozirgi versiya SQLite ishlatadi. Render’ning oddiy diskida ma’lumotlar qayta deploy/restartda yo‘qolishi mumkin. Doimiy haqiqiy savdo uchun PostgreSQL yoki persistent disk ulash va zaxira nusxa sozlash shart.
- To‘lov provayderi hali ulanmagan. Sayt buyurtma va 50% avans summasini qayd qiladi, ammo pulni avtomatik qabul qilmaydi.
- Telegram Mini App tugmasi uchun BASE_URL HTTPS bo‘lishi kerak.
- Admin panel login bilan himoyalangan, lekin ommaviy ishga tushirishdan oldin CSRF himoyasi, rate limit va to‘liq buyurtma boshqaruvi ham qo‘shilishi tavsiya etiladi.
