import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.kontring.1', defSv='Ett snabbt försök att göra mål direkt efter att man har tagit bollen från det andra laget.',
    explanation={'sv': 'En kontring börjar när ett lag tar bollen i försvar och snabbt springer mot det andra lagets mål, innan motståndarna hinner tillbaka. Ordet är vanligt i handboll, fotboll och innebandy. Man säger att ett lag ”går i kontring” eller ”gör mål på kontring”. När det andra lagets försvar redan står på plats spelar man lugnare: laget passar runt bollen och väntar på ett bra läge.',
                 'ja': '「kontring」は、ディフェンスでボールを{奪|うば}ったチームが、{相手|あいて}が{戻|もど}る{前|まえ}にすばやく{相手|あいて}のゴールへ{向|む}かう{攻撃|こうげき}です。ハンドボール、サッカー、フロアボールでよく{使|つか}います。「går i kontring（{速攻|そっこう}をかける）」「gör mål på kontring（{速攻|そっこう}で{点|てん}を{取|と}る）」と{言|い}います。{相手|あいて}の{守備|しゅび}がすでに{整|ととの}っているときは、もっと{落|お}ち{着|つ}いてプレーし、ボールを{回|まわ}しながらいいチャンスを{待|ま}ちます。'})
fix('s.motståndare.2', explanation={'sv': 'I den här betydelsen är en motståndare den man möter i en match, ett spel eller en strid. I en berättelse kan huvudpersonens motståndare vara en elak person, men också en vän eller en släkting.',
    'ja': 'この{意味|いみ}の「motståndare」は、{試合|しあい}やゲーム、{戦|たたか}いで{向|む}き{合|あ}う{相手|あいて}です。{物語|ものがたり}では、{主人公|しゅじんこう}の{相手|あいて}は{意地悪|いじわる}な{人|ひと}のこともあれば、{友|とも}だちや{親戚|しんせき}のこともあります。'})
fix('s.uppvisning.1', defSv='Ett tillfälle när man visar upp vad man har lärt sig för andra som tittar på.',
    defJa='{習|なら}ったことを、{見|み}に{来|き}た{人|ひと}たちに{見|み}せる{催|もよお}し。')

reading = ('Nytt från idrottsklubben', [
 'Hej alla medlemmar! Här kommer veckans nyheter från klubben.',
 'Judo: På lördag är det gradering för vuxna. Den som har tränat hela terminen kan gå upp en grad och få ett nytt bälte. Kom i god tid och ta med din träningspartner, så att ni kan värma upp tillsammans.',
 'På söndag har vi en uppvisning i sporthallen. Två gäster från Japan visar sumo och berättar om sporten. Det är inte bara styrka som räknas, säger de, utan också balans och snabbhet. Alla är välkomna att titta, och barnen får prova på en mjuk matta efteråt.',
 'Padel: Nu har vi fått två nya padelbanor bakom klubbhuset. Varje torsdag finns en kurs för nybörjare. Där lär du dig bland annat att slå en lobb över en motståndare som står nära nätet.',
 'Handboll: Vårt damlag vann med fem mål i helgen. Tre av målen kom på kontringar efter snabba passningar. Nästa match spelas hemma på onsdag. Kom och heja!',
 ], [
  ch('q1', 'detail', 'Vad kan man få på graderingen?', ['En högre grad och ett nytt bälte', 'En ny padelbana', 'En plats i damlaget', 'En resa till Japan'],
     'Den som har tränat hela terminen kan gå upp en grad och få ett nytt bälte.', 'ずっと{練習|れんしゅう}してきた{人|ひと}は{級|きゅう}が{上|あ}がり、{新|あたら}しい{帯|おび}をもらえます。'),
  tf('q2', 'detail', 'Gästerna från Japan säger att bara styrka räknas i sumo.', False,
     'Det är inte bara styrka som räknas, säger de, utan också balans och snabbhet.', '{力|ちから}だけでなく、バランスと{速|はや}さも{大切|たいせつ}だと{言|い}っています。'),
  ch('q3', 'usage', 'När slår man en lobb i padel?', ['När motståndaren står nära nätet', 'När bollen ligger på marken', 'När matchen är slut', 'När man värmer upp'],
     'Där lär du dig bland annat att slå en lobb över en motståndare som står nära nätet.', 'ロブは、ネットの{近|ちか}くにいる{相手|あいて}の{頭|あたま}の{上|うえ}を{越|こ}えるように{打|う}ちます。'),
  ch('q4', 'usage', 'Hur gjorde damlaget tre av sina mål?', ['På kontringar efter snabba passningar', 'På långa lobbar', 'Med fasthållningar', 'På sista sekunden'],
     'Tre av målen kom på kontringar efter snabba passningar.', '{三点|さんてん}は、すばやいパスからの{速攻|そっこう}で{取|と}りました。'),
  tf('q5', 'inference', 'Man behöver inte vara medlem i judo för att titta på uppvisningen.', True,
     'Alla är välkomna att titta, och barnen får prova på en mjuk matta efteråt.', 'デモンストレーションは{誰|だれ}でも{見|み}に{来|き}ていいと{書|か}いてあります。'),
 ])
conv = ('Ni läser nyheterna från en idrottsklubb och pratar om vad ni vill gå på.',
 ['Vilken av aktiviteterna skulle du helst vilja gå på? Varför?', 'Har du sett sumo på riktigt eller på tv? Vad tyckte du?', 'Är det viktigt att ha en bra träningspartner? Varför?', 'Har du varit med på en gradering, ett prov eller en uppvisning? Hur kändes det?'])
v2(169, 'trana-tavla-och-ga-upp-i-grad', 'Träna, tävla och gå upp i grad', '{練習|れんしゅう}、{試合|しあい}、そして{昇級|しょうきゅう}',
   'Lär dig förstå nyheter från en idrottsklubb och prata om träning, matcher, graderingar och uppvisningar.',
   'スポーツクラブのお{知|し}らせを{読|よ}んで{理解|りかい}し、{練習|れんしゅう}や{試合|しあい}、{昇級審査|しょうきゅうしんさ}、デモンストレーションについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'kampsport'])
