import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Öarna i Stilla havet', [
 'Stilla havet är jordens största hav, och i det ligger tusentals öar. Man brukar dela in öarna i tre stora områden: Melanesien, Mikronesien och Polynesien. Polynesien är störst. Det är en enorm triangel med Hawaii i norr, Nya Zeeland i sydväst och Påskön i öster.',
 'Hawaii är en ökedja av vulkanöar mitt i norra Stilla havet. Öarna har bildats över en het punkt djupt nere i jorden, där lava tränger upp. Plattan som öarna ligger på flyttar sig långsamt, och därför har det bildats en lång rad av öar. De största vulkanerna är sköldvulkaner. De är mycket breda och inte branta, eftersom lavan är tunn och flyter långt innan den stelnar.',
 'Påskön ligger långt från alla andra öar och hör i dag till Chile. Den är känd för sina stora stenstatyer, som invånarna högg ut ur vulkanisk sten för flera hundra år sedan. Det finns nästan tusen sådana statyer på ön.',
 'Polynesierna var bättre på att segla än nästan alla andra folk i historien. De seglade tusentals kilometer över öppet hav i stora dubbelkanoter, två kanoter som var fästa ihop med ett golv mellan sig. De hittade vägen med hjälp av stjärnorna, vågorna och fåglarna, utan karta eller kompass.',
 'Kiribati ligger mest i Mikronesien, på båda sidor om ekvatorn. Landet består av låga öar som ofta bara ligger några meter över havet. När isen smälter i Arktis och på Grönland stiger havet, och för Kiribati kan det bli ett hot mot hela landet.'],
 [ch('q1', 'detail', 'Vilka tre platser bildar hörnen i triangeln som är Polynesien?', ['Hawaii, Nya Zeeland och Påskön', 'Hawaii, Kiribati och Påskön', 'Nya Zeeland, Chile och Hawaii', 'Kiribati, Grönland och Hawaii'],
     'Det är en enorm triangel med Hawaii i norr, Nya Zeeland i sydväst och Påskön i öster.', '{北|きた}のハワイ、{南西|なんせい}のニュージーランド、{東|ひがし}のイースター{島|とう}を{結|むす}ぶ{大|おお}きな{三角形|さんかくけい}です。'),
  ch('q2', 'usage', 'Varför är en sköldvulkan inte brant?', ['Lavan är tunn och flyter långt', 'Den är mycket gammal', 'Den ligger under havet', 'Vinden har blåst bort toppen'],
     'De är mycket breda och inte branta, eftersom lavan är tunn och flyter långt innan den stelnar.', '{溶岩|ようがん}がさらさらしていて{固|かた}まる{前|まえ}に{遠|とお}くまで{流|なが}れるので、{楯状火山|たてじょうかざん}は{広|ひろ}くてなだらかです。'),
  tf('q3', 'detail', 'Påskön hör i dag till Chile.', True,
     'Påskön ligger långt från alla andra öar och hör i dag till Chile.', 'イースター{島|とう}は{今|いま}はチリの{領土|りょうど}です。'),
  tf('q4', 'detail', 'Polynesierna använde karta och kompass när de seglade.', False,
     'De hittade vägen med hjälp av stjärnorna, vågorna och fåglarna, utan karta eller kompass.', 'ポリネシア{人|じん}は{地図|ちず}も{羅針盤|らしんばん}も{使|つか}わず、{星|ほし}や{波|なみ}、{鳥|とり}をたよりに{道|みち}を{見|み}つけました。'),
  ch('q5', 'inference', 'Varför kan isen i Arktis vara ett hot mot Kiribati?', ['Havet stiger när isen smälter, och öarna är låga', 'Det blir för kallt på öarna', 'Isen flyter ner till Kiribati', 'Fåglarna flyttar till Arktis'],
     'När isen smälter i Arktis och på Grönland stiger havet, och för Kiribati kan det bli ett hot mot hela landet.', '{北極|ほっきょく}やグリーンランドの{氷|こおり}がとけると{海面|かいめん}が{上|あ}がり、{低|ひく}い{島|しま}のキリバスには{国|くに}{全体|ぜんたい}への{脅威|きょうい}になります。')])
conv = ('Ni pratar om öarna i Stilla havet och om livet på en liten ö.',
 ['Vilken ö i Stilla havet skulle du helst vilja besöka? Varför?', 'Japan består också av många öar. Hur märks det i vardagen?',
  'Skulle du våga segla över ett hav utan karta?', 'Vad borde världen göra för länder som Kiribati?'])
fd(517, 'mikronesien-och-polynesien', 'Mikronesien och Polynesien', 'ミクロネシアとポリネシア',
   'Lär dig beskriva öarna i Stilla havet, hur de har bildats och hur människor kom dit, och förklara varför låga öar är hotade.',
   '{太平洋|たいへいよう}の{島|しま}じまと、それらがどのようにでき、{人|ひと}びとがどのようにたどり{着|つ}いたかを{説明|せつめい}し、{低|ひく}い{島|しま}がなぜ{危|あや}ういのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'Oceanien'])
