import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ljusstråle.2', examples=[{'sv': 'Den goda nyheten var en ljusstråle i en grå vecka.', 'ja': 'そのよい{知|し}らせは、どんよりした{一週間|いっしゅうかん}の{中|なか}の{希望|きぼう}の{光|ひかり}でした。'}])
reading = ('Vågor som sprids och ljus som studsar', [
 'Vågor beter sig på liknande sätt, vare sig det handlar om vatten, ljud eller ljus. Linjen längst fram på en våg kallas vågfront. Långt ute på havet är vågfronterna nästan raka linjer.',
 'När vågorna kommer in genom ett smalt hamninlopp, sprider de sig åt sidorna inne i hamnen. Det kallas diffraktion. Samma sak händer när vågor går genom en smal spalt. Ljud har lång våglängd och kan därför gå runt hörn. Det är därför man hör folk prata i rummet bredvid, fast man inte ser dem.',
 'Ljus har mycket kort våglängd och går nästan rakt fram. En ljuskälla, till exempel solen eller en lampa, skickar ut ljus åt alla håll. Med en ficklampa kan man i stället få en smal ljusstråle.',
 'När ljuset träffar en yta kan det kastas tillbaka. Det kallas reflektion. En spegel ger en mycket tydlig reflektion. Tack vare reflektion ser vi också saker som inte lyser själva. Snö och is reflekterar mycket av solens ljus, och därför blir de inte så varma.',
 'Färgen på en sak beror på vilket ljus den reflekterar. En röd tomat reflekterar mest rött ljus. Om man tittar länge på en röd yta och sedan på en vit vägg, kan man se en svag bild i komplementfärgen, som är turkos.'],
 [ch('q1', 'usage', 'Vad kallas linjen längst fram på en våg?', ['Vågfront', 'Spalt', 'Ljusstråle', 'Hamninlopp'],
     'Linjen längst fram på en våg kallas vågfront.', '{波|なみ}のいちばん{前|まえ}の{線|せん}は「vågfront（{波面|はめん}）」です。'),
  tf('q2', 'inference', 'Man hör folk prata i rummet bredvid tack vare diffraktion.', True,
     'Det är därför man hör folk prata i rummet bredvid, fast man inte ser dem.', '{音|おと}は{波長|はちょう}が{長|なが}いので{回折|かいせつ}して{角|かど}を{回|まわ}り{込|こ}み、{隣|となり}の{部屋|へや}の{声|こえ}が{聞|き}こえます。'),
  ch('q3', 'detail', 'Vad kan man få med en ficklampa?', ['En smal ljusstråle', 'Ljus åt alla håll', 'Diffraktion', 'En komplementfärg'],
     'Med en ficklampa kan man i stället få en smal ljusstråle.', '{懐中電灯|かいちゅうでんとう}を{使|つか}うと、{細|ほそ}い{光線|こうせん}をつくることができます。'),
  tf('q4', 'detail', 'Snö reflekterar lite av solens ljus och blir därför varm.', False,
     'Snö och is reflekterar mycket av solens ljus, och därför blir de inte så varma.', '{雪|ゆき}や{氷|こおり}は{太陽|たいよう}の{光|ひかり}を{多|おお}く{反射|はんしゃ}するので、あまり{温|あたた}まりません。'),
  ch('q5', 'inference', 'Varför ser en tomat röd ut?', ['Den reflekterar mest rött ljus', 'Den är en ljuskälla', 'Den tar upp allt rött ljus', 'Den ger diffraktion'],
     'En röd tomat reflekterar mest rött ljus.', 'トマトはおもに{赤|あか}い{光|ひかり}を{反射|はんしゃ}するので、{赤|あか}く{見|み}えます。')])
conv = ('Ni pratar om ljus, skuggor och reflektioner.',
 ['Vilka ljuskällor använder du hemma på kvällen?', 'Har du sett en vacker reflektion i vatten? Var?',
  'Varför tror du att många i Sverige har reflexer på kläderna på vintern?', 'Vilka färger tycker du passar bra bredvid varandra?'])
fo(104, 'diffraktion-och-reflektion', 'Diffraktion och reflektion', '{回折|かいせつ}と{反射|はんしゃ}',
   'Lär dig förklara hur vågor sprider sig genom en smal öppning, hur ljus reflekteras och varför saker har olika färger.',
   '{波|なみ}が{狭|せま}い{開|あ}き{口|ぐち}を{通|とお}ってどう{広|ひろ}がるか、{光|ひかり}がどのように{反射|はんしゃ}するか、そしてなぜものにいろいろな{色|いろ}があるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'fysik', 'ljus'])
