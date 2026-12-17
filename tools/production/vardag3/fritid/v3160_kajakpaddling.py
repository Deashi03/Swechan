import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.roder.1', defSv='En platt del längst bak under ett fartyg eller en båt, som man vrider för att styra.',
    defJa='{船|ふね}やボートのいちばん{後|うし}ろの{下|した}にある{平|たい}らな{部分|ぶぶん}で、これを{回|まわ}して{向|む}きを{変|か}える。')
fix('s.eu-kort.1', explanation={'sv': 'Hela namnet är det europeiska sjukförsäkringskortet. Kortet är gratis och gäller i tre år, men man behöver ändå en försäkring för resan: kortet betalar till exempel inte hemtransport.',
    'ja': '{正式|せいしき}な{名前|なまえ}は「det europeiska sjukförsäkringskortet（ヨーロッパ{健康保険|けんこうほけん}カード）」です。カードは{無料|むりょう}で3{年間|ねんかん}{有効|ゆうこう}ですが、それでも{旅行|りょこう}のための{保険|ほけん}は{必要|ひつよう}です。たとえば{帰国|きこく}のための{搬送|はんそう}{費用|ひよう}は、このカードでは{払|はら}われません。'})

reading = ('Första gången i kajak', [
 'I våras klättrade Yukis vän Kenji i Norge. Han föll och skadade foten, och de som räddade honom fick fira ner honom från berget i ett rep. Sedan fick han en hemtransport till Sverige, och försäkringen betalade allt. Därför beställer Yuki ett EU-kort och kontrollerar sin försäkring innan hon prövar något nytt i sommar.',
 'Några veckor senare är Yuki i Stockholm. Hon har anmält sig till en nybörjarkurs i kajak i skärgården. Instruktören heter Omar, och i gruppen finns sex nybörjare.',
 'Först visar Omar hur man sätter sig i sittbrunnen och spänner fast kapellet. – Kapellet håller vattnet ute, säger han. Sedan övar de balans nära bryggan. Yuki lutar sig lite åt sidan och kapsejsar nästan. Men när hon sitter stilla och lugnt glider kajaken fram.',
 'Efter lunch övar gruppen kamraträddning. Omar kapsejsar, men han gör det för att öva. En annan elev lägger sin kajak bredvid, tömmer Omars kajak på vatten och håller den stilla, medan Omar klättrar upp i sittbrunnen igen.',
 'Den sista dagen paddlar de till en ö. Kajakerna har roder, och Omar visar vägen på sjökortet. Allt de behöver har de packat i vattentäta påsar. – Planera turen så att ni kan paddla i lä om det börjar blåsa, säger Omar. Och se upp med att paddla över öppet vatten i medvind. Vågorna kan bli stora mycket snabbt.',
 ], [
 ch('q1', 'detail', 'Hur många nybörjare finns det i gruppen?', ['Sex', 'Två', 'Tio', 'En'],
    'Instruktören heter Omar, och i gruppen finns sex nybörjare.', 'グループには{初心者|しょしんしゃ}が{六人|ろくにん}います。'),
 ch('q2', 'usage', 'Vad gör kapellet?', ['Det håller vattnet ute', 'Det styr kajaken', 'Det håller fast paddeln', 'Det visar vägen'],
    'Kapellet håller vattnet ute, säger han.', 'カバーは{水|みず}が{入|はい}らないようにします。'),
 ch('q3', 'detail', 'Vad gör den andra eleven vid kamraträddningen?', ['Tömmer kajaken och håller den stilla', 'Ringer efter hjälp', 'Simmar till land', 'Tar Omars paddel'],
    'En annan elev lägger sin kajak bredvid, tömmer Omars kajak på vatten och håller den stilla …', 'もう{一人|ひとり}がカヤックの{水|みず}を{出|だ}し、{動|うご}かないように{押|お}さえます。'),
 tf('q4', 'detail', 'Yuki kapsejsar när hon övar balans.', False,
    'Men när hon sitter stilla och lugnt glider kajaken fram.', 'じっと{座|すわ}っていると、カヤックはすうっと{進|すす}みます。'),
 tf('q5', 'inference', 'Omar tycker att man ska tänka på vinden när man planerar turen.', True,
    'Planera turen så att ni kan paddla i lä om det börjar blåsa, säger Omar.', '{風|かぜ}が{吹|ふ}いたら{風|かぜ}の{当|あ}たらない{所|ところ}をこげるように{計画|けいかく}しなさいと{言|い}っています。'),
 ])
conv = ('Ni pratar om att prova kajak och att gå en kurs.',
 ['Skulle du vilja paddla kajak i en skärgård? Var?', 'Vad tror du är svårast för en nybörjare i kajak?', 'Har du gått en nybörjarkurs i något? Hur var instruktören?', 'Vad skulle du packa för en tur med kajak över natten?'])
v3(160, 'kajakpaddling', 'Kajakpaddling', 'カヤック',
   'Hur en nybörjarkurs i kajak går till: hur man sätter sig i kajaken och håller balansen, hur man hjälper någon som har kapsejsat och hur man planerar en tur efter vinden och vågorna.',
   'カヤックの{初心者講座|しょしんしゃこうざ}の{流|なが}れを{学|まな}びます。カヤックへの{座|すわ}り{方|かた}、バランスの{取|と}り{方|かた}、{転覆|てんぷく}した{人|ひと}の{助|たす}け{方|かた}、{風|かぜ}や{波|なみ}に{合|あ}わせた{計画|けいかく}の{立|た}て{方|かた}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['äventyr', 'natur', 'vatten'])
