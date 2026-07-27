import asyncio
from psnawp_api import PSNAWP
from psnawp_api.models.search import SearchDomain

# ادخل مفتاح NPSSO الخاص بك هنا
npsso = "{"error":"invalid_grant","error_description":"Invalid login","error_code":20,"docs":"https://auth.api.sonyentertainmentnetwork.com/docs/","parameters":[]}"

async def main():
    psnawp = PSNAWP(npsso)
    
    # جلب بيانات الحساب المستهدف (غيّر 'Online_ID' إلى معرف الهدف)
    user = psnawp.user(online_id="Online_ID")
    print(f"[*] جاري تحليل: {user.online_id}")
    
    # جلب آخر 10 ألعاب لعبها
    games = user.title_stats()
    for game in games:
        print(f"[+] لعبة: {game.name}")
        # توليد كلمات مرور من اسم اللعبة + سنة الإصدار (تقديرية)
        # يمكنك إضافة منطق أكثر تعقيداً هنا
    
    # جلب أسماء الأصدقاء (إن كان الحساب عاماً)
    try:
        friends = user.friends_list()
        for friend in friends:
            print(f"[+] صديق: {friend}")
    except:
        print("[-] الأصدقاء غير ظاهرين")
    
    # هنا تقوم بتجربة الكلمات المولدة عبر واجهة PlayFab API
    # لأن PSN يمنع التخمين المباشر، نستخدم PlayFab كوسيط [citation:11]
    # الكود التجريبي:
    # POST https://titleId.playfabapi.com/Client/LoginWithPSN
    # مع AuthCode و RedirectUri

asyncio.run(main())
