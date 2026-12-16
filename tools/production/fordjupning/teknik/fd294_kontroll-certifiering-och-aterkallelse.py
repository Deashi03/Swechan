import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från produktionslinje till kund', [
 'I en modern fabrik rör sig tusentals produkter varje dag längs en produktionslinje. Det är omöjligt att få alla helt felfria. Därför har varje seriöst företag en kvalitetskontroll, där man mäter, testar eller tittar på varorna innan de lämnar fabriken.',
 'På vissa platser längs linjen står personer som inspekterar delarna noga. I dag tar kameror och mätinstrument ofta över en stor del av arbetet. Om en del är defekt tas den bort från linjen. Ibland kan den lagas, men ofta måste man kassera den.',
 'Det är ändå dyrt att hitta felen först i slutet. Därför arbetar företagen också med kvalitetssäkring. Det betyder att man har tydliga rutiner, checklistor och utbildning i varje steg, så att felen inte uppstår från början.',
 'Många kunder vill se bevis på att ett företag arbetar på rätt sätt. Då kan företaget ansöka om en certifiering. En oberoende organisation granskar hur man arbetar och visar att företaget följer en internationell standard för kvalitet.',
 'Även med bra rutiner kan något gå fel. Om en farlig defekt upptäcks efter att varorna har sålts, måste företaget återkalla dem. Då är spårbarhet avgörande. Varje vara har ett nummer som visar när och var den tillverkades. Tack vare det behöver företaget bara återkalla ett visst parti, inte alla varor av samma modell.'],
 [ch('q1', 'detail', 'Vad händer ofta med en defekt del?', ['Den kasseras', 'Den skickas till kunden', 'Den får en certifiering', 'Den blir felfri av sig själv'],
     'Ibland kan den lagas, men ofta måste man kassera den.', '{修理|しゅうり}できることもありますが、{廃棄|はいき}しなければならないことも{多|おお}いです。'),
  tf('q2', 'detail', 'I dag gör kameror och mätinstrument en stor del av kontrollen.', True,
     'I dag tar kameror och mätinstrument ofta över en stor del av arbetet.', '{今|いま}では、カメラや{計測器|けいそくき}が{作業|さぎょう}の{多|おお}くを{担|にな}うことがよくあります。'),
  ch('q3', 'usage', 'Vilket ord beskriver arbetet med att förebygga fel i varje steg?', ['Kvalitetssäkring', 'Kvalitetskontroll', 'Spårbarhet', 'Certifiering'],
     'Därför arbetar företagen också med kvalitetssäkring.', 'そのため、{企業|きぎょう}は{品質|ひんしつ}{保証|ほしょう}にも{取|と}り{組|く}んでいます。'),
  ch('q4', 'inference', 'Varför är spårbarhet bra när en vara måste återkallas?', ['Man kan återkalla bara de varor som har felet', 'Varorna blir felfria', 'Företaget slipper kvalitetskontroll', 'Kunderna får en certifiering'],
     'Tack vare det behöver företaget bara återkalla ett visst parti, inte alla varor av samma modell.', 'そのおかげで、{同|おな}じモデルのすべての{商品|しょうひん}ではなく、{特定|とくてい}のロットだけを{回収|かいしゅう}すればよいのです。'),
  tf('q5', 'inference', 'Enligt texten är det billigast att hitta felen i slutet av produktionen.', False,
     'Det är ändå dyrt att hitta felen först i slutet.', 'それでも、{最後|さいご}になって{初|はじ}めて{欠陥|けっかん}を{見|み}つけるのは{費用|ひよう}がかかります。')])
conv = ('Ni pratar om kvalitet på varor ni har köpt.',
 ['Har du någon gång köpt en defekt vara? Vad gjorde du då?', 'Har en vara som du äger blivit återkallad?',
  'Litar du mer på ett företag som har en certifiering?', 'Vilka varor tycker du är viktigast att inspektera noga?'])
fd(294, 'kontroll-certifiering-och-aterkallelse', 'Kontroll, certifiering och återkallelse', '{検査|けんさ}、{認証|にんしょう}、リコール',
   'Lär dig tala om hur företag hittar och förebygger fel och vad som händer när en farlig vara redan har sålts.',
   '{企業|きぎょう}が{欠陥|けっかん}をどう{見|み}つけ、どう{防|ふせ}ぐか、そして{危険|きけん}な{商品|しょうひん}がすでに{売|う}られたときに{何|なに}が{起|お}こるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['teknik', 'industri'])
