import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.senap.1', defSv='En gul och lite stark sås som man ofta äter till kött eller på en smörgås.',
    defJa='{肉|にく}に{添|そ}えたり、パンに{塗|ぬ}ったりする、{黄色|きいろ}くて{少|すこ}し{辛|から}いソース。',
    examples=[{'sv': 'Vill du ha senap på din smörgås?', 'ja': 'サンドイッチにマスタードを{塗|ぬ}りますか。'}])
reading = ('Yuki läser en recension', [
 'Yuki läser en recension av en ny restaurang i tidningen. Där får restaurangen betyget fem av fem. ”Kocken kombinerar svenska och japanska smaker”, står det.',
 'På fredag går Yuki dit med sin vän Johan. Först får de fisk med en sås av senap och lite vinäger. – Det är en bra kombination, säger Johan. Det är starkt och surt på samma gång.',
 'Sedan kommer en gryta. Yuki försöker beskriva smaken. – Den påminner om en gryta som min mormor lagade i Japan, säger hon. Kocken har bara en nypa salt i den, men den smakar mycket.',
 'Till efterrätt får de en grön gelé med te. Johan tycker inte om den. – Den skakar ju! säger han och skrattar. Men Yuki tycker att den är god.',
 'Hemma skriver Yuki en egen recension på internet. Hon ger maten betyget fyra av fem. ”Bra smaker, men gelén är inte för alla”, skriver hon.'],
 [ch('q1', 'detail', 'Vilket betyg får restaurangen i tidningen?', ['Fem av fem', 'Fyra av fem', 'Tre av fem', 'Två av fem'],
     'Där får restaurangen betyget fem av fem.', '{新聞|しんぶん}では、レストランは5{点中|てんちゅう}5{点|てん}の{評価|ひょうか}をもらっています。'),
  ch('q2', 'detail', 'Vad är det i såsen till fisken?', ['Senap och lite vinäger', 'Socker och salt', 'Grönt te', 'Mjölk och smör'],
     'Först får de fisk med en sås av senap och lite vinäger.', '{魚|さかな}にはマスタードと{少|すこ}しの{酢|す}のソースがかかっています。'),
  ch('q3', 'usage', 'Grytan påminner om mormors gryta. Vad betyder det?', ['Den smakar som mormors gryta.', 'Mormor har lagat den.', 'Yuki måste ringa sin mormor.', 'Yuki tycker inte om den.'],
     'Den påminner om en gryta som min mormor lagade i Japan, säger hon.', 'その{味|あじ}が、{祖母|そぼ}が{日本|にほん}で{作|つく}っていたシチューに{似|に}ているということです。'),
  tf('q4', 'detail', 'Kocken har mycket salt i grytan.', False,
     'Kocken har bara en nypa salt i den, men den smakar mycket.', '{塩|しお}はひとつまみだけですが、{味|あじ}はしっかりしています。'),
  ch('q5', 'inference', 'Varför skriver Yuki att gelén ”inte är för alla”?', ['Johan tyckte inte om den.', 'Den var för söt.', 'Den kostade mycket.', 'Den var för liten.'],
     'Johan tycker inte om den.', 'ヨハンがゼリーを{気|き}に{入|い}らなかったので、{好|す}きな{人|ひと}も{嫌|きら}いな{人|ひと}もいると{考|かんが}えたのです。')])
conv = ('Ni pratar om att beskriva mat och om recensioner av restauranger.',
 ['Läser du recensioner innan du går till en ny restaurang?', 'Beskriv smaken av en rätt som du tycker mycket om.',
  'Vilken kombination av smaker tycker du om?', 'Vilket betyg skulle du ge den senaste restaurangen du var på?'])
vd(59, 'smaka-beskriva-och-ge-betyg', 'Smaka, beskriva och ge betyg', '{味|あじ}わい、{説明|せつめい}し、{評価|ひょうか}する',
   'Lär dig beskriva hur mat smakar, säga vad en smak påminner om och skriva en kort recension med betyg.',
   '{料理|りょうり}の{味|あじ}を{説明|せつめい}し、その{味|あじ}が{何|なに}に{似|に}ているかを{言|い}い、{評価|ひょうか}をつけた{短|みじか}いレビューを{書|か}けるようになります。',
   'B1', reading, conv, tags=['mat', 'smak'])
