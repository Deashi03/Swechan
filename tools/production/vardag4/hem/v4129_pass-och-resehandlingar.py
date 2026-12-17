import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.puder.1', explanation={'sv': 'Puder är ett mycket fint pulver som man har i ansiktet, ofta över foundation. Det gör att huden inte blir blank och att man ser fräsch ut längre.',
    'ja': '「puder」はとても{細|こま}かい{粉|こな}で、よくファンデーションの{上|うえ}から{顔|かお}につけます。{肌|はだ}がてからず、{長|なが}い{時間|じかん}きれいに{見|み}えます。'})
reading = ('Yukis resa hem', [
 'Yuki är japansk medborgare och bor i Sverige. Hon har uppehållstillstånd för att hon studerar här. Nu ska hon resa hem till Japan över jul.',
 'Först kollar hon sitt pass. Det går ut snart, så hon förnyar det på Japans ambassad i Stockholm. Japaner behöver inget visum till Sverige för korta resor, men Yuki bor här. Därför måste hon visa sitt kort om uppehållstillstånd i passkontrollen.',
 'Hon köper också en reseförsäkring. Innan hon åker lägger hon alla resehandlingar på samma ställe: pass, biljett och försäkring.',
 'På morgonen ska hon ta tåget till Arlanda. Men det är fel på spåret, och appen visar att det är ersättningstrafik med buss. Den första bussen är full, så hon får vänta på nästa. Det gör inget, för i dag gäller biljetten valfri avgång.',
 'På vägen hem mellanlandar hon i Helsingfors. Sverige och Finland ingår båda i Schengenområdet. Därför går hon igenom passkontrollen i Helsingfors, när hon lämnar Schengenområdet.',
 'Före landningen i Tokyo tar hon lite puder på näsan. I Japan blir det gränskontroll igen, och tullen frågar: – Har du något att förtulla? – Nej, bara lite svensk choklad, svarar Yuki.'],
 [ch('q1', 'detail', 'Varför har Yuki uppehållstillstånd?', ['Hon studerar i Sverige.', 'Hon arbetar i Sverige.', 'Hon är gift med en svensk.', 'Hon är turist.'],
     'Hon har uppehållstillstånd för att hon studerar här.', 'ユキはスウェーデンで{勉強|べんきょう}しているので、{在留許可|ざいりゅうきょか}を{持|も}っています。'),
  ch('q2', 'detail', 'Var förnyar Yuki sitt pass?', ['På Japans ambassad', 'Hos polisen', 'På flygplatsen', 'I Japan'],
     'Det går ut snart, så hon förnyar det på Japans ambassad i Stockholm.', 'パスポートの{期限|きげん}がもうすぐ{切|き}れるので、ストックホルムの{日本大使館|にほんたいしかん}で{更新|こうしん}します。'),
  ch('q3', 'usage', 'Vad betyder ersättningstrafik i texten?', ['Bussar som kör i stället för tåget', 'Ett tåg som går snabbare', 'En extra avgift för biljetten', 'Ett flyg till Helsingfors'],
     'Men det är fel på spåret, och appen visar att det är ersättningstrafik med buss.', '「ersättningstrafik」は、{列車|れっしゃ}が{走|はし}れないときに{代|か}わりに{走|はし}るバスなどの{代行輸送|だいこうゆそう}のことです。'),
  tf('q4', 'detail', 'Yuki går igenom passkontrollen i Helsingfors.', True,
     'Därför går hon igenom passkontrollen i Helsingfors, när hon lämnar Schengenområdet.', 'シェンゲン{圏|けん}を{出|で}るのはヘルシンキなので、そこで{出国審査|しゅっこくしんさ}を{受|う}けます。'),
  tf('q5', 'inference', 'Yuki måste köpa en ny biljett när hon tar nästa buss.', False,
     'Det gör inget, för i dag gäller biljetten valfri avgång.', '{今日|きょう}は{切符|きっぷ}がどの{便|びん}でも{使|つか}えるので、{新|あたら}しい{切符|きっぷ}を{買|か}う{必要|ひつよう}はありません。')])
conv = ('Ni pratar om pass, visum och andra papper man behöver när man reser, och om vad man gör när tåget inte går.',
 ['Hur länge gäller ett japanskt pass?', 'Har du behövt visum någon gång?', 'Köper du alltid reseförsäkring?', 'Har du åkt med ersättningstrafik? Hur gick det?'])
v4(129, 'pass-och-resehandlingar', 'Pass och resehandlingar', 'パスポートと{渡航|とこう}{書類|しょるい}',
   'Lär dig prata om pass, visum och andra papper du behöver för att resa, och förstå vad som gäller när tåget till flygplatsen inte går.',
   '{旅|たび}に{必要|ひつよう}なパスポートやビザなどの{書類|しょるい}について{話|はな}せるようになり、{空港|くうこう}への{列車|れっしゃ}が{走|はし}らないときにどうなるかも{分|わ}かるようになります。',
   'B1', reading, conv, tags=['resor', 'flyg', 'dokument'], factSources=[{'text': 'Japanska medborgare behöver inte visum för korta besök i Sverige (upp till 90 dagar).', 'source': 'Migrationsverket, ”Besöka Sverige upp till 90 dagar”; förordning (EU) 2018/1806, bilaga II', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Japans ambassad i Stockholm tar emot ansökningar om nytt japanskt pass.', 'source': 'Japans ambassad i Sverige (se.emb-japan.go.jp), konsulära tjänster', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Den som lämnar Schengenområdet går igenom passkontroll vid den yttre gränsen, till exempel i Helsingfors vid flyg till Japan.', 'source': 'Kodex om Schengengränserna, förordning (EU) 2016/399', 'checked': '2026-12-02', 'recheck': 'årligen'}])
