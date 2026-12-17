import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.personligen.1', examples=[{'sv': 'Hon kom personligen för att tacka oss.', 'ja': '{彼女|かのじょ}はお{礼|れい}を{言|い}いに{自分|じぶん}で{来|き}てくれました。'}])
reading = ('Majas nya hår', [
 'Maja har haft långt hår i hela sitt liv. I lördags gick hon till frisören och klippte det kort. Hon färgade det också blått. På kvällen skickar hon en bild till sina tre bästa vänner och skriver: ”Tyck till! Jag vill höra er ärliga åsikt.”',
 'Sara svarar först: ”Personligen tycker jag om kort hår, och blått är roligt. Du ser glad ut!” Sara uttrycker sig nästan alltid positivt.',
 'Ida är den som alltid säger rent ut vad hon tycker. ”Ärligt talat: blått passar inte dig. Enligt mig var ditt gamla hår finare.” Maja blir lite ledsen, men hon är glad att Ida säger sin mening.',
 'Emma svarar inte på länge. Hon tycker inte om färgen, men hon håller inne med sin åsikt. Hon vill inte göra Maja ledsen en dag när hon är så glad. Till sist skriver hon bara: ”Vad roligt med något nytt!”',
 'På måndag ser Majas kollegor håret. Hennes chef Anders säger: – Jag anser att man ska få se ut som man vill på jobbet. Hår är ett sätt att uttrycka vem man är. Maja ler. Nu tycker hon om sitt hår ännu mer.'],
 [ch('q1', 'detail', 'Vilken färg har Maja i håret nu?', ['Blått', 'Rött', 'Svart', 'Grått'],
     'Hon färgade det också blått.', 'マヤは{髪|かみ}を{青|あお}にも{染|そ}めました。'),
  ch('q2', 'usage', 'Vem av vännerna säger rent ut vad hon tycker?', ['Ida', 'Sara', 'Emma', 'Maja'],
     'Ida är den som alltid säger rent ut vad hon tycker.', 'イーダはいつも{思|おも}ったことをはっきり{言|い}う{人|ひと}です。'),
  tf('q3', 'inference', 'Emma tycker om Majas nya färg.', False,
     'Hon tycker inte om färgen, men hon håller inne med sin åsikt.', 'エマはその{色|いろ}が{好|す}きではありませんが、{自分|じぶん}の{意見|いけん}を{言|い}わずにおきます。'),
  ch('q4', 'usage', 'Varför börjar Ida med ”ärligt talat”?', ['Hon säger något som kan vara svårt att höra', 'Hon vill fråga något', 'Hon berättar fakta', 'Hon vill prata om något annat'],
     'Maja blir lite ledsen, men hon är glad att Ida säger sin mening.', 'イーダの{言葉|ことば}は{聞|き}いてうれしいものではありません。マヤは{少|すこ}し{悲|かな}しくなりますが、イーダが{自分|じぶん}の{意見|いけん}を{言|い}ってくれてよかったと{思|おも}います。'),
  ch('q5', 'detail', 'Vad anser Majas chef?', ['Att man ska få se ut som man vill på jobbet', 'Att blått hår inte passar på jobbet', 'Att långt hår är finast', 'Att Maja ska klippa sig igen'],
     '– Jag anser att man ska få se ut som man vill på jobbet.', '{上司|じょうし}のアンデシュは「{職場|しょくば}では{好|す}きな{見|み}た{目|め}でいていいと{考|かんが}えます」と{言|い}います。')])
conv = ('En vän har ändrat något i sitt utseende och frågar vad du tycker.',
 ['Säger du rent ut vad du tycker, eller håller du inne med din åsikt?', 'När säger man ärligt talat på ditt språk?',
  'Hur uttrycker du vem du är med kläder eller hår?', 'Är det lättare att säga sin mening i en chatt eller när man träffas?'])
vd(28, 'saga-vad-man-tycker', 'Säga vad man tycker', '{思|おも}ったことを{言|い}う',
   'Lär dig säga vad du tycker, rent ut eller försiktigt, och visa att det är din egen åsikt.',
   '{思|おも}ったことをはっきり、または{控|ひか}えめに{言|い}い、それが{自分|じぶん}{自身|じしん}の{意見|いけん}だと{示|しめ}せるようになります。',
   'B1', reading, conv, tags=['samtal', 'åsikter'])
