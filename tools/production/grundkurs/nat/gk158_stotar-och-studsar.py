import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.oelastisk-stöt.1', explanation={
    'sv': 'Vid en oelastisk stöt blir en del av rörelseenergin till värme, ljud och skador. Om föremålen fastnar i varandra, är det en helt oelastisk stöt. Summan av rörelsemängden är ändå lika stor före och efter, men det är inte rörelseenergin.',
    'ja': '{非弾性衝突|ひだんせいしょうとつ}では、{運動|うんどう}エネルギーの{一部|いちぶ}が{熱|ねつ}や{音|おと}、{物|もの}のこわれに{変|か}わります。ぶつかった{物|もの}どうしがくっついてしまう{場合|ばあい}は、{完全|かんぜん}な{非弾性衝突|ひだんせいしょうとつ}です。それでも{運動量|うんどうりょう}の{合計|ごうけい}は{衝突|しょうとつ}の{前|まえ}と{後|あと}で{同|おな}じですが、{運動|うんどう}エネルギーは{同|おな}じではありません。'})
fix('s.krocktest.1', defSv='Ett test där man låter en bil krocka för att se hur säker den är.')
fix('s.krockkudde.1', examples=[{'sv': 'Krockkudden skyddade honom vid krocken.', 'ja': 'エアバッグが{衝突|しょうとつ}のときに{彼|かれ}を{守|まも}りました。'}])
fix('s.stötdämpare.1', explanation={
    'sv': 'En stötdämpare gör att en stöt varar längre och blir mjukare. Den består ofta av en fjäder och ett rör med vätska. Alla bilar har stötdämpare vid hjulen.',
    'ja': 'ショックアブソーバーは、{衝撃|しょうげき}が{長|なが}い{時間|じかん}をかけてやわらかく{伝|つた}わるようにする{部品|ぶひん}です。ばねと{液体|えきたい}の{入|はい}った{筒|つつ}でできていることが{多|おお}いです。どの{車|くるま}にも{車輪|しゃりん}のところについています。'})
fix('s.dämpa.1',
    defSv='Göra något svagare eller mindre, till exempel ett ljud, ett ljus eller en effekt.',
    defJa='{音|おと}、{光|ひかり}、{影響|えいきょう}などを、{弱|よわ}くしたり{小|ちい}さくしたりする。',
    examples=[{'sv': 'Skogen dämpar ljudet från vägen.', 'ja': '{森|もり}が{道路|どうろ}からの{音|おと}を{和|やわ}らげます。'},
              {'sv': 'Hon dämpade ljuset innan barnen somnade.', 'ja': '{子|こ}どもたちが{寝|ね}る{前|まえ}に、{彼女|かのじょ}は{明|あ}かりを{暗|くら}くしました。'}],
    explanation={'sv': 'Dämpa betyder att göra något mindre starkt, men inte att ta bort det helt. Man kan dämpa ljud, ljus, oro eller hunger. I naturen säger man att skogar och våtmarker dämpar effekten av mycket regn och av torka, eftersom de håller kvar vatten.',
                 'ja': '「dämpa」は、{何|なに}かを{完全|かんぜん}になくすのではなく、{弱|よわ}くするという{意味|いみ}です。{音|おと}、{光|ひかり}、{不安|ふあん}、{空腹|くうふく}などを「dämpa」できます。{自然|しぜん}については、{森|もり}や{湿地|しっち}が{水|みず}をためておくので、{大雨|おおあめ}や{干|かん}ばつの{影響|えいきょう}を{和|やわ}らげる、と{言|い}います。'},
    frame={'subject': 'Skogen', 'complement': 'ljudet'})
fix('s.rekyl.1',
    examples=[{'sv': 'Rekylen fick kanonen att rulla flera meter bakåt.', 'ja': '{反動|はんどう}で、{大砲|たいほう}は{何|なん}メートルも{後|うし}ろへ{転|ころ}がりました。'},
              {'sv': 'Rekylen från vapnet slog mot axeln.', 'ja': '{銃|じゅう}の{反動|はんどう}が{肩|かた}に{当|あ}たりました。'}],
    explanation={'sv': 'När kulan skjuts framåt trycks vapnet lika mycket bakåt. Det kallas rekyl. Den som skjuter känner rekylen som en stöt mot axeln. Förr måste soldaterna efter varje skott med en kanon rulla tillbaka den till sin plats.',
                 'ja': '{弾|たま}が{前|まえ}に{撃|う}ち{出|だ}されると、{武器|ぶき}は{同|おな}じだけ{後|うし}ろに{押|お}されます。これを「rekyl（{反動|はんどう}）」と{言|い}います。{撃|う}つ{人|ひと}は{反動|はんどう}を{肩|かた}への{衝撃|しょうげき}として{感|かん}じます。{昔|むかし}は{大砲|たいほう}を{一発|いっぱつ}{撃|う}つたびに、{兵士|へいし}が{大砲|たいほう}を{元|もと}の{位置|いち}に{転|ころ}がして{戻|もど}さなければなりませんでした。'})
fix('s.rotation.1',
    defSv='När något snurrar runt, till exempel när jorden snurrar runt en gång på ungefär 24 timmar.',
    defJa='{何|なに}かがくるくる{回|まわ}ること。たとえば{地球|ちきゅう}が{約|やく}24{時間|じかん}で{一回|いっかい}まわること。',
    examples=[{'sv': 'Jordens rotation gör att vi får dag och natt.', 'ja': '{地球|ちきゅう}の{自転|じてん}によって{昼|ひる}と{夜|よる}ができます。'},
              {'sv': 'Jorden behöver ungefär 24 timmar för en hel rotation.', 'ja': '{地球|ちきゅう}が1{回|かい}{自転|じてん}するには、およそ24{時間|じかん}かかります。'}],
    explanation={'sv': 'Rotation betyder att något snurrar runt sin egen mitt. Jorden snurrar runt en gång på ungefär 24 timmar, och det kallas jordens rotation. Rotationen ger oss dag och natt. Den påverkar också vindarna, så att de inte blåser rakt från högtryck till lågtryck.',
                 'ja': '「rotation」は、{何|なに}かが{自分|じぶん}の{中心|ちゅうしん}のまわりを{回|まわ}ることです。{地球|ちきゅう}は{約|やく}24{時間|じかん}で{一回転|いっかいてん}し、これを{地球|ちきゅう}の{自転|じてん}と{言|い}います。{自転|じてん}によって{昼|ひる}と{夜|よる}ができます。また、{風|かぜ}が{高気圧|こうきあつ}から{低気圧|ていきあつ}へまっすぐ{吹|ふ}かないのも{自転|じてん}のためです。'})
reading = ('Stötar och studsar', [
 'När två föremål krockar, kallar man det i fysiken för en stöt. Det finns två sorters stötar. Vid en elastisk stöt studsar föremålen isär, och ingen rörelseenergi går förlorad. Hårda bollar, till exempel i biljard, kommer nära en elastisk stöt.',
 'Vid en oelastisk stöt studsar föremålen inte isär helt. En del av rörelseenergin blir till värme, ljud eller skador. Om två bilar krockar och fastnar i varandra, är det en oelastisk stöt. Men rörelsemängden är lika stor före och efter, både vid elastiska stötar och vid oelastiska stötar.',
 'Bilföretag gör krocktester för att se hur säkra bilarna är. De lär sig hur man kan dämpa en krock. En krockkudde gör att stöten varar längre, så att kraften på kroppen blir mindre. På samma sätt skyddar en hjälm huvudet när man cyklar och ramlar.',
 'Stötdämpare finns på bilar och många cyklar. De tar upp stötar från vägen, så att det känns mjukare att åka. Utan dem skulle bilen studsa upp och ner efter varje hål i vägen.',
 'Samma lagar gäller för vapen. När en kula skjuts framåt, trycks vapnet bakåt med lika stor rörelsemängd. Det kallas rekyl. Och en boll som snurrar studsar inte på samma sätt som en boll utan rotation. Det vet alla som spelar tennis.'],
 [ch('q1', 'detail', 'Vad händer vid en elastisk stöt?', ['Föremålen studsar isär, och ingen rörelseenergi går förlorad', 'Föremålen fastnar i varandra', 'All rörelseenergi blir till värme', 'Föremålen stannar helt'],
     'Vid en elastisk stöt studsar föremålen isär, och ingen rörelseenergi går förlorad.', '{弾性衝突|だんせいしょうとつ}では、{物|もの}どうしが{跳|は}ね{返|かえ}り、{運動|うんどう}エネルギーは{失|うしな}われません。'),
  tf('q2', 'inference', 'Vid en oelastisk stöt är rörelsemängden mindre efter krocken än före.', False,
     'Men rörelsemängden är lika stor före och efter, både vid elastiska stötar och vid oelastiska stötar.', '{非弾性衝突|ひだんせいしょうとつ}でも、{運動量|うんどうりょう}は{衝突|しょうとつ}の{前|まえ}と{後|あと}で{同|おな}じです。'),
  ch('q3', 'detail', 'Varför gör bilföretag krocktester?', ['För att se hur säkra bilarna är', 'För att göra bilarna snabbare', 'För att testa stötdämparna på vägen', 'För att visa bilarna för kunder'],
     'Bilföretag gör krocktester för att se hur säkra bilarna är.', '{車|くるま}がどれだけ{安全|あんぜん}かを{調|しら}べるためです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Man ska ha … på huvudet när man cyklar.”', ['en hjälm', 'en krockkudde', 'en stötdämpare', 'en rekyl'],
     'På samma sätt skyddar en hjälm huvudet när man cyklar och ramlar.', 'ヘルメットは{頭|あたま}を{守|まも}るためにかぶるものです。'),
  tf('q5', 'inference', 'Utan stötdämpare skulle det kännas hårdare att åka bil.', True,
     'De tar upp stötar från vägen, så att det känns mjukare att åka.', 'ショックアブソーバーが{衝撃|しょうげき}をやわらげるので、ないと{乗|の}り{心地|ごこち}が{悪|わる}くなります。')])
conv = ('Ni pratar om stötar och om hur man skyddar sig i trafiken och i sport.',
 ['Använder du hjälm när du cyklar? Varför eller varför inte?', 'Vilka bollar studsar bäst, tycker du? Vilka studsar nästan inte alls?',
  'Tänker du på krocktester när du väljer en bil?', 'Vilka sporter skulle vara farliga utan skydd för kroppen?'])
facts = [
 ('Vid en elastisk stöt bevaras både rörelsemängd och rörelseenergi; vid en oelastisk stöt bevaras rörelsemängden men inte rörelseenergin. Stöten är fullständigt oelastisk när kropparna fastnar i varandra.', 'Nationalencyklopedin, uppslaget ”stöt (fysik)”', 'aldrig'),
 ('Rekyl uppstår eftersom vapnet får lika stor och motriktad rörelsemängd som kulan och krutgaserna. En bolls rotation (skruv) påverkar hur den studsar, vilket utnyttjas i tennis och bordtennis.', 'Nationalencyklopedin, uppslagen ”rekyl” och ”skruv (bollspel)”', 'aldrig'),
 ('Jordens rotation tar ungefär 24 timmar (ett stjärndygn är 23 timmar och 56 minuter).', 'NASA, ”Earth Fact Sheet”', 'aldrig'),
]
gk(158, 'stotar-och-studsar', 'Stötar och studsar', '{衝突|しょうとつ}と{跳|は}ね{返|かえ}り',
   'Lär dig skillnaden mellan elastiska och oelastiska stötar, och hur man dämpar stötar i bilar, på cykeln och i sport.',
   '{弾性衝突|だんせいしょうとつ}と{非弾性衝突|ひだんせいしょうとつ}の{違|ちが}い、そして{車|くるま}や{自転車|じてんしゃ}、スポーツで{衝撃|しょうげき}をどうやわらげるかを{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'mekanik'], factSources=facts)
