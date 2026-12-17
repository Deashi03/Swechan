import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.koran.1', usageNote={'sv': 'Som namn på boken skriver man oftast Koranen, med stor bokstav och i bestämd form. Om en enda bok kan man säga en koran: Hon köpte en koran.',
    'ja': '{本|ほん}の{名前|なまえ}としては、ふつう{大文字|おおもじ}で{既知形|きちけい}の「Koranen」と{書|か}きます。{一冊|いっさつ}の{本|ほん}については「en koran」とも{言|い}えます：Hon köpte en koran.（{彼女|かのじょ}はコーランを{一冊|いっさつ}{買|か}った）'})

reading = ('Islams heliga texter', [
 'Islam började i Arabien på 600-talet. En muslim tror på en enda gud och på att Muhammed var Guds profet. I dag finns det muslimer i hela världen, också i Sverige.',
 'Islams heliga bok är Koranen. Muslimer tror att den innehåller Guds ord, som Muhammed fick höra. Koranen är skriven på arabiska och har 114 delar, som kallas suror.',
 'Många muslimer lär sig delar av Koranen utantill. De reciterar texten högt med en vacker, nästan sjungande röst, även om de inte talar arabiska till vardags.',
 'I den muslimska världen har kalligrafi länge varit mycket viktig. I religiösa byggnader gör man oftast inga bilder av människor. I stället gör man rummen vackra med bokstäver och mönster, ofta med ord ur Koranen.',
 'Utöver Koranen finns haditherna, berättelser om vad Muhammed sa och gjorde. Genom dem lär man känna profetens sunna, alltså hans sätt att leva. Under flera hundra år har lärda försökt ta reda på vilka hadither man kan lita på.',
 ], [
 ch('q1', 'detail', 'På vilket språk är Koranen skriven?', ['Arabiska', 'Latin', 'Grekiska', 'Svenska'],
    'Koranen är skriven på arabiska och har 114 delar, som kallas suror.',
    'コーランはアラビア{語|ご}で{書|か}かれています。'),
 ch('q2', 'usage', 'Vad gör man när man reciterar en text?', ['Läser den högt på ett särskilt sätt', 'Skriver den med vackra bokstäver', 'Översätter den', 'Gömmer den'],
    'De reciterar texten högt med en vacker, nästan sjungande röst, även om de inte talar arabiska till vardags.',
    '「recitera」は、{特別|とくべつ}な{調子|ちょうし}で{声|こえ}に{出|だ}して{読|よ}むことです。'),
 tf('q3', 'detail', 'Koranen har 114 suror.', True,
    'Koranen är skriven på arabiska och har 114 delar, som kallas suror.',
    'コーランは114のスーラからできています。'),
 ch('q4', 'inference', 'Varför är kalligrafi så viktig i religiösa byggnader?', ['Man gör oftast inga bilder av människor där', 'Det är billigt', 'Det finns ingen färg', 'Kungen bestämde det'],
    'I religiösa byggnader gör man oftast inga bilder av människor.',
    '{人|ひと}の{絵|え}をふつう{描|か}かないので、{文字|もじ}や{模様|もよう}で{部屋|へや}を{美|うつく}しく{飾|かざ}ります。'),
 tf('q5', 'inference', 'Haditherna är en del av Koranen.', False,
    'Utöver Koranen finns haditherna, berättelser om vad Muhammed sa och gjorde.',
    'ハディースはコーランとは{別|べつ}のもので、ムハンマドの{言葉|ことば}や{行|おこな}いについての{伝承|でんしょう}です。'),
 ])
conv = ('Ni pratar om religiösa texter och hur de används.',
 ['Vilka religiösa texter känner du till från ditt land?', 'Varför tror du att många lär sig heliga texter utantill?',
  'Har du sett kalligrafi, till exempel i Japan eller i en moské? Hur såg den ut?', 'Vilka personer är förebilder för hur man ska leva i din kultur?'])
fo(217, 'koranen-och-haditherna', 'Koranen och haditherna', 'コーランとハディース',
   'Lär dig berätta om islams heliga texter, hur de används och varför kalligrafi är viktig i den muslimska världen.',
   'イスラム{教|きょう}の{聖典|せいてん}とその{使|つか}われ{方|かた}、そしてイスラム{世界|せかい}でカリグラフィーがなぜ{大切|たいせつ}なのかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'islam'],
   factSources=[('Islam uppstod på Arabiska halvön på 600-talet. Koranen är skriven på arabiska och består av 114 suror. De stora haditsamlingarna sammanställdes på 800-talet.', 'Nationalencyklopedin, artiklarna islam, Koranen och hadith', 'aldrig')])
