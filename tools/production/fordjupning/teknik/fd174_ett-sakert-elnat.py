import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.slå-ut.2', explanation={'sv': 'Slå ut betyder här att något plötsligt slutar fungera på grund av något kraftigt, till exempel en kraftig vind, en blixt eller en brand. Det är vanligt i nyheter, ofta i passiv form: elen slogs ut. Om en apparat själv slutar fungera säger man hellre att den går sönder.',
 'ja': 'ここでの「slå ut」は、{嵐|あらし}や{雷|かみなり}、{火事|かじ}など{強|つよ}い{力|ちから}によって、{何|なに}かが{急|きゅう}に{使|つか}えなくなることです。ニュースでよく{使|つか}われ、「elen slogs ut（{電気|でんき}が{止|と}まった）」のように{受|う}け{身|み}の{形|かたち}も{多|おお}いです。{機械|きかい}がそれ{自体|じたい}の{原因|げんいん}で{動|うご}かなくなるときは、「går sönder（{壊|こわ}れる）」と{言|い}うほうがふつうです。'})
reading = ('Hur elnätet fungerar', [
 'Ett modernt samhälle behöver el hela tiden. Sjukhus, tåg, butiker och mobilnät slutar fungera utan den. Därför är en säker elförsörjning en viktig fråga för både företag och staten.',
 'I Sverige och de andra nordiska länderna har vi växelström. Om man ritar spänningen över tiden blir det en sinuskurva som går upp och ner femtio gånger varje sekund. En period, alltså en hel våg, tar därför en femtiondels sekund. Alla stora generatorer i nätet måste vara synkrona, det vill säga snurra i exakt samma takt. Om de inte gör det kan nätet inte hålla ihop.',
 'Elnätet styrs i dag från stora kontrollrum. Där kan personalen fjärrstyra stationer som ligger långt bort, utan att någon behöver åka dit. Om en ledning är trasig kan de koppla bort just den delen, så att resten av nätet fungerar som vanligt.',
 'Elen ska också räcka till när många använder den samtidigt. Spotpriset på el ändras under dygnet och är oftast högst på morgonen och tidigt på kvällen. Ett energilager, till exempel ett stort batteri, kan laddas när elen är billig och ge tillbaka den när den behövs som mest. Det hjälper nätet att hålla balansen.',
 'Nätet kan också skadas. En kraftig vind kan slå ut elen i stora områden, när träd faller över ledningarna. Ibland försöker någon skada nätet med vilja. Ett sabotage mot en viktig station kan släcka ljuset i en hel stad. Därför skyddar man stationerna med staket, kameror och larm, och man övar på vad man ska göra om elen försvinner.'],
 [ch('q1', 'detail', 'Hur lång tid tar en period i det svenska elnätet?', ['En femtiondels sekund', 'En sekund', 'Femtio sekunder', 'En halv sekund'],
     'En period, alltså en hel våg, tar därför en femtiondels sekund.', '{一周期|いっしゅうき}、つまり{一|ひと}つの{波|なみ}は50{分|ぶん}の1{秒|びょう}です。'),
  tf('q2', 'detail', 'Personalen i kontrollrummet måste åka till varje station för att styra den.', False,
     'Där kan personalen fjärrstyra stationer som ligger långt bort, utan att någon behöver åka dit.', '{制御室|せいぎょしつ}の{職員|しょくいん}は、{遠|とお}くの{変電所|へんでんしょ}にも{行|い}かずに{遠隔操作|えんかくそうさ}できます。'),
  ch('q3', 'usage', 'Vad gör man med en del av nätet där en ledning är trasig?', ['Man kopplar bort den', 'Man gör den synkron', 'Man höjer spotpriset', 'Man ritar en sinuskurva'],
     'Om en ledning är trasig kan de koppla bort just den delen, så att resten av nätet fungerar som vanligt.', '{送電線|そうでんせん}が{壊|こわ}れたら、その{部分|ぶぶん}だけを{切|き}り{離|はな}して、{残|のこ}りの{電力網|でんりょくもう}はふだんどおり{動|うご}くようにします。'),
  ch('q4', 'inference', 'När lönar det sig bäst att ladda ett energilager?', ['När spotpriset är lågt', 'När spotpriset är som högst', 'Tidigt på kvällen', 'När det blåser mycket'],
     'Ett energilager, till exempel ett stort batteri, kan laddas när elen är billig och ge tillbaka den när den behövs som mest.', 'エネルギー{貯蔵|ちょぞう}{設備|せつび}は、{電気|でんき}が{安|やす}いときに{充電|じゅうでん}し、いちばん{必要|ひつよう}なときに{電気|でんき}を{戻|もど}します。'),
  tf('q5', 'inference', 'Stationerna skyddas eftersom en enda station kan vara viktig för en hel stad.', True,
     'Ett sabotage mot en viktig station kan släcka ljuset i en hel stad.', '{大切|たいせつ}な{変電所|へんでんしょ}が{妨害工作|ぼうがいこうさく}を{受|う}けると、{町|まち}{全体|ぜんたい}の{明|あ}かりが{消|き}えることがあります。')])
conv = ('Ni pratar om elen i samhället och vad som händer när den försvinner.',
 ['Har du varit med om att elen slogs ut? Vad gjorde du?', 'Vilka saker i samhället behöver el mest, tycker du?',
  'Följer du spotpriset på el? Varför eller varför inte?', 'Hur kan ett land skydda sitt elnät bättre?'])
fd(174, 'ett-sakert-elnat', 'Ett säkert elnät', '{安全|あんぜん}な{電力網|でんりょくもう}',
   'Lär dig förklara hur elnätet styrs och hålls i balans, och vad som kan hota elförsörjningen.',
   '{電力網|でんりょくもう}がどのように{制御|せいぎょ}され、バランスが{保|たも}たれているか、そして{電力供給|でんりょくきょうきゅう}を{脅|おびや}かすものは{何|なに}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'elnät'])
