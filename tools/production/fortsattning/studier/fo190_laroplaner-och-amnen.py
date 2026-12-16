import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.religionskunskap.1', defSv='Ett ämne i skolan där man lär sig om olika religioner och om stora frågor i livet.',
    defJa='いろいろな{宗教|しゅうきょう}や、{人生|じんせい}の{大|おお}きな{問|と}いについて{学|まな}ぶ{学校|がっこう}の{教科|きょうか}。')

reading = ('Samma ämnen överallt?', [
 'I nästan alla länder bestämmer staten vad eleverna ska lära sig. Det står i en läroplan, och för varje ämne finns det en kursplan. I en timplan står det hur mycket undervisningstid varje ämne ska få.',
 'Kärnämnena är nästan samma i hela världen: modersmålet, matematik och engelska. Men de andra ämnena kan vara olika. I Sverige läser eleverna naturvetenskap, samhällskunskap, religionskunskap och geografi, och de har idrott och hälsa. Slöjd är ett ämne som många andra länder inte har.',
 'Engelska är obligatoriskt i de flesta länder i Europa. Många elever läser också ett andra främmande språk. I Sverige gör eleverna sitt språkval i sexan och kan välja till exempel spanska eller franska. Språket är valfritt, men de flesta väljer ett.',
 'Finland är känt för ämnesövergripande arbeten. Varje år ska eleverna arbeta med ett tema i flera ämnen samtidigt, till exempel klimatet eller den egna staden.',
 'I Japan är skollunchen en viktig del av skoldagen: eleverna serverar maten och städar klassrummet själva. Vad man lär sig i skolan handlar alltså inte bara om ämnena.',
 ], [
 ch('q1', 'detail', 'Vad står det i en timplan?', ['Hur mycket undervisningstid varje ämne ska få', 'Vilka elever som går i klassen', 'Vilka lärare som arbetar på skolan', 'Vad det blir för mat'],
    'I en timplan står det hur mycket undervisningstid varje ämne ska få.',
    '{各教科|かくきょうか}の{授業時間|じゅぎょうじかん}が{書|か}かれています。', correct=1),
 ch('q2', 'detail', 'Vilka ämnen är kärnämnen nästan överallt?', ['Modersmålet, matematik och engelska', 'Slöjd, musik och bild', 'Geografi och historia', 'Idrott och hälsa'],
    'Kärnämnena är nästan samma i hela världen: modersmålet, matematik och engelska.',
    '{母語|ぼご}、{数学|すうがく}、{英語|えいご}です。', correct=3),
 ch('q3', 'usage', 'Vad gör eleverna i ett ämnesövergripande arbete?', ['De arbetar med ett tema i flera ämnen samtidigt', 'De läser bara ett ämne', 'De byter skola', 'De gör ett prov i varje ämne'],
    'Varje år ska eleverna arbeta med ett tema i flera ämnen samtidigt, till exempel klimatet eller den egna staden.',
    '{一|ひと}つのテーマを、いくつかの{教科|きょうか}で{同時|どうじ}に{学|まな}びます。', correct=1),
 tf('q4', 'detail', 'I Sverige gör eleverna sitt språkval i sexan.', True,
    'I Sverige gör eleverna sitt språkval i sexan och kan välja till exempel spanska eller franska.',
    '6{年生|ねんせい}で{外国語|がいこくご}を{選|えら}びます。'),
 tf('q5', 'inference', 'Slöjd finns i skolan i alla länder.', False,
    'Slöjd är ett ämne som många andra länder inte har.',
    '{多|おお}くの{国|くに}には{手工|しゅこう}の{教科|きょうか}がありません。'),
 ])
conv = ('Ni jämför vilka ämnen man läser i skolan i olika länder.', ['Vilket ämne tyckte du bäst om i skolan?', 'Vilka främmande språk läste du?', 'Vilket ämne borde få mer undervisningstid?', 'Finns det ett ämne som du saknade i din skola?'])
fo(190, 'laroplaner-och-amnen', 'Läroplaner och ämnen', '{学習指導要領|がくしゅうしどうようりょう}と{教科|きょうか}',
   'Du lär dig vad läroplaner och timplaner bestämmer, vilka ämnen elever läser i Sverige och i andra länder, och hur språkval och ämnesövergripande arbete fungerar.',
   '{学習指導要領|がくしゅうしどうようりょう}や{授業時間数|じゅぎょうじかんすう}の{配分表|はいぶんひょう}が{何|なに}を{決|き}めているか、スウェーデンや{他|ほか}の{国|くに}の{生徒|せいと}がどんな{教科|きょうか}を{学|まな}ぶか、そして{言語|げんご}の{選択|せんたく}や{教科横断的|きょうかおうだんてき}な{学習|がくしゅう}がどう{行|おこな}われるかを{学|まな}びます。',
   'B1', reading, conv, tags=['skola', 'utbildning', 'världen'], factSources=[{'text': 'Grundskolans ämnen i Sverige omfattar bland annat svenska, matematik, engelska, moderna språk (språkval från årskurs 6), idrott och hälsa, slöjd, geografi, religionskunskap, samhällskunskap och de naturorienterande ämnena.', 'source': 'Skolverket, läroplanen för grundskolan (Lgr22)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Den garanterade undervisningstiden per ämne i grundskolan står i timplanen.', 'source': 'Skolförordningen (2011:185) bilaga 1', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Engelska är obligatoriskt i nästan alla europeiska länder, och de flesta elever läser också ett andra främmande språk.', 'source': 'Europeiska kommissionen/Eurydice, Key Data on Teaching Languages at School in Europe', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Finlands grunder för läroplanen kräver minst en mångvetenskaplig lärhelhet (ämnesövergripande temaperiod) per läsår.', 'source': 'Utbildningsstyrelsen (Finland), Grunderna för läroplanen för den grundläggande utbildningen 2014', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Skollunchen är en del av skoldagen i Japan, och eleverna serverar maten och städar klassrummen själva.', 'source': 'Monbukagakushō (Japans utbildningsministerium)', 'checked': '2026-12-03', 'recheck': 'aldrig'}])
