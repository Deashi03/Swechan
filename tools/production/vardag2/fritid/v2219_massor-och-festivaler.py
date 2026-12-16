import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.festival.1', defSv='Ett stort evenemang, ofta utomhus och i flera dagar, där många olika band och sångare spelar.',
    defJa='たくさんのバンドや{歌手|かしゅ}が{演奏|えんそう}する{大|おお}きなイベント。{野外|やがい}で{何日|なんにち}も{続|つづ}くことが{多|おお}い。')
fix('s.spelkonvent.1', usageNote={'sv': 'Ett spelkonvent hålls ofta i en skola, och många sover där.',
    'ja': 'ゲームの{祭典|さいてん}は{学校|がっこう}で{開|ひら}かれることが{多|おお}く、そこに{泊|と}まる{人|ひと}もたくさんいます。'})
fix('s.utklädd.1', explanation={'sv': 'Den som är utklädd har på sig kläder som gör att hen ser ut som en annan person eller en figur. Barn är ofta utklädda på fester, och vuxna på mässor och spelkonvent.',
    'ja': '「utklädd」は、{別|べつ}の{人|ひと}やキャラクターのように{見|み}える{服|ふく}を{着|き}ている{状態|じょうたい}です。{子|こ}どもはパーティーで、{大人|おとな}は{見本市|みほんいち}やゲームの{祭典|さいてん}でよく{仮装|かそう}します。'})

reading = ('En dag på spelmässan', [
 'I oktober är det spelmässa i stan. En ideell förening arrangerar mässan varje år. Aiko och Erik har köpt dagsbiljetter för lördag. För barn är entrén gratis, så Mia och Leo följer med.',
 'Inne i hallen är det mycket folk. Det finns över femtio montrar: företag som säljer nya brädspel, butiker med gamla spel och föreningar som vill ha nya medlemmar. I en monter kan man prova go, och Aiko visar Leo hur stenarna ska ligga.',
 'Erik läser programmet. Klockan elva är det ett föredrag om spel från Japan, och klockan ett signerar en svensk författare sina böcker om rollspel.',
 'Mia tittar mest på besökarna. Många är utklädda till figurer från spel och serier, och några har sytt sina kläder själva. – Det är stort i Japan också, säger Aiko.',
 'På vägen hem köper de bullar på ett bageri och pratar om nästa år. – Det finns en festival för serier i maj, säger Erik. Mia vill hellre åka på ett riktigt spelkonvent, där man spelar hela natten. – Det får vänta tills du är lite äldre, säger Aiko.',
 ], [
  ch('q1', 'detail', 'Vem arrangerar spelmässan?', ['En ideell förening', 'Ett stort företag', 'Skolan', 'Biblioteket'],
     'En ideell förening arrangerar mässan varje år.', '{非営利|ひえいり}の{団体|だんたい}が{毎年|まいとし}{開|ひら}いています。'),
  ch('q2', 'detail', 'Varför behöver Mia och Leo ingen biljett?', ['Entrén är gratis för barn.', 'De har medlemskort.', 'De ska stå i en monter.', 'De kommer bara en timme.'],
     'För barn är entrén gratis, så Mia och Leo följer med.', '{子|こ}どもは{入場無料|にゅうじょうむりょう}だからです。'),
  ch('q3', 'usage', 'Vad gör författaren klockan ett?', ['Skriver sitt namn i sina böcker', 'Håller ett föredrag om Japan', 'Säljer bullar', 'Spelar go'],
     'Klockan elva är det ett föredrag om spel från Japan, och klockan ett signerar en svensk författare sina böcker om rollspel.', '{作家|さっか}が{自分|じぶん}の{本|ほん}にサインをします。'),
  tf('q4', 'detail', 'Det är lugnt och nästan tomt i hallen.', False,
     'Inne i hallen är det mycket folk.', '{会場|かいじょう}には{人|ひと}がたくさんいます。'),
  tf('q5', 'inference', 'Aiko tycker att Mia är för ung för att spela hela natten på ett spelkonvent.', True,
     '– Det får vänta tills du är lite äldre, säger Aiko.', '「もう{少|すこ}し{大|おお}きくなるまで{待|ま}ちなさい」と{言|い}っています。'),
 ])
conv = ('Ni pratar om mässor, festivaler och konvent för olika hobbyer.',
 ['Har du varit på en mässa eller en festival för en hobby? Hur var det?', 'Vad vill du se i programmet på en spelmässa?', 'Skulle du kunna gå utklädd på ett evenemang? Till vad?', 'Hur stor är cosplay i Japan jämfört med Sverige?'])
v2(219, 'massor-och-festivaler', 'Mässor och festivaler', '{見本市|みほんいち}とフェスティバル',
   'Lär dig berätta om ett besök på en mässa eller en festival: biljetter, programmet, montrarna och vad som händer under dagen.',
   '{見本市|みほんいち}やフェスティバルに{行|い}ったときのこと、つまりチケット、プログラム、ブース、その{日|ひ}の{出来事|できごと}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'hobby', 'evenemang'])
