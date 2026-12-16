import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.dammstorm.1', defSv='Väder med mycket hård vind som lyfter upp damm och sand i luften, så att man nästan inte kan se.',
    defJa='{強|つよ}い{風|かぜ}がたくさんのほこりや{砂|すな}を{巻|ま}き{上|あ}げ、ほとんど{何|なに}も{見|み}えなくなる{天気|てんき}。',
    explanation={'sv': 'En dammstorm är när hård vind för med sig mycket damm och sand. På jorden förekommer dammstormar i torra områden, till exempel i öknar. På Mars kan en dammstorm bli så stor att den täcker hela planeten och gör himlen mörk i flera veckor.',
 'ja': '「dammstorm」は、{強|つよ}い{風|かぜ}がたくさんのほこりや{砂|すな}を{運|はこ}ぶことです。{地球|ちきゅう}では{砂漠|さばく}など{乾燥|かんそう}した{地域|ちいき}で{起|お}こります。{火星|かせい}では、{砂嵐|すなあらし}が{惑星|わくせい}{全体|ぜんたい}を{覆|おお}い、{何週間|なんしゅうかん}も{空|そら}を{暗|くら}くすることがあります。'})
fix('s.iskalott.1', explanation={'sv': 'En iskalott är ett stort och tjockt lager av is som ligger runt nordpolen eller sydpolen, som en vit mössa. På jorden finns iskalotter på Grönland och på Antarktis. Mars har iskalotter både längst i norr och längst i söder. De består av vanlig is och frusen koldioxid och blir större på vintern och mindre på sommaren.',
 'ja': '「iskalott」は、{極|きょく}のまわりを{白|しろ}い{帽子|ぼうし}のように{覆|おお}う、{大|おお}きくて{厚|あつ}い{氷|こおり}の{層|そう}です。{地球|ちきゅう}ではグリーンランドや{南極|なんきょく}にあります。{火星|かせい}では{両方|りょうほう}の{極|きょく}にあり、ふつうの{氷|こおり}と{凍|こお}った{二酸化炭素|にさんかたんそ}でできていて、{冬|ふゆ}に{大|おお}きく、{夏|なつ}に{小|ちい}さくなります。'})
fix('s.flodbädd.1', explanation={'sv': 'Flodbädden är marken längst ner i en flod. Där ligger ofta sten, sand och lera. Om det inte regnar på länge kan floden bli torr, och då kan man se hela flodbädden.',
 'ja': '「flodbädd」は、{川|かわ}のいちばん{下|した}の{地面|じめん}、つまり「{川底|かわぞこ}」です。そこにはよく{石|いし}や{砂|すな}、{粘土|ねんど}があります。{長|なが}い{間|あいだ}{雨|あめ}が{降|ふ}らないと{川|かわ}が{干上|ひあ}がり、{川底|かわぞこ}が{全部|ぜんぶ}{見|み}えることもあります。'})
reading = ('Två grannar i rymden', [
 'Månen är jordens närmaste granne i rymden, och den påverkar oss varje dag. Månen drar i havet, och därför stiger och sjunker vattnet två gånger per dygn. När vattnet står lågt kallas det ebb, och när det står högt kallas det flod. I Östersjön märks det knappt, men vid Atlanten kan skillnaden vara flera meter.',
 'En klar natt lyser månen upp landskapet. Men månsken är inte eget ljus: det är solljus som månen skickar tillbaka. På själva månen finns varken luft eller vatten, bara grått damm, stenar och kratrar. Därför säger man ibland att en plats på jorden där ingenting växer ser ut som ett månlandskap.',
 'Mars är planeten efter jorden, räknat från solen. Den kallas den röda planeten, eftersom marken innehåller järn som har rostat. På Mars blåser det ofta, och ibland kan en dammstorm täcka hela planeten i flera veckor.',
 'Mars har också den största kanjonen i solsystemet. Den är ungefär fyra tusen kilometer lång och på vissa ställen sju kilometer djup. Längst i norr och längst i söder ligger en vit iskalott av is och frusen koldioxid. Den blir större på vintern och mindre på sommaren.',
 'I dag är Mars torr och kall, men så har det inte alltid varit. Bilder från Mars visar gamla flodbäddar och stenar som har formats av rinnande vatten. Forskarna tror därför att det för länge sedan fanns floder och sjöar på planeten. En viktig fråga är om det också fanns liv där.'],
 [ch('q1', 'detail', 'Vad är ebb?', ['När vattnet står lågt', 'När vattnet står högt', 'Ljuset från månen', 'Damm på Mars'],
     'När vattnet står lågt kallas det ebb, och när det står högt kallas det flod.', '{水|みず}が{低|ひく}いときを「ebb（{干潮|かんちょう}）」、{高|たか}いときを「flod（{満潮|まんちょう}）」と{言|い}います。'),
  tf('q2', 'detail', 'Månsken är ljus som månen själv gör.', False,
     'Men månsken är inte eget ljus: det är solljus som månen skickar tillbaka.', '{月明|つきあ}かりは{月|つき}{自身|じしん}の{光|ひかり}ではなく、{月|つき}が{反射|はんしゃ}した{太陽|たいよう}の{光|ひかり}です。'),
  ch('q3', 'detail', 'Varför kallas Mars den röda planeten?', ['Marken innehåller järn som har rostat', 'Den är mycket varm', 'Den ligger nära solen', 'Det finns mycket vatten där'],
     'Den kallas den röda planeten, eftersom marken innehåller järn som har rostat.', '{地面|じめん}に{錆|さ}びた{鉄|てつ}が{含|ふく}まれているので、「{赤|あか}い{惑星|わくせい}」と{呼|よ}ばれます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Efter branden såg skogen ut som ett …”', ['månlandskap', 'månsken', 'flodbädd', 'ebb'],
     'Därför säger man ibland att en plats på jorden där ingenting växer ser ut som ett månlandskap.', '{何|なに}も{育|そだ}たない{場所|ばしょ}は「månlandskap（{月面|げつめん}のような{風景|ふうけい}）」と{言|い}います。'),
  tf('q5', 'inference', 'Forskarna tror att Mars en gång hade vatten som rann.', True,
     'Forskarna tror därför att det för länge sedan fanns floder och sjöar på planeten.', '{研究者|けんきゅうしゃ}は、{昔|むかし}の{火星|かせい}には{川|かわ}や{湖|みずうみ}があったと{考|かんが}えています。')])
conv = ('Ni pratar om månen, Mars och resor i rymden.',
 ['Har du sett ebb och flod vid havet? Var?', 'Vad tycker du om att gå ut i månsken?',
  'Skulle du vilja resa till Mars? Varför eller varför inte?', 'Varför tror du att forskare letar efter vatten på Mars?'])
fd(165, 'manen-och-mars', 'Månen och Mars', '{月|つき}と{火星|かせい}',
   'Lär dig förklara hur månen påverkar havet, beskriva hur det ser ut på månen och på Mars och förstå varför forskare tror att det en gång fanns vatten på Mars.',
   '{月|つき}が{海|うみ}にどう{影響|えいきょう}するかを{説明|せつめい}し、{月|つき}と{火星|かせい}の{様子|ようす}を{描写|びょうしゃ}し、{火星|かせい}にかつて{水|みず}があったと{研究者|けんきゅうしゃ}が{考|かんが}える{理由|りゆう}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'rymden'])
