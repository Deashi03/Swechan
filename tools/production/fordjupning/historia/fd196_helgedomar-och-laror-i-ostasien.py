import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bärbar-helgedom.1', examples=[
    {'sv': 'Under festen bar unga män den bärbara helgedomen genom staden.', 'ja': '{祭|まつ}りの{間|あいだ}、{若|わか}い{男性|だんせい}たちが{神輿|みこし}を{担|かつ}いで{町|まち}を{練|ね}り{歩|ある}きました。'},
    {'sv': 'Den bärbara helgedomen var tung och vacker, med mycket guld.', 'ja': '{神輿|みこし}は{重|おも}くて{美|うつく}しく、{金|きん}がたくさん{使|つか}われていました。'}])
reading = ('Vid en helgedom i Japan', [
 'I Japan finns det tiotusentals helgedomar inom shinto, landets äldsta religion. Många ligger i en liten skog mitt i staden. Den som går in passerar först en port av trä, ofta röd. Ett tjockt halmrep med vita papper hänger vid ingången eller runt ett stort träd. Halmrepet visar att platsen är helig.',
 'Renhet är mycket viktig i shinto. Innan man går fram till helgedomen tvättar man händerna och munnen med vatten från en sten. Sedan lägger man några mynt i offerlådan, böjer sig, klappar i händerna och ber en kort bön. Det är inte nödvändigt att tro på något särskilt för att göra så, och många japaner ser det mer som en tradition än som en religion.',
 'Vid helgedomen kan man köpa en amulett som ska skydda mot olyckor eller ge lycka på en examen. Man kan också dra en spådom på en liten lapp. Är spådomen dålig knyter man fast den vid helgedomen och lämnar den där. På en votivtavla av trä skriver man en önskan och hänger upp den. Tempeljungfrur, unga kvinnor i vitt och rött, säljer sakerna och hjälper till vid ceremonierna.',
 'På sommaren och hösten har många helgedomar fester. Då bär unga män en bärbar helgedom på axlarna genom gatorna. Den är tung, och de ropar högt för att orka bära den tillsammans.',
 'Men Japan har inte bara påverkats av shinto. Från Kina kom buddhismen och konfucianismen. Konfucius lärde att varje människa har en plats i familjen och samhället: barnen ska visa respekt för föräldrarna, och folket ska lyda sin härskare. Men härskaren har också en plikt att styra väl och att vara ett gott exempel för folket.',
 ], [
  ch('q1', 'detail', 'Vad visar halmrepet vid en helgedom?', ['Att platsen är helig', 'Att helgedomen är stängd', 'Var man köper amuletter', 'Att det är fest'],
     'Halmrepet visar att platsen är helig.', 'しめ{縄|なわ}は、その{場所|ばしょ}が{神聖|しんせい}であることを{示|しめ}しています。', correct=2),
  ch('q2', 'usage', 'Vad gör man innan man går fram till helgedomen?', ['Tvättar händerna och munnen', 'Köper en amulett', 'Drar en spådom', 'Bär en helgedom'],
     'Innan man går fram till helgedomen tvättar man händerna och munnen med vatten från en sten.', '{手|て}と{口|くち}を{水|みず}で{清|きよ}めます。', correct=0),
  tf('q3', 'detail', 'Om man får en dålig spådom, tar man med den hem.', False,
     'Är spådomen dålig knyter man fast den vid helgedomen och lämnar den där.', '{悪|わる}いおみくじは{神社|じんじゃ}に{結|むす}んで{置|お}いていきます。'),
  tf('q4', 'inference', 'Man måste vara troende för att be vid en helgedom.', False,
     'Det är inte nödvändigt att tro på något särskilt för att göra så, och många japaner ser det mer som en tradition än som en religion.', '{特別|とくべつ}な{信仰|しんこう}がなくてもお{参|まい}りできます。{多|おお}くの{日本人|にほんじん}は、それを{宗教|しゅうきょう}というより{伝統|でんとう}と{考|かんが}えています。'),
  ch('q5', 'inference', 'Vad lärde Konfucius om härskaren?', ['Han har en plikt att styra väl', 'Han behöver inte tänka på folket', 'Han ska bära en bärbar helgedom', 'Han ska sälja amuletter'],
     'Men härskaren har också en plikt att styra väl och att vara ett gott exempel för folket.', '{支配者|しはいしゃ}にも、よく{治|おさ}め、{人々|ひとびと}のよい{手本|てほん}になる{義務|ぎむ}があります。', correct=3),
 ])
conv = ('Du berättar för en svensk vän om ett besök vid en japansk helgedom.',
 ['Vad gör man när man besöker en helgedom eller ett tempel i ditt land?', 'Har du någon gång köpt en amulett eller dragit en spådom? Vad stod det?', 'Varför tror du att renhet är så viktig i många religioner?', 'Vad tycker du om Konfucius tanke att folket ska lyda sin härskare?'])
fd(196, 'helgedomar-och-laror-i-ostasien', 'Helgedomar och läror i Östasien', '{東|ひがし}アジアの{神社|じんじゃ}と{教|おし}え',
   'Lär dig att beskriva vad man gör och ser vid en helgedom i Japan, från bönen till festerna. Du kan också förklara på svenska hur Konfucius tänkte om familjen och om förhållandet mellan folket och den som styr.',
   '{日本|にほん}の{神社|じんじゃ}で{何|なに}をし、{何|なに}が{見|み}られるかを、お{参|まい}りから{祭|まつ}りまで{説明|せつめい}できるようになります。また、{孔子|こうし}が{家族|かぞく}や、{人々|ひとびと}と{支配者|しはいしゃ}の{関係|かんけい}についてどう{考|かんが}えたかを、スウェーデン{語|ご}で{説明|せつめい}できます。',
   'B2', reading, conv, tags=['religion', 'Japan', 'Kina'])
