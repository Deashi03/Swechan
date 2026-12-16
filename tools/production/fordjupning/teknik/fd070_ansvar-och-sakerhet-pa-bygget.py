import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.förankra.2', explanation={
 'sv': 'Att förankra något betyder att man sätter fast det så att det står stadigt och inte kan flytta sig. Rötter förankrar en växt i jorden, och man kan också förankra ett tält eller en brygga. I politik har ordet en annan betydelse: att få stöd för ett förslag.',
 'ja': '「förankra」は、{何|なに}かを{動|うご}かないようにしっかり{留|と}めて、{安定|あんてい}させることです。{根|ね}は{植物|しょくぶつ}を{土|つち}にしっかり{固定|こてい}し、テントや{桟橋|さんばし}も{固定|こてい}することができます。{政治|せいじ}では、{提案|ていあん}への{支持|しじ}を{得|え}るという{別|べつ}の{意味|いみ}になります。'})
reading = ('Avtal, yrken och säkerhet på höjd', [
 'När ett hus ska byggas eller renoveras skriver kunden ofta ett avtal med en entreprenör, alltså ett byggföretag som tar ansvar för hela arbetet. Entreprenören gör sällan allt själv utan anlitar underentreprenörer, till exempel för el, rör och ställningar. Underentreprenören har avtal med entreprenören, inte med kunden. Därför är det entreprenören som har ansvar mot kunden om något blir fel.',
 'De som arbetar på bygget har ofta gått en utbildning och sedan arbetat som lärlingar. När man har arbetat tillräckligt länge och klarat ett prov får man ett yrkesbevis. Det visar att man kan sitt yrke, och med yrkesbeviset får man lön som en färdig yrkesperson.',
 'Mycket av arbetet sker högt upp, och det är farligt att falla. När man målar eller renoverar en fasad bygger man därför en ställning runt huset. Det gör ställningsbyggare, som sätter ihop rör och brädor. De måste förankra ställningen i väggen, så att den står stadigt även när det blåser. När arbetet är klart demonterar ställningsbyggarna ställningen igen.',
 'Där en ställning inte räcker till kan man använda en skylift. Det är en maskin med en korg på en lång arm, som lyfter människor högt upp. Inne i huset räcker det ofta med en trappstege, som står själv på fyra ben. Den ska stå på ett plant golv och får inte röra sig när man står på den.',
 'Många olyckor på bygget sker när någon faller. Därför finns det regler: man ska aldrig klättra på ställningen utan använda stegen, och man ska inte stå högst upp på en trappstege. Den som arbetar högt upp utan räcke måste ha ett skydd som gör att man inte kan falla ner.'],
 [ch('q1', 'detail', 'Vem har ansvar mot kunden om något blir fel?', ['Entreprenören', 'Underentreprenören', 'Ställningsbyggaren', 'Lärlingen'],
     'Därför är det entreprenören som har ansvar mot kunden om något blir fel.', '{下請|したう}け{業者|ぎょうしゃ}は{客|きゃく}ではなく{請負業者|うけおいぎょうしゃ}と{契約|けいやく}しているので、{客|きゃく}に{対|たい}して{責任|せきにん}を{持|も}つのは{請負業者|うけおいぎょうしゃ}です。'),
  tf('q2', 'detail', 'Ställningen förankras i väggen så att den står stadigt.', True,
     'De måste förankra ställningen i väggen, så att den står stadigt även när det blåser.', '{風|かぜ}が{吹|ふ}いても{倒|たお}れないように、{足場|あしば}は{壁|かべ}にしっかり{固定|こてい}します。'),
  ch('q3', 'usage', 'Vilket ord passar? När fasaden är klar … man ställningen.', ['demonterar', 'förankrar', 'klättrar', 'lackerar'],
     'När arbetet är klart demonterar ställningsbyggarna ställningen igen.', '「demontera」は、{組|く}み{立|た}てたものをばらばらにすることです。'),
  tf('q4', 'inference', 'Man får ett yrkesbevis direkt efter skolan, utan att ha arbetat.', False,
     'När man har arbetat tillräckligt länge och klarat ett prov får man ett yrkesbevis.', '{技能資格証|ぎのうしかくしょう}をもらうには、{十分|じゅうぶん}な{期間|きかん}{働|はたら}いて{試験|しけん}に{合格|ごうかく}しなければなりません。'),
  ch('q5', 'inference', 'Varför finns det regler för hur man tar sig upp på en ställning?', ['Man kan falla och skada sig', 'Ställningen blir smutsig', 'Det tar för lång tid', 'Kunden vill det'],
     'Många olyckor på bygget sker när någon faller.', '{建設|けんせつ}{現場|げんば}の{事故|じこ}の{多|おお}くは{落下|らっか}によるものなので、{規則|きそく}があります。')])
conv = ('Ni pratar om att arbeta högt upp och om säkerhet.',
 ['Har du stått på en ställning eller i en skylift? Hur kändes det?', 'Vad gör du när du behöver nå något högt upp hemma?',
  'Hur blir man snickare eller målare i Japan?', 'Vilka regler för säkerhet tycker du är viktigast på ett bygge?'])
fd(70, 'ansvar-och-sakerhet-pa-bygget', 'Ansvar och säkerhet på bygget', '{建設|けんせつ}{現場|げんば}の{責任|せきにん}と{安全|あんぜん}',
   'Lär dig förklara vem som har ansvar på ett bygge, hur man blir färdig yrkesperson och hur man arbetar säkert högt upp.',
   '{建設|けんせつ}{現場|げんば}で{誰|だれ}が{責任|せきにん}を{持|も}つか、どのようにして{一人前|いちにんまえ}の{職人|しょくにん}になるか、そして{高|たか}いところで{安全|あんぜん}に{働|はたら}く{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'säkerhet'])
