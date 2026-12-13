import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.tämligen.1', synonyms=[{'senseId': 's.någorlunda.1', 'relation': 'near'}], usageNote={
    'sv': 'Tämligen betyder ganska, men låter mer formellt. När svenskar säger att något var tämligen bra, kan de i själva verket mena att det var riktigt bra.',
    'ja': '「tämligen」は「ganska」（かなり）という{意味|いみ}ですが、もっとかたい{言葉|ことば}です。スウェーデン{人|じん}が「tämligen bra」と{言|い}うとき、{実際|じっさい}にはとてもよかったという{意味|いみ}のこともあります。'})
fix('s.djupt.2', examples=[{'sv': 'Nyckeln låg djupt ner i väskan.', 'ja': '{鍵|かぎ}はかばんの{奥深|おくふか}くにありました。'}])
fix('s.oerhört.1', synonyms=[{'senseId': 's.himla.1', 'relation': 'near'}], usageNote={
    'sv': 'Oerhört låter mer formellt och allvarligt än hemskt, som är vardagligt. Fruktansvärt används oftast om negativa saker, och extremt betyder att något är nästan så mycket som det går.',
    'ja': '「oerhört」は、くだけた「hemskt」よりかたく、まじめな{感|かん}じがします。「fruktansvärt」はたいてい{悪|わる}いことに{使|つか}い、「extremt」はほとんどこれ{以上|いじょう}ないほどという{意味|いみ}です。'})
reading = ('Takeshi fyller fyrtio', [
 'Takeshi fyller fyrtio år på fredag. Han har inte sagt något till sina kollegor, och han tror inte att någon vet om det. När han kommer hem från jobbet är han fruktansvärt trött efter en lång vecka.',
 'Han öppnar dörren, och plötsligt blir det ljust i hela lägenheten. Tjugo personer står i vardagsrummet och sjunger. Takeshi blir mycket överraskad. Hans fru Saki har bjudit in vänner, kollegor och grannar.',
 'Takeshi blir helt överväldigad. Han står tyst i dörren och vet inte vad han ska säga. Sedan ler han. – Jag är djupt tacksam, säger han till slut. Det här betyder oerhört mycket för mig.',
 'Saki har lagat mat hela dagen, och den är otroligt god. Några kollegor har gjort en tårta som är extremt stor. – Är den aningen för stor? frågar en av dem. – Inte det minsta, säger Takeshi och tar en bit till.',
 'Sent på kvällen frågar Saki hur han tyckte att festen var. – Tämligen bra, säger Takeshi och skrattar. Saki vet vad han menar. Det var den bästa kvällen på länge.'],
 [ch('q1', 'detail', 'Hur gammal blir Takeshi?', ['Fyrtio år', 'Trettio år', 'Femtio år', 'Tjugo år'],
     'Takeshi fyller fyrtio år på fredag.', 'タケシは{金曜日|きんようび}に40{歳|さい}になります。'),
  tf('q2', 'detail', 'Takeshi visste att det skulle bli en fest.', False,
     'Takeshi blir mycket överraskad.', 'タケシはパーティーのことを{知|し}らなかったので、とても{驚|おどろ}きます。'),
  ch('q3', 'usage', 'Takeshi svarar ”inte det minsta” om tårtan. Vad menar han?', ['Att den inte alls är för stor', 'Att den är för liten', 'Att han inte vill ha mer', 'Att den inte är god'],
     '– Inte det minsta, säger Takeshi och tar en bit till.', '「inte det minsta」は「{少|すこ}しも～ない」という{意味|いみ}です。ケーキは{全然|ぜんぜん}{大|おお}きすぎないと{言|い}っています。'),
  ch('q4', 'inference', 'Vad menar Takeshi när han säger att festen var ”tämligen bra”?', ['Att den var riktigt bra', 'Att den var dålig', 'Att den var för lång', 'Att han ville sova'],
     'Det var den bästa kvällen på länge.', '{控|ひか}えめな{言|い}い{方|かた}ですが、{本当|ほんとう}は{久|ひさ}しぶりの{最高|さいこう}の{夜|よる}でした。'),
  tf('q5', 'inference', 'Takeshi kunde först inte säga något.', True,
     'Han står tyst i dörren och vet inte vad han ska säga.', 'タケシは{戸口|とぐち}に{黙|だま}って{立|た}ち、{何|なん}と{言|い}えばいいかわかりませんでした。')])
conv = ('Ni pratar om hur starkt man känner något och hur man säger det.',
 ['När blev du senast riktigt överraskad?', 'Säger du hellre ”otroligt bra” eller ”tämligen bra”? Varför?',
  'Visar man starka känslor lika öppet i Japan som i Sverige?', 'Vilka japanska ord använder du för att säga att något är väldigt bra?'])
vd(164, 'hur-starkt-man-kanner-nagot', 'Hur starkt man känner något', '{気持|きも}ちの{強|つよ}さを{表|あらわ}す',
   'Lär dig säga hur stark en känsla är, från bara lite till väldigt mycket, och förstå när svenskar säger mindre än de menar.',
   '{気持|きも}ちが{少|すこ}しなのか、とても{強|つよ}いのかを{言|い}い{分|わ}け、スウェーデン{人|じん}が{控|ひか}えめに{言|い}うときの{意味|いみ}がわかるようになります。',
   'B2', reading, conv, tags=['känslor', 'adverb', 'fest'])
