import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.grundnivå.1',
 examples=[{'sv': 'Alla kurser första året är på grundnivå.', 'ja': '1{年目|ねんめ}の{科目|かもく}はすべて{学士|がくし}レベルです。'},
           {'sv': 'Hon har läst två år på grundnivå och har ett år kvar.', 'ja': '{彼女|かのじょ}は{学士|がくし}レベルで2{年間|ねんかん}{学|まな}び、あと1{年|ねん}{残|のこ}っています。'}],
 explanation={'sv': 'Utbildningen på svenska universitet har tre nivåer, och grundnivå är den första. På grundnivå läser man de första åren och kan ta en första examen. För att få börja behöver man i regel bara rätt betyg från gymnasiet.',
              'ja': 'スウェーデンの{大学教育|だいがくきょういく}には3つの{段階|だんかい}があり、「grundnivå」は{最初|さいしょ}の{段階|だんかい}です。ここでは{最初|さいしょ}の{数年|すうねん}を{学|まな}び、{最初|さいしょ}の{学位|がくい}を{取|と}ることができます。{始|はじ}めるには、ふつう{高校|こうこう}で{必要|ひつよう}な{成績|せいせき}を{取|と}っていれば{十分|じゅうぶん}です。'})
fix('s.avancerad-nivå.1', explanation={
 'sv': 'Avancerad nivå är den andra nivån på universitetet. Där läser man efter en första examen och kan ta en ny, högre examen. Kurserna är svårare, och man arbetar mer på egen hand.',
 'ja': '「avancerad nivå」は{大学|だいがく}の2{番目|ばんめ}の{段階|だんかい}です。{最初|さいしょ}の{学位|がくい}のあとに{学|まな}び、さらに{上|うえ}の{学位|がくい}を{取|と}ることができます。{科目|かもく}は{難|むずか}しくなり、より{自分|じぶん}の{力|ちから}で{取|と}り{組|く}みます。'})
fix('s.forskarnivå.1', explanation={
 'sv': 'Forskarnivå är den tredje och högsta nivån. De som studerar där kallas doktorander och har ofta jobb på universitetet. Man kommer dit efter att ha studerat på avancerad nivå, och utbildningen tar oftast fyra år.',
 'ja': '「forskarnivå」は3{番目|ばんめ}で、いちばん{高|たか}い{段階|だんかい}です。ここで{学|まな}ぶ{人|ひと}は「doktorand」と{呼|よ}ばれ、{大学|だいがく}で{働|はたら}いていることが{多|おお}いです。{修士|しゅうし}レベルのあとに{進|すす}み、たいてい4{年|ねん}かかります。'})
fix('s.inriktning.1',
 defSv='En mer bestämd del av en utbildning som man väljer, till exempel på gymnasiet.',
 defJa='{教育課程|きょういくかてい}の{中|なか}で{選|えら}ぶ、より{専門的|せんもんてき}な{部分|ぶぶん}。たとえば{高校|こうこう}のコース。',
 examples=[{'sv': 'Det andra året på gymnasiet väljer hon inriktning.', 'ja': '{高校|こうこう}の2{年目|ねんめ}に、{彼女|かのじょ}はコースを{選|えら}びます。'},
           {'sv': 'Utbildningen har två inriktningar, och de flesta väljer den med mer biologi.', 'ja': 'その{課程|かてい}には{二|ふた}つのコースがあり、ほとんどの{人|ひと}は{生物|せいぶつ}の{多|おお}いほうを{選|えら}びます。'}],
 explanation={'sv': 'De flesta utbildningar på gymnasiet har flera inriktningar. Den som läser naturvetenskap kan till exempel välja inriktningen naturvetenskap eller inriktningen naturvetenskap och samhälle. Inriktningen bestämmer vilka ämnen man läser mer av. Ordet används också om andra utbildningar och om vilket håll en verksamhet går åt.',
              'ja': '{高校|こうこう}のほとんどのプログラムには、いくつかの「inriktning（コース）」があります。たとえば{自然科学|しぜんかがく}を{学|まな}ぶ{人|ひと}は、「{自然科学|しぜんかがく}」コースや「{自然科学|しぜんかがく}と{社会|しゃかい}」コースを{選|えら}べます。コースによって、どの{科目|かもく}を{多|おお}く{学|まな}ぶかが{決|き}まります。この{言葉|ことば}は、ほかの{教育|きょういく}や、{活動|かつどう}の{方向性|ほうこうせい}についても{使|つか}われます。'})
reading = ('Tre nivåer', [
 'Utbildningen på svenska universitet har tre nivåer. Den första är grundnivå. Dit kan man komma direkt efter gymnasiet. Efter tre år på heltid på grundnivå kan man ta en kandidatexamen. Då ska hälften av kurserna vara i samma ämne, som kallas huvudområde, till exempel historia eller biologi.',
 'Den andra nivån är avancerad nivå. Där lär man sig mer om sitt ämne, och kurserna är svårare. Efter ett år kan man ta en magisterexamen, och efter två år en masterexamen. Masterexamen finns i hela Europa och är vanligare. Ofta läser man då ett masterprogram, och många av dem är på engelska.',
 'Den tredje och högsta nivån är forskarnivå. Där studerar doktorander i ungefär fyra år och forskar om något nytt. Till sist skriver de en stor bok om sin forskning och får en doktorsexamen.',
 'Inom ett huvudområde kan man ofta välja en inriktning. Den som läser biologi kan till exempel välja en inriktning mot djur eller mot växter. Inriktningen visar vad man har läst mest om.',
 'I Japan tar den första examen på universitetet oftast fyra år. I Sverige tar en kandidatexamen bara tre år, men många fortsätter sedan på avancerad nivå.'],
 [ch('q1', 'detail', 'Hur lång tid tar en masterexamen på heltid?', ['Två år', 'Ett år', 'Tre år', 'Fyra år'],
     'Efter ett år kan man ta en magisterexamen, och efter två år en masterexamen.', '{修士号|しゅうしごう}（masterexamen）はフルタイムで2{年|ねん}かかります。'),
  tf('q2', 'detail', 'Man kan börja på grundnivå direkt efter gymnasiet.', True,
     'Dit kan man komma direkt efter gymnasiet.', '{学士|がくし}レベルには{高校|こうこう}のあとすぐに{進|すす}めます。'),
  ch('q3', 'usage', 'Vad kallas det ämne som man läser mest i sin utbildning?', ['Huvudområde', 'Inriktning', 'Masterprogram', 'Forskarnivå'],
     'Då ska hälften av kurserna vara i samma ämne, som kallas huvudområde, till exempel historia eller biologi.',
     'いちばん{多|おお}く{学|まな}ぶ{分野|ぶんや}を「huvudområde（{主専攻|しゅせんこう}）」と{言|い}います。'),
  tf('q4', 'inference', 'En svensk kandidatexamen tar kortare tid än den första examen på ett japanskt universitet.', True,
     'I Sverige tar en kandidatexamen bara tre år, men många fortsätter sedan på avancerad nivå.',
     '{日本|にほん}では4{年|ねん}、スウェーデンの{学士号|がくしごう}は3{年|ねん}なので、スウェーデンのほうが{短|みじか}いです。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Hon läser biologi med … mot växter.”', ['inriktning', 'doktorsexamen', 'grundnivå', 'magisterexamen'],
     'Den som läser biologi kan till exempel välja en inriktning mot djur eller mot växter.',
     '{主専攻|しゅせんこう}の{中|なか}で{選|えら}ぶ{方向|ほうこう}を「inriktning」と{言|い}います。')])
conv = ('Ni pratar om olika examina i Sverige och i Japan.',
 ['Vilken nivå vill du studera på i Sverige? Varför?', 'Vad skulle ditt huvudområde vara?',
  'Är det bra att en kandidatexamen bara tar tre år? Varför eller varför inte?', 'Skulle du vilja forska och ta en doktorsexamen?'])
gk(44, 'universitetets-tre-nivaer', 'Universitetets tre nivåer', '{大学|だいがく}の3つの{段階|だんかい}',
   'Lär dig hur utbildningen på ett svenskt universitet är delad i nivåer, vilka examina man kan ta på varje nivå och hur man väljer vad man ska läsa mest.',
   'スウェーデンの{大学教育|だいがくきょういく}がどのような{段階|だんかい}に{分|わ}かれているか、それぞれの{段階|だんかい}でどんな{学位|がくい}を{取|と}れるか、そして{何|なに}を{中心|ちゅうしん}に{学|まな}ぶかをどう{選|えら}ぶかを{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'universitet', 'examen'],
   factSources=[('Kandidatexamen omfattar 180 högskolepoäng (tre år), varav minst 90 i huvudområdet; magisterexamen 60 högskolepoäng (ett år) och masterexamen 120 högskolepoäng (två år) på avancerad nivå; utbildning på forskarnivå till doktorsexamen omfattar 240 högskolepoäng (fyra år).', 'Högskoleförordningen (1993:100), bilaga 2 Examensordning; UHR, studera.nu', 'årligen')])
