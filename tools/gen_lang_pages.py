# 多言語ページ（en / zh-hans / zh-hant / ko）を同じ構成で書き出す（2026-11-30）
import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
SITE = sys.argv[1]
BASE = "https://koimari-cake.com/"
LANGS = [("ja", "index.html", "日本語"), ("en", "en.html", "English"), ("zh-Hans", "zh-hans.html", "简体中文"), ("zh-Hant", "zh-hant.html", "繁體中文"), ("ko", "ko.html", "한국어")]
MAP = "https://www.google.com/maps/search/?api=1&query=%E3%82%B1%E3%83%BC%E3%82%AD%E5%B1%8B%E3%81%95%E3%82%93%20%E3%81%93%E3%81%84%E3%81%BE%E3%82%8A%20%E5%9F%8E%E6%9D%B1%E5%BA%97&query_place_id=ChIJdwBJMRnhAGAR9QxUcvCslss"
ADDR_JA = "〒536-0007<br>大阪府大阪市城東区成育2丁目13-15<br>アイビーマンション 1階<br>ケーキ屋さん こいまり 城東店"

T = {
"en": dict(locale="en_US", name="Koimari Cake Shop, Joto",
 title="Koimari Cake Shop Joto | Birthday Cakes, Christmas Cakes &amp; Gifts in Joto-ku, Osaka",
 desc="A handmade cake shop in Joto-ku, Osaka, near Noe and Sekime stations. Fruit-rich cakes, cut cakes, roll cakes and baked sweets for birthdays, Christmas and gifts. Just point to what you like. Cards and Alipay accepted.",
 lead="Cake Shop in Osaka", h1="Koimari — a handmade cake shop in Joto-ku, Osaka",
 intro="A neighborhood cake shop in Joto Ward, Osaka. We bake fruit-rich cakes and sweets by hand, one at a time.",
 s=[
  ("Buy in store — just point", "<p>Choose from the cakes and baked sweets in the showcase: cut cakes, roll cakes, baked sweets and gift boxes. You can simply point to what you like — no Japanese needed. The selection changes from day to day.</p>"),
  ("Birthday cakes", "<p>For a small birthday celebration, a few cut cakes from the showcase are a lovely choice. Whole decorated cakes with a name plate are made to order, and orders are taken in Japanese only, so for visitors we recommend choosing from the showcase.</p>"),
  ("Christmas cakes", "<p>In December we make Christmas cakes by reservation (reservations in Japanese only). Our baked sweets also make a nice Christmas gift.</p>"),
  ("Gifts &amp; souvenirs", "<p>Our baked sweets keep for about 5 days to 2 weeks depending on the item, so they travel well as souvenirs. Gift wrapping is available, and a shopping bag is included free of charge.</p>"),
  ("Good to know", "<ul class=\"list\"><li>Please eat cakes on the day of purchase and keep them refrigerated.</li><li>We cannot accommodate egg or dairy allergies.</li><li>Some items use a little alcohol for flavor; it is baked off in the oven.</li><li>All prices include tax.</li></ul>"),
  ("Payment", "<p>Cash, credit cards (VISA, Mastercard, JCB, AMEX), PayPay, Rakuten Pay and Alipay.</p>"),
 ],
 hours_h="Hours &amp; access",
 hours=[("Open","Tue–Sat 10:00–20:00 (including national holidays)<br>Sun &amp; Monday holidays 10:00–19:00"),("Closed","Mondays (when Monday is a national holiday, we are closed the next weekday)"),("Address","2-13-15 Seiiku, Joto-ku, Osaka 536-0007 (1F)"),("Stations","Noe Station (Keihan Main Line), 6–7 min walk<br>Sekime-Seiiku Station (Osaka Metro Imazatosuji Line)<br>Sekime Station (Keihan) / JR-Noe Station / Gamo-Yonchome Station"),("Landmark","At the same intersection as LIFE supermarket and KOHNAN (Sekime)")],
 cal="Please check our <a href=\"calendar.html\">business calendar</a> (Japanese) for irregular closing days.",
 taxi="Show this to your taxi driver:", mapbtn="Open in Google Maps", tel="Phone (Japanese only)",
 links_h="Photos of our cakes", links=[("gallery.html","Gallery (photos)"),("christmas.html","Christmas cakes (Japanese)")]),
"zh-Hans": dict(locale="zh_CN", name="Koimari 蛋糕店 城东店",
 title="Koimari 蛋糕店 城东店｜大阪城东区的生日蛋糕・圣诞蛋糕・伴手礼",
 desc="位于大阪市城东区（关目・野江附近）的手工蛋糕店。水果丰富的蛋糕、切块蛋糕、蛋糕卷和烘焙点心，适合生日、圣诞节和伴手礼。用手指点选即可购买。可使用信用卡和支付宝。",
 lead="Cake Shop in Osaka", h1="Koimari — 大阪城东区的手工蛋糕店",
 intro="大阪市城东区的街坊蛋糕店。我们使用大量水果，一个一个用心手工制作蛋糕和点心。",
 s=[
  ("在店内购买——用手指点选即可", "<p>请从橱窗中挑选切块蛋糕、蛋糕卷、烘焙点心和礼盒。不会日语也没关系，用手指点选您喜欢的商品即可。每天的商品会有所不同。</p>"),
  ("生日蛋糕", "<p>小型的生日庆祝，推荐从橱窗挑选几块切块蛋糕。带名字牌的整个装饰蛋糕需要预订，且只能用日语预订，因此我们建议游客从橱窗中挑选。</p>"),
  ("圣诞蛋糕", "<p>每年12月，我们接受圣诞蛋糕的预订（仅限日语预订）。烘焙点心也很适合作为圣诞礼物。</p>"),
  ("礼物・伴手礼", "<p>烘焙点心根据商品不同，可保存约5天至2周，适合作为伴手礼带回。可提供礼品包装，并免费附赠手提袋。</p>"),
  ("购买前请注意", "<ul class=\"list\"><li>蛋糕请于购买当天食用，并冷藏保存。</li><li>无法对应鸡蛋、乳制品过敏。</li><li>部分商品使用少量酒提味，烘烤时酒精已挥发。</li><li>所有价格均含税。</li></ul>"),
  ("付款方式", "<p>现金、信用卡（VISA・Mastercard・JCB・AMEX）、PayPay、乐天Pay、支付宝（Alipay）。</p>"),
 ],
 hours_h="营业时间・交通",
 hours=[("营业时间","周二至周六 10:00–20:00（含节假日）<br>周日・周一节假日 10:00–19:00"),("定休日","周一（周一为节假日时，改为次日平日休息）"),("地址","大阪府大阪市城东区成育2丁目13-15 1楼"),("车站","京阪本线「野江站」步行6〜7分钟<br>大阪地铁今里筋线「关目成育站」<br>京阪「关目站」／JR「JR野江站」／「蒲生四丁目站」"),("地标","与超市LIFE（ライフ）关目店、家居中心KOHNAN（コーナン）关目店位于同一路口")],
 cal="不定期休息日请查看<a href=\"calendar.html\">营业日历</a>（日语）。",
 taxi="请将以下地址出示给出租车司机：", mapbtn="在 Google 地图中打开", tel="电话（仅限日语）",
 links_h="蛋糕照片", links=[("gallery.html","照片画廊"),("christmas.html","圣诞蛋糕（日语）")]),
"zh-Hant": dict(locale="zh_TW", name="Koimari 蛋糕店 城東店",
 title="Koimari 蛋糕店 城東店｜大阪城東區的生日蛋糕・聖誕蛋糕・伴手禮",
 desc="位於大阪市城東區（關目・野江附近）的手工蛋糕店。水果豐富的蛋糕、切片蛋糕、蛋糕捲和烘焙點心，適合生日、聖誕節和伴手禮。用手指點選即可購買。可使用信用卡和支付寶。",
 lead="Cake Shop in Osaka", h1="Koimari — 大阪城東區的手工蛋糕店",
 intro="大阪市城東區的街坊蛋糕店。我們使用大量水果，一個一個用心手工製作蛋糕和點心。",
 s=[
  ("在店內購買——用手指點選即可", "<p>請從櫥窗中挑選切片蛋糕、蛋糕捲、烘焙點心和禮盒。不會日語也沒關係，用手指點選您喜歡的商品即可。每天的商品會有所不同。</p>"),
  ("生日蛋糕", "<p>小型的生日慶祝，推薦從櫥窗挑選幾塊切片蛋糕。附名字牌的整個裝飾蛋糕需要預訂，且只能用日語預訂，因此我們建議旅客從櫥窗中挑選。</p>"),
  ("聖誕蛋糕", "<p>每年12月，我們接受聖誕蛋糕的預訂（僅限日語預訂）。烘焙點心也很適合作為聖誕禮物。</p>"),
  ("禮物・伴手禮", "<p>烘焙點心依商品不同，可保存約5天至2週，適合作為伴手禮帶回。可提供禮品包裝，並免費附贈手提袋。</p>"),
  ("購買前請注意", "<ul class=\"list\"><li>蛋糕請於購買當天食用，並冷藏保存。</li><li>無法對應雞蛋、乳製品過敏。</li><li>部分商品使用少量酒提味，烘烤時酒精已揮發。</li><li>所有價格均含稅。</li></ul>"),
  ("付款方式", "<p>現金、信用卡（VISA・Mastercard・JCB・AMEX）、PayPay、樂天Pay、支付寶（Alipay）。</p>"),
 ],
 hours_h="營業時間・交通",
 hours=[("營業時間","週二至週六 10:00–20:00（含國定假日）<br>週日・週一國定假日 10:00–19:00"),("公休日","週一（週一為國定假日時，改為隔天平日公休）"),("地址","大阪府大阪市城東區成育2丁目13-15 1樓"),("車站","京阪本線「野江站」步行6〜7分鐘<br>大阪地下鐵今里筋線「關目成育站」<br>京阪「關目站」／JR「JR野江站」／「蒲生四丁目站」"),("地標","與超市LIFE（ライフ）關目店、居家用品店KOHNAN（コーナン）關目店位於同一路口")],
 cal="不定期公休日請查看<a href=\"calendar.html\">營業日曆</a>（日語）。",
 taxi="請將以下地址出示給計程車司機：", mapbtn="在 Google 地圖中開啟", tel="電話（僅限日語）",
 links_h="蛋糕照片", links=[("gallery.html","照片藝廊"),("christmas.html","聖誕蛋糕（日語）")]),
"ko": dict(locale="ko_KR", name="케이크 가게 코이마리 조토점",
 title="케이크 가게 코이마리 조토점｜오사카 조토구의 생일 케이크・크리스마스 케이크・선물",
 desc="오사카시 조토구(세키메・노에 근처)의 수제 케이크 가게. 과일을 듬뿍 사용한 케이크, 조각 케이크, 롤케이크, 구운 과자를 생일・크리스마스・선물용으로. 손가락으로 가리키기만 하면 구매할 수 있습니다. 신용카드・알리페이 사용 가능.",
 lead="Cake Shop in Osaka", h1="코이마리 — 오사카 조토구의 수제 케이크 가게",
 intro="오사카시 조토구의 동네 케이크 가게입니다. 과일을 듬뿍 사용해 케이크와 과자를 하나하나 정성껏 손으로 만듭니다.",
 s=[
  ("매장에서 구매 — 가리키기만 하세요", "<p>쇼케이스에서 조각 케이크, 롤케이크, 구운 과자, 선물 세트를 골라 주세요. 일본어를 몰라도 괜찮습니다. 원하시는 상품을 손가락으로 가리켜 주시면 됩니다. 상품 구성은 날마다 달라집니다.</p>"),
  ("생일 케이크", "<p>소박한 생일 축하에는 쇼케이스의 조각 케이크 몇 개를 추천합니다. 이름 플레이트가 들어간 홀 케이크는 예약 제작이며 예약은 일본어로만 받고 있어, 여행 중인 분께는 쇼케이스에서 고르시는 것을 추천합니다.</p>"),
  ("크리스마스 케이크", "<p>12월에는 크리스마스 케이크를 예약으로 만들고 있습니다(예약은 일본어만 가능). 구운 과자는 크리스마스 선물로도 좋습니다.</p>"),
  ("선물・기념품", "<p>구운 과자는 상품에 따라 약 5일~2주 정도 보관할 수 있어 기념품으로 가져가시기 좋습니다. 선물 포장이 가능하며, 쇼핑백은 무료로 드립니다.</p>"),
  ("알아 두세요", "<ul class=\"list\"><li>케이크는 구매 당일에 드시고 냉장 보관해 주세요.</li><li>달걀・유제품 알레르기에는 대응할 수 없습니다.</li><li>일부 상품에는 풍미를 위해 소량의 술을 사용하며, 오븐에서 구울 때 알코올은 날아갑니다.</li><li>모든 가격은 세금 포함입니다.</li></ul>"),
  ("결제 방법", "<p>현금, 신용카드(VISA・Mastercard・JCB・AMEX), PayPay, 라쿠텐페이, 알리페이(Alipay).</p>"),
 ],
 hours_h="영업시간・오시는 길",
 hours=[("영업시간","화~토 10:00–20:00 (공휴일 포함)<br>일요일・월요일 공휴일 10:00–19:00"),("정기휴일","월요일 (월요일이 공휴일인 경우 다음 평일 휴무)"),("주소","오사카부 오사카시 조토구 세이이쿠 2-13-15 1층"),("가까운 역","게이한 본선 '노에역'(野江駅) 도보 6~7분<br>오사카 메트로 이마자토스지선 '세키메세이이쿠역'(関目成育駅)<br>게이한 '세키메역'(関目駅) / JR '노에역'(JR野江駅) / '가모욘초메역'(蒲生四丁目駅)"),("표지","슈퍼마켓 LIFE(ライフ) 세키메점, 홈센터 KOHNAN(コーナン) 세키메점과 같은 교차로")],
 cal="비정기 휴무일은 <a href=\"calendar.html\">영업 캘린더</a>(일본어)에서 확인해 주세요.",
 taxi="택시 기사님께 이 주소를 보여 주세요:", mapbtn="Google 지도에서 열기", tel="전화 (일본어만 가능)",
 links_h="케이크 사진", links=[("gallery.html","갤러리(사진)"),("christmas.html","크리스마스 케이크(일본어)")]),
}

def alternates():
    s = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{"" if f=="index.html" else f}">\n' for l, f, _ in LANGS)
    return s + f'<link rel="alternate" hreflang="x-default" href="{BASE}en.html">\n'

def page(lang, file):
    t = T[lang]
    nav = " ".join((f'<a href="{f}" hreflang="{l}" lang="{l}" aria-current="page">{n}</a>' if l == lang else f'<a href="{f}" hreflang="{l}" lang="{l}">{n}</a>') for l, f, n in LANGS)
    ld = {"@context": "https://schema.org", "@type": "Bakery", "name": t["name"], "alternateName": ["ケーキ屋さん こいまり 城東店", "Koimari"],
          "url": BASE + file, "image": BASE + "ogp.jpg", "telephone": "+81-70-9158-0641", "inLanguage": lang,
          "address": {"@type": "PostalAddress", "streetAddress": "成育2丁目13-15 アイビーマンション 1階", "addressLocality": "大阪市城東区", "addressRegion": "大阪府", "postalCode": "536-0007", "addressCountry": "JP"},
          "geo": {"@type": "GeoCoordinates", "latitude": "34.6913", "longitude": "135.5448"},
          "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "10:00", "closes": "20:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Sunday"], "opens": "10:00", "closes": "19:00"}],
          "paymentAccepted": "Cash, Credit Card, PayPay, Rakuten Pay, Alipay", "currenciesAccepted": "JPY", "priceRange": "¥¥",
          "sameAs": ["https://www.instagram.com/_koimari_/"]}
    secs = "\n".join(f"  <h2>{h}</h2>\n  {b}" for h, b in t["s"])
    rows = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in t["hours"])
    links = "".join(f'<a href="{h}">{n}</a>' for h, n in t["links"])
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','GTM-MB2XHF6J');</script>
<!-- End Google Tag Manager -->
<script src="error-tracker.js"></script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<!-- 外国語のご案内ページ（2026-11-30 オーナー指示）。海外のお客様は「店頭で当日購入」のみご案内（予約は日本語のみ）。
     作り直すときは tools/gen_lang_pages.py と同じ構成で4言語をそろえる -->
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="{BASE}{file}">
{alternates()}<meta property="og:type" content="website">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:site_name" content="Koimari">
<meta property="og:image" content="{BASE}ogp.jpg">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600;700&family=Noto+Sans+JP:wght@400;500;600;700&family=Cormorant+Garamond:ital,wght@0,500;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="seo-pages.css">
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MB2XHF6J" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<header class="header">
  <div class="header__inner">
    <a href="{file}" class="header__logo"><img src="icons/icon-192.png" alt="Koimari" class="header__logo-mark"><span class="header__logo-text"><span class="header__logo-en">KOIMARI</span><span class="header__logo-jp">{t["name"]}</span></span></a>
  </div>
</header>
<nav class="lang-nav" aria-label="Language">{nav}</nav>
<main>
  <span class="lead-en">{t["lead"]}</span>
  <h1>{t["h1"]}</h1>
  <p class="intro">{t["intro"]}</p>
{secs}
  <h2>{t["hours_h"]}</h2>
  <table class="tbl">{rows}</table>
  <p class="note">{t["cal"]}</p>
  <div class="box">
    <p class="note">{t["taxi"]}</p>
    <p class="addr-ja" lang="ja">{ADDR_JA}</p>
  </div>
  <div class="cta">
    <a class="btn btn--sub" href="{MAP}" target="_blank" rel="noopener">{t["mapbtn"]}</a>
    <a class="btn btn--tel" href="tel:07091580641">{t["tel"]}: 070-9158-0641</a>
  </div>
  <h2>{t["links_h"]}</h2>
  <div class="links">{links}</div>
</main>
<footer class="footer">
  <div class="footer__mark">こ い ま り</div>
  © 2026 Koimari. All Rights Reserved.
</footer>
<script src="credit.js"></script>
</body>
</html>
'''

for lang, file, _ in LANGS[1:]:
    with open(os.path.join(SITE, file), "w", encoding="utf-8", newline="\n") as f:
        f.write(page(lang, file))
    print("wrote", file)
print("ALT\n" + alternates())
