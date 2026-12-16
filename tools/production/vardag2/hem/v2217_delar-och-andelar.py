import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.nedvarvning.1', usageNote={
    'sv': 'Nedvarvning är när man blir lugn, steg för steg. Ett varmt bad eller en bok kan hjälpa en att varva ner.',
    'ja': '「nedvarvning」は、{少|すこ}しずつ{落|お}ち{着|つ}いていくことです。{温|あたた}かいお{風呂|ふろ}や{本|ほん}は、{落|お}ち{着|つ}くのに{役立|やくだ}ちます。'},
    synonyms=[{'senseId': 's.avkopplande.1', 'relation': 'related'}])

reading = ('Kvällen med Albin', [
 'Daniel är ensam hemma med sin son Albin, som är sex år. Till middag har han lagat fisk med potatis. Men Albin vägrar äta fisken. – Jag föredrar korv, säger han.',
 'Till slut äter Albin största delen av potatisen och en liten bit fisk. Daniel delar en smörgås mitt itu, och de äter halva var.',
 'Efter middagen är det dags för nedvarvning. Daniel släcker de stora lamporna, och Albin borstar tänderna. Huvuddelen av kvällen har varit lugn, och nu ska den sluta lugnt.',
 'I sängen läser Daniel en bok för Albin. Det är en lång bok, så de läser den bit för bit, ett kapitel varje kväll. – Läs fortsättningen också! säger Albin. – Nej, den får vi läsa i morgon.',
 'Daniel har en tydlig minnesbild av sin egen pappa, som läste samma bok för honom när han var liten. Han ler när han tänker på det.',
 'När han tittar upp har Albin redan somnat. Det gick på en bråkdel av en sekund.',
 ], [
  ch('q1', 'detail', 'Vad vill Albin hellre äta än fisk?', ['Korv', 'Potatis', 'Pasta', 'Smörgås'],
     'Jag föredrar korv, säger han.', 'アルビンは{魚|さかな}よりソーセージのほうが{好|す}きだと{言|い}います。'),
  ch('q2', 'usage', 'Hur delar Daniel smörgåsen?', ['I två delar', 'I fyra delar', 'Han delar den inte.', 'I små bitar'],
     'Daniel delar en smörgås mitt itu, och de äter halva var.', 'ダニエルはサンドイッチを{真|ま}っ{二|ぷた}つに{分|わ}けて、{半分|はんぶん}ずつ{食|た}べます。'),
  tf('q3', 'detail', 'De läser hela boken samma kväll.', False,
     'Det är en lång bok, så de läser den bit för bit, ett kapitel varje kväll.', '{長|なが}い{本|ほん}なので、{毎晩|まいばん}{一章|いっしょう}ずつ{少|すこ}しずつ{読|よ}みます。'),
  ch('q4', 'inference', 'Varför ler Daniel?', ['Han minns sin pappa.', 'Boken är rolig.', 'Albin har ätit fisken.', 'Han ska gå ut.'],
     'Daniel har en tydlig minnesbild av sin egen pappa, som läste samma bok för honom när han var liten.', '{子|こ}どものころ{父|ちち}が{同|おな}じ{本|ほん}を{読|よ}んでくれたことを{思|おも}い{出|だ}して、ダニエルはほほえみます。'),
  tf('q5', 'inference', 'Albin somnar mycket snabbt.', True,
     'Det gick på en bråkdel av en sekund.', 'アルビンはほんの{一瞬|いっしゅん}で{眠|ねむ}ってしまいました。'),
 ])
conv = ('Ni pratar om kvällar hemma och om saker ni minns från när ni var små.',
 ['Vad gör du för att varva ner på kvällen?', 'Fanns det mat som du vägrade äta som barn?', 'Har du en tydlig minnesbild från när du var liten?', 'Läser föräldrar för barnen på kvällen i Japan?'])
v2(217, 'delar-och-andelar', 'Bit för bit en kväll hemma', '{家|いえ}での{夜|よる}を{少|すこ}しずつ',
   'Lär dig berätta hur stor del av något det handlar om, säga vad du hellre vill och beskriva en lugn kväll och ett minne.',
   '{何|なに}かのどのくらいの{部分|ぶぶん}かを{言|い}い、{好|この}みを{伝|つた}え、{落|お}ち{着|つ}いた{夜|よる}や{思|おも}い{出|で}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'familj', 'kväll'])
