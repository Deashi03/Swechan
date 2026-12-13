import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.fatta.3', examples=[{'sv': 'Papperet fattade eld.', 'ja': '{紙|かみ}に{火|ひ}がつきました。'}])
fix('s.obegriplig.1', examples=[{'sv': 'Texten var helt obegriplig.', 'ja': 'その{文章|ぶんしょう}はまったくわけがわかりませんでした。'}])
reading = ('Lunch hos Lisas morfar', [
 'Takeshi ska äta lunch hos Lisas morfar Lars för första gången. Lars är åttiofem år och pratar fort. Han mumlar också lite, så det är inte lätt att höra vad han säger.',
 '– Hursa? säger Takeshi när Lars frågar något. Lars säger om det, lite högre: – Har du varit i Norrland förut? – Nej, aldrig, svarar Takeshi. – Va? säger Lars. Han hör inte så bra själv.',
 'Efter maten berättar Lars en lång historia om när han var ung och jobbade i skogen. Takeshi tappar bort sig efter fem minuter. Sedan kommer ett skämt som går över huvudet på honom. Alla skrattar, men Takeshi fattar ingenting.',
 '– Hur menar du? frågar han Lisa tyst. Lisa förklarar att skämtet handlar om ett ord som betyder två olika saker. – Det är förvirrande för alla som inte kommer från Norrland, säger hon.',
 'På vägen hem säger Takeshi att Lars är snäll, men att han är nästan obegriplig. Lisa skrattar. – Mormor säger samma sak, och hon har varit gift med honom i sextio år!'],
 [ch('q1', 'detail', 'Varför är det svårt att höra vad Lars säger?', ['Han pratar fort och mumlar', 'Han pratar japanska', 'Musiken är hög', 'Han sitter långt bort'],
     'Han mumlar också lite, så det är inte lätt att höra vad han säger.', 'ラーシュは{少|すこ}しもごもご{話|はな}すので、{言|い}っていることが{聞|き}き{取|と}りにくいです。'),
  tf('q2', 'usage', 'När Takeshi säger ”Hursa?” vill han att Lars ska säga samma sak en gång till.', True,
     'Lars säger om det, lite högre: – Har du varit i Norrland förut?', 'ラーシュは{少|すこ}し{大|おお}きな{声|こえ}でもう{一度|いちど}{言|い}います。'),
  ch('q3', 'inference', 'Varför säger Lars ”Va?” till Takeshi?', ['Han hör inte så bra', 'Han är arg', 'Han förstår inte svenska', 'Han vill inte prata'],
     'Han hör inte så bra själv.', 'ラーシュ{自身|じしん}も{耳|みみ}があまりよく{聞|き}こえないからです。'),
  ch('q4', 'detail', 'När tappar Takeshi bort sig?', ['När Lars berättar en lång historia', 'När han äter', 'När han kommer till Lars', 'På vägen hem'],
     'Takeshi tappar bort sig efter fem minuter.', 'ラーシュの{長|なが}い{話|はなし}が{始|はじ}まって5{分|ふん}で、タケシはわからなくなります。'),
  tf('q5', 'usage', 'Takeshi förstod skämtet direkt.', False,
     'Sedan kommer ett skämt som går över huvudet på honom.', 'その{冗談|じょうだん}はタケシにはまったく{理解|りかい}できませんでした。')])
conv = ('Du pratar med någon som pratar fort, mumlar eller använder svåra ord.',
 ['Vad säger du när du inte hörde vad någon sa?', 'Är det lättare att säga hursa eller hur menar du?',
  'När tappar du bort dig i ett samtal på svenska?', 'Har ett skämt någon gång gått över huvudet på dig?'])
vd(46, 'forklara-att-man-inte-forstar', 'Förklara att man inte förstår', 'わからないと{伝|つた}える',
   'Lär dig säga att du inte hörde eller inte förstod, och be någon säga om det eller förklara vad den menar.',
   '{聞|き}こえなかったことや{理解|りかい}できなかったことを{伝|つた}え、もう{一度|いちど}{言|い}ってもらったり、{意味|いみ}を{説明|せつめい}してもらったりできるようになります。',
   'B1', reading, conv, tags=['samtal', 'kommunikation', 'förstå'])
