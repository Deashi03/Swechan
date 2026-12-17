import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.skadeanmälan.1', usageNote={'sv': 'Om man har försvunnet bagage eller en trasig väska gör man en skadeanmälan, först hos flygbolaget. Har man en försäkring som gäller på resan kan man också göra en skadeanmälan till företaget där man har sin försäkring.',
    'ja': '{荷物|にもつ}がなくなったり、かばんが{壊|こわ}れたりしたら、まず{航空会社|こうくうがいしゃ}に{損害|そんがい}{届|とどけ}を{出|だ}します。{旅行中|りょこうちゅう}に{使|つか}える{保険|ほけん}に{入|はい}っていれば、その{保険会社|ほけんがいしゃ}にも{損害|そんがい}{届|とどけ}を{出|だ}せます。'},
    synonyms=[{'senseId': 's.reseförsäkring.1', 'relation': 'related'}])
fix('s.urholka.2', defSv='Långsamt ta bort lite i taget av något, så att det blir en grop eller ett hål.')
reading = ('Mobilen i golvet', [
 'Ida har just flyttat till sin första egna lägenhet. – En försäkring är viktig när man bor själv. Har du tecknat en hemförsäkring? frågar hennes mamma. Ida jämför tre försäkringsbolag på nätet. Premien skiljer sig med flera hundra kronor om året.',
 'Hon läser försäkringsvillkoren och ser att hemförsäkringen gäller vid till exempel inbrott, brand och vattenskador. Den ger också ett försäkringsskydd när hon reser. För 20 kronor extra i månaden kan hon lägga till en drulleförsäkring.',
 'Två månader senare tappar Ida mobilen i golvet, och skärmen går sönder. Hon gör en skadeanmälan på nätet. Självrisken är 1 500 kronor, och resten får hon i ersättning från försäkringsbolaget.',
 'Idas bror Johan har köpt en begagnad bil och ska teckna en bilförsäkring. Han vet att trafikförsäkring är ett krav enligt lag. Men ska han välja halvförsäkring eller helförsäkring? Helförsäkringen kostar mer, men betalar också om han själv kör på något och skadar bilen.',
 'Deras föräldrar har försäkrat båda barnen med en barnförsäkring sedan de var små. Pappa har också sparpengar på banken. – Men höga priser urholkar sparpengarna, säger han. När penningvärdet går ner kan man köpa mindre för samma summa.'],
 [ch('q1', 'detail', 'Vad jämför Ida på nätet?', ['Tre försäkringsbolag', 'Tre lägenheter', 'Tre mobiler', 'Tre bilar'],
     'Ida jämför tre försäkringsbolag på nätet.', 'イーダはネットで3つの{保険会社|ほけんがいしゃ}を{比|くら}べています。'),
  ch('q2', 'detail', 'Hur mycket betalar Ida själv när mobilen går sönder?', ['1 500 kronor', '20 kronor', 'Ingenting', 'Hela kostnaden'],
     'Självrisken är 1 500 kronor, och resten får hon i ersättning från försäkringsbolaget.', '{自己負担額|じこふたんがく}の1,500クローナを{払|はら}います。'),
  ch('q3', 'usage', 'Vad betalar helförsäkringen som halvförsäkringen inte betalar?', ['Skador på den egna bilen när man själv kör på något', 'Skador på andra människor', 'Stöld', 'Brand'],
     'Helförsäkringen kostar mer, men betalar också om han själv kör på något och skadar bilen.', '{自分|じぶん}で{何|なに}かにぶつけたときの、{自分|じぶん}の{車|くるま}の{損害|そんがい}です。'),
  tf('q4', 'detail', 'Johan kan välja att inte ha trafikförsäkring.', False,
     'Han vet att trafikförsäkring är ett krav enligt lag.', '{自賠責保険|じばいせきほけん}は{法律|ほうりつ}で{義務|ぎむ}づけられています。'),
  tf('q5', 'inference', 'Pappa tror att sparpengarna blir mindre värda när priserna är höga.', True,
     '– Men höga priser urholkar sparpengarna, säger han.', '{物価|ぶっか}が{上|あ}がると{貯金|ちょきん}が{目減|めべ}りする、とお{父|とう}さんは{言|い}っています。')])
conv = ('Ni pratar om försäkringar och om vad pengar är värda.',
 ['Vilka försäkringar tycker du att alla behöver?', 'Har du någon gång gjort en skadeanmälan? Vad hände?',
  'Är det vanligt med hemförsäkring i ditt land?', 'Skulle du välja halvförsäkring eller helförsäkring för din bil?'])
v3(105, 'forsakringar', 'Försäkringar', '{保険|ほけん}',
   'Här lär du dig hur försäkringar fungerar i Sverige. Du lär dig välja en hemförsäkring och en bilförsäkring, förstå vad premie och villkor betyder och berätta vad du gör när något går sönder.',
   'スウェーデンの{保険|ほけん}のしくみを{学|まな}びます。{家財保険|かざいほけん}や{自動車保険|じどうしゃほけん}の{選|えら}び{方|かた}、{保険料|ほけんりょう}や{約款|やっかん}の{意味|いみ}がわかり、{何|なに}かが{壊|こわ}れたときにどうするかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'privatekonomi', 'försäkring'],
   factSources=[('Trafikförsäkring är obligatorisk för fordon i trafik.', 'Trafikskadelagen (1975:1410)', 'aldrig')])
