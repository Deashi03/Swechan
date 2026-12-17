import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Annas vecka i Portugal', [
 'Anna är på semester i Portugal i en vecka. Första dagen går hon på en stadsvandring med en guide. Guiden är en äldre man, lugn och mycket belevad. Han hälsar på alla och svarar vänligt på varje fråga.',
 'På ett torg vill en turist fotografera några barn som leker. Guiden säger att han först måste be om lov. – Att fotografera folk utan att fråga är ett oskick, säger han. Efter vandringen tackar Anna honom och dricksar lite extra.',
 'Solen är stark, och Anna smörjer in armarna och ansiktet med solkräm innan hon går ner till stranden. Men när hon kommer tillbaka till hotellet är hennes väska borta. Passet låg i den.',
 'Hon blir rädd, men det här är ingen nödsituation: ingen är skadad, och ingen är i fara. Hon behöver alltså inte ringa larmnumret 112. I stället går hon till polisen och gör en anmälan. Sedan åker hon till den svenska ambassaden, och där får hon ett provisoriskt pass.',
 'På sista dagen blir hennes flyg inställt på grund av en strejk. Anna är strandsatt i två dagar till. – Det gör inget, skriver hon till sin syster. Jag har solkräm, ett pass och en stad som jag tycker om.'],
 [ch('q1', 'detail', 'Hur är guiden på stadsvandringen?', ['Lugn och belevad', 'Ung och snabb', 'Sur och trött', 'Glad men oartig'],
     'Guiden är en äldre man, lugn och mycket belevad.', 'ガイドは{年配|ねんぱい}の{男性|だんせい}で、{落|お}ち{着|つ}いていて、とても{礼儀正|れいぎただ}しい{人|ひと}です。'),
  tf('q2', 'usage', 'Guiden tycker att man ska be om lov innan man fotograferar folk.', True,
     '– Att fotografera folk utan att fråga är ett oskick, säger han.', 'ガイドは、{人|ひと}に{聞|き}かずに{写真|しゃしん}を{撮|と}るのは{無作法|ぶさほう}だと{言|い}っています。'),
  ch('q3', 'detail', 'Vad gör Anna innan hon går till stranden?', ['Hon smörjer in sig med solkräm.', 'Hon ringer till ambassaden.', 'Hon tackar guiden.', 'Hon köper en ny väska.'],
     'Solen är stark, och Anna smörjer in armarna och ansiktet med solkräm innan hon går ner till stranden.', '{日差|ひざ}しが{強|つよ}いので、{浜辺|はまべ}に{行|い}く{前|まえ}に{腕|うで}と{顔|かお}に{日焼|ひや}け{止|ど}めを{塗|ぬ}ります。'),
  ch('q4', 'inference', 'Varför ringer Anna inte 112?', ['Ingen är skadad eller i fara.', 'Hon har ingen telefon.', 'Numret fungerar inte i Portugal.', 'Guiden säger att hon inte får.'],
     'Hon blir rädd, men det här är ingen nödsituation: ingen är skadad, och ingen är i fara.', 'けが{人|にん}も{危険|きけん}もないので{緊急事態|きんきゅうじたい}ではありません。だから112に{電話|でんわ}する{必要|ひつよう}はありません。'),
  tf('q5', 'inference', 'Anna är arg för att hon blir strandsatt.', False,
     '– Det gör inget, skriver hon till sin syster.', 'アンナは「{大丈夫|だいじょうぶ}」と{書|か}いていて、{足止|あしど}めされても{怒|おこ}っていません。')])
conv = ('Ni pratar om vad man gör när något går fel på en resa, och om god ton i andra länder.',
 ['Har du blivit strandsatt någon gång? Vad hände?', 'Vad gör du om du förlorar passet utomlands?',
  'Ger man dricks i Japan? Och i Sverige?', 'Vad tycker du är ett oskick när man reser?'])
v4(13, 'artighet-och-nodlagen-pa-resan', 'Artighet och nödlägen på resan', '{旅先|たびさき}での{礼儀|れいぎ}と{緊急|きんきゅう}{時|じ}',
   'Lär dig prata om hur man uppför sig artigt på resa och vad man gör när något går fel, till exempel om passet försvinner.',
   '{旅先|たびさき}での{礼儀正|れいぎただ}しいふるまいと、パスポートをなくしたときなど、{困|こま}ったことが{起|お}きたときの{対応|たいおう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'resor'])
