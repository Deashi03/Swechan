import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.fjärrvärme.1', explanation={
    'sv': 'Fjärrvärme är mycket vanligt i Sverige. På ett stort ställe i staden eldar man ofta sopor eller rester från skogen, och värmen går i rör under gatorna till husen. Där värmer den elementen och kranvattnet. Eftersom man använder sådant som annars skulle slängas, räknas fjärrvärme ofta som ett klimatsmart sätt att värma hus.',
    'ja': '{地域暖房|ちいきだんぼう}はスウェーデンでとても{一般的|いっぱんてき}です。{熱供給所|ねつきょうきゅうじょ}では、ごみや{林業|りんぎょう}の{残|のこ}りかすを{燃|も}やすことが{多|おお}く、その{熱|ねつ}が{通|とお}りの{下|した}の{管|くだ}を{通|とお}って{家|いえ}に{届|とど}きます。そこでラジエーターや{水道|すいどう}の{水|みず}を{温|あたた}めます。{捨|す}てられるはずのものを{使|つか}うので、{気候|きこう}にやさしい{暖房|だんぼう}の{方法|ほうほう}だと{考|かんが}えられています。'})
reading = ('Staden vid hamnen', [
 'I den gamla hamnen fanns förr fabriker och lager. Nu ska området bli en ny stadsdel med 5 000 bostäder. Kommunen kallar det ett exempel på hållbar stadsutveckling. – Vi vill visa hur man kan bo klimatsmart, säger Karin, som leder projektet.',
 'Stadsdelen ska bli en blandstad. Det blir butiker, kaféer och kontor i bottenvåningarna och bostäder ovanför. Kommunen bygger här i stället för i skogen utanför staden, och den sortens förtätning gör att fler kan gå och cykla.',
 'Husen ska vara energieffektiva. Skolan byggs som ett passivhus, och på många tak sitter solpaneler. Bostäderna värms med fjärrvärme. Det blir få parkeringsplatser, men det finns laddstolpar för elbilar och en bilpool, så att inte alla behöver en egen bil. Den som pendlar till en annan stad kan samåka.',
 'Klimatanpassning är också viktig, eftersom hamnen ligger nära havet. Husen byggs högre upp, och parkerna görs så att de kan ta emot vatten när det regnar mycket på kort tid. Då ska det inte bli översvämning i källarna.',
 'Målet är att stadsdelen ska vara klimatneutral år 2035. Det betyder att utsläppen ska bli så små som möjligt, och att det som blir kvar ska tas bort på andra sätt. – Det blir svårt, säger Karin. Men vi måste försöka.'],
 [ch('q1', 'detail', 'Vad fanns i hamnen förr?', ['Fabriker och lager', 'Bostäder och skolor', 'En stor park', 'Ett passivhus'],
     'I den gamla hamnen fanns förr fabriker och lager.', '{昔|むかし}は{工場|こうじょう}や{倉庫|そうこ}がありました。'),
  ch('q2', 'usage', 'Vad betyder det att stadsdelen blir en blandstad?', ['Att bostäder, butiker och kontor ligger nära varandra', 'Att alla husen ser olika ut', 'Att bara unga människor bor där', 'Att det finns många bilar'],
     'Det blir butiker, kaféer och kontor i bottenvåningarna och bostäder ovanför.', '{住宅|じゅうたく}、{店|みせ}、{事務所|じむしょ}が{近|ちか}くに{混|ま}じっているという{意味|いみ}です。'),
  ch('q3', 'inference', 'Varför byggs husen högre upp?', ['Hamnen ligger nära havet', 'Man vill ha bättre utsikt', 'Det finns för lite plats', 'Solpanelerna behöver mer sol'],
     'Klimatanpassning är också viktig, eftersom hamnen ligger nära havet.', '{港|みなと}が{海|うみ}に{近|ちか}いので、{気候変動|きこうへんどう}への{備|そな}えが{必要|ひつよう}だからです。'),
  tf('q4', 'detail', 'Alla som bor i stadsdelen får en egen parkeringsplats.', False,
     'Det blir få parkeringsplatser, men det finns laddstolpar för elbilar och en bilpool, så att inte alla behöver en egen bil.', '{駐車|ちゅうしゃ}スペースは{少|すく}なく、カーシェアリングがあります。'),
  tf('q5', 'inference', 'Karin tror att det blir lätt att nå målet.', False,
     'Det blir svårt, säger Karin.', 'カリンは{目標|もくひょう}の{達成|たっせい}は{難|むずか}しいと{思|おも}っています。')])
conv = ('Ni pratar om hur städer kan bli mer hållbara.',
 ['Vad kan man göra för att leva mer klimatsmart i en stad?', 'Skulle du kunna leva utan egen bil och använda en bilpool?',
  'Vad tycker du om förtätning: ska man bygga inne i staden eller utanför?', 'Hur värmer man husen där du kommer ifrån?'])
fd(115, 'hallbar-stadsutveckling', 'Hållbar stadsutveckling', '{持続可能|じぞくかのう}な{都市開発|としかいはつ}',
   'Lär dig förklara hur en ny stadsdel kan byggas för att ge mindre utsläpp och klara ett förändrat klimat, med tätare kvarter, energisnåla hus och nya sätt att resa.',
   '{排出|はいしゅつ}を{減|へ}らし、{変|か}わっていく{気候|きこう}に{対応|たいおう}できる{新|あたら}しい{地区|ちく}をどう{作|つく}るかについて、{密度|みつど}の{高|たか}い{街区|がいく}、{省|しょう}エネの{家|いえ}、{新|あたら}しい{移動|いどう}の{方法|ほうほう}などを{通|とお}して{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'stad', 'stadsplanering', 'miljö'])
