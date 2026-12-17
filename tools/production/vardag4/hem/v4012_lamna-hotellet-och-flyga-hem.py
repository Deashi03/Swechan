import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.reservera-ett-belopp.1',
    defSv='När hotellet låser en summa pengar på ens kort tills man lämnar hotellet.',
    defJa='ホテルを{出|で}るまで、ホテルがカードの{一定|いってい}{金額|きんがく}を{押|お}さえておくこと。',
    examples=[{'sv': 'Hotellet reserverar ett belopp på 1 000 kronor på kortet.', 'ja': 'ホテルはカードに1000クローナの{与信|よしん}{枠|わく}を{確保|かくほ}します。'},
              {'sv': 'Beloppet reserveras tills du lämnar hotellet.', 'ja': 'その{金額|きんがく}は、ホテルを{出|で}るまで{確保|かくほ}されます。'}],
    explanation={'sv': 'När man kommer till hotellet ber många hotell om ens kort och reserverar ett belopp. Det betyder att pengarna inte dras, men att man inte kan använda dem en tid. Om man har använt minibaren eller förstört något, tar hotellet betalt därifrån. Annars kan man använda pengarna igen efter några dagar.',
                 'ja': 'ホテルに{着|つ}くと、{多|おお}くのホテルがカードを{求|もと}め、{一定|いってい}の{金額|きんがく}を{押|お}さえます。お{金|かね}は{引|ひ}き{落|お}とされませんが、しばらくの{間|あいだ}{使|つか}えなくなります。ミニバーを{使|つか}ったり{何|なに}かを{壊|こわ}したりした{場合|ばあい}は、そこから{支払|しはら}われます。そうでなければ、{数日後|すうじつご}にまた{使|つか}えるようになります。'})
fix('s.handstickad.1',
    examples=[{'sv': 'Jag fick en handstickad tröja av mormor.', 'ja': 'おばあちゃんから{手編|てあ}みのセーターをもらいました。'},
              {'sv': 'De här tröjorna är handstickade av farmor.', 'ja': 'これらのセーターは{祖母|そぼ}の{手編|てあ}みです。'}])
reading = ('Hem till Tokyo', [
 'Det är Yukis och Kenjis sista morgon i Stockholm. De har bott på ett litet hotell i Gamla stan i fem dagar. Klockan elva måste de lämna rummet, så de packar väskorna efter frukosten.',
 'I receptionen ska de lämna nyckeln och betala. Yuki läser hotellnotan noga. – Vi valde ju att betala i förväg, säger hon. – Det stämmer, svarar kvinnan i receptionen. Här står bara kaffet från minibaren. Hon förklarar också att hotellet brukar reservera ett belopp på kortet när gästerna kommer. Om några dagar kan Kenji använda de pengarna igen.',
 'På Arlanda går de till säkerhetskontrollen. Först måste de tömma fickorna. Yuki lägger mobilen och nycklarna i en låda. Men när Kenji går igenom larmar det. Han har glömt ett bälte med en stor metalldel.',
 'I Yukis handbagage hittar personalen en liten flaska vatten. På listan över förbjudna föremål står det att man inte får ha mycket vätska i handbagaget, så hon får slänga flaskan.',
 'Sedan sätter de sig och dricker kaffe. Plötsligt hör de i högtalaren: – Sista utrop för flyget till Tokyo! De springer till gaten. I planet tar Yuki fram en handstickad tröja som hon köpte i en liten affär. – Det här är min bästa sak från Sverige, säger hon.'],
 [tf('q1', 'detail', 'Yuki och Kenji har inte betalat för rummet än när de ska gå.', False,
     '– Vi valde ju att betala i förväg, säger hon.', '{部屋代|へやだい}はもう{前払|まえばら}いしてあります。{払|はら}うのはミニバーのコーヒーだけです。'),
  ch('q2', 'usage', 'Vad betyder det att hotellet reserverar ett belopp på kortet?', ['Pengarna låses en tid men dras inte.', 'Pengarna dras direkt från kontot.', 'Hotellet ger pengar till gästen.', 'Gästen får rummet gratis.'],
     'Om några dagar kan Kenji använda de pengarna igen.', 'お{金|かね}は{引|ひ}き{落|お}とされず、しばらく{使|つか}えないだけです。{数日後|すうじつご}にまた{使|つか}えます。'),
  ch('q3', 'detail', 'Varför larmar det när Kenji går igenom?', ['Han har ett bälte med en stor metalldel.', 'Han har vatten i väskan.', 'Han har nycklarna i fickan.', 'Han har mobilen i handen.'],
     'Han har glömt ett bälte med en stor metalldel.', '{金属|きんぞく}の{大|おお}きな{部分|ぶぶん}があるベルトを{外|はず}し{忘|わす}れたからです。'),
  tf('q4', 'inference', 'Yuki får inte ta med flaskan vatten genom kontrollen.', True,
     'På listan över förbjudna föremål står det att man inte får ha mycket vätska i handbagaget, så hon får slänga flaskan.', '{多|おお}くの{液体|えきたい}は{持|も}ち{込|こ}み{禁止|きんし}{品|ひん}なので、ボトルを{捨|す}てなければなりません。'),
  ch('q5', 'inference', 'Varför springer de till gaten?', ['Gaten stänger snart.', 'Kaffet är slut.', 'De har glömt en väska.', 'Planet är försenat.'],
     '– Sista utrop för flyget till Tokyo!', '「{最終|さいしゅう}{案内|あんない}」はゲートが{閉|し}まる{前|まえ}の{最後|さいご}のお{知|し}らせなので、{急|いそ}いでいます。')])
conv = ('Ni pratar om att lämna ett hotell och om att flyga.',
 ['Vad gör du sista morgonen på ett hotell?', 'Brukar du betala i förväg när du bokar en resa?',
  'Har det någon gång larmat när du gick genom en säkerhetskontroll?', 'Vad tar du med dig hem från en resa?'])
v4(12, 'lamna-hotellet-och-flyga-hem', 'Lämna hotellet och flyga hem', 'ホテルを{出|で}て{飛行機|ひこうき}で{帰|かえ}る',
   'Lär dig klara den sista dagen av en resa: betala och lämna hotellet och gå igenom säkerhetskontrollen på flygplatsen.',
   'ホテルで{支払|しはら}いをして{部屋|へや}を{出|で}たり、{空港|くうこう}の{保安検査|ほあんけんさ}を{通|とお}ったりする、{旅|たび}の{最終日|さいしゅうび}に{必要|ひつよう}なことができるようになります。',
   'B1', reading, conv, tags=['vardag', 'resa', 'hotell'])
