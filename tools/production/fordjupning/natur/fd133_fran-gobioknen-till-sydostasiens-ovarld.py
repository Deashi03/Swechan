import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.Eldringen.1', explanation={
 'sv': 'Eldringen är ett långt bälte runt Stilla havet, från Sydamerika via Alaska och Japan till Indonesien och Nya Zeeland. Där möts jordens plattor, och därför finns där de flesta av jordens aktiva vulkaner. Man säger också Stilla havets eldring.',
 'ja': '{環太平洋火山帯|かんたいへいようかざんたい}は、{南|みなみ}アメリカからアラスカ、{日本|にほん}を{通|とお}ってインドネシアやニュージーランドまで、{太平洋|たいへいよう}を{取|と}り{巻|ま}く{長|なが}い{帯|おび}です。ここでは{地球|ちきゅう}のプレートがぶつかり{合|あ}うので、{世界|せかい}の{活火山|かつかざん}の{多|おお}くがここにあります。'})
reading = ('Från öken till övärld', [
 'Asien är en mycket stor världsdel, och naturen är mycket olika i norr och i söder. Längst i norr, på gränsen mellan Mongoliet och Kina, ligger Gobiöknen. Där finns mest sten och grus, inte så mycket sand. På sommaren kan det vara hett, men på vintern är det mycket kallt.',
 'Från öknarna i norr blåser vinden med sig fin, gul jord. Den kallas löss, och i norra Kina finns stora områden med den. Gula floden rinner genom de här områdena och för med sig så mycket löss att vattnet blir gulbrunt. Det är därför floden har fått sitt namn. Jorden längs floden är bördig, och där har människor odlat i tusentals år.',
 'Längre söderut i Kina blir klimatet varmare och fuktigare. Där växer stora skogar av bambu. Bambu är en växt med hårda, tomma stammar, och den växer mycket snabbt.',
 'Söder om Kina ligger Sydostasien. Det består av två delar: fastlandet med till exempel Thailand och Vietnam, och en stor övärld. Indonesien har omkring 17 000 öar och Filippinerna över 7 000. Ekvatorn går genom Indonesien, och klimatet är tropiskt. Det är varmt hela året, men under regntiden regnar det nästan varje dag.',
 'Många av öarna ligger i Eldringen, ett bälte runt Stilla havet där jordens plattor möts. Därför finns det många vulkaner, och jordbävningar är vanliga. Mellan Malaysia och Sumatra ligger Malackasundet. Det är en av världens viktigaste vägar för fartyg mellan Indiska oceanen och Stilla havet.'],
 [ch('q1', 'detail', 'Hur ser marken ut i Gobiöknen?', ['Mest sten och grus', 'Mest sand', 'Mest skog', 'Mest bördig jord'],
     'Där finns mest sten och grus, inte så mycket sand.', 'ゴビ{砂漠|さばく}には、{砂|すな}よりも{石|いし}や{砂利|じゃり}が{多|おお}いです。'),
  ch('q2', 'inference', 'Varför är vattnet i Gula floden gulbrunt?', ['Floden för med sig mycket löss', 'Det växer bambu i vattnet', 'Det regnar mycket under regntiden', 'Floden rinner genom Gobiöknen'],
     'Gula floden rinner genom de här områdena och för med sig så mycket löss att vattnet blir gulbrunt.', '{黄河|こうが}はたくさんの{黄土|こうど}を{運|はこ}ぶので、{水|みず}が{黄色|きいろ}っぽい{茶色|ちゃいろ}になります。'),
  tf('q3', 'usage', 'Man kan säga att Indonesien och Filippinerna är en del av en stor övärld.', True,
     'Det består av två delar: fastlandet med till exempel Thailand och Vietnam, och en stor övärld.', '{東南|とうなん}アジアは{大陸|たいりく}の{部分|ぶぶん}と、{大|おお}きな{島々|しまじま}の{世界|せかい}からできています。'),
  tf('q4', 'detail', 'I Indonesien är det bara varmt under regntiden.', False,
     'Det är varmt hela året, men under regntiden regnar det nästan varje dag.', '{一年中|いちねんじゅう}{暑|あつ}く、{雨季|うき}にはほとんど{毎日|まいにち}{雨|あめ}が{降|ふ}ります。'),
  ch('q5', 'detail', 'Vad är Malackasundet?', ['En viktig väg för fartyg', 'En vulkan i Eldringen', 'En stor öken', 'En flod i norra Kina'],
     'Det är en av världens viktigaste vägar för fartyg mellan Indiska oceanen och Stilla havet.', 'インド{洋|よう}と{太平洋|たいへいよう}を{結|むす}ぶ、{世界|せかい}でもっとも{重要|じゅうよう}な{船|ふね}の{通|とお}り{道|みち}の{一|ひと}つです。')])
conv = ('Ni pratar om naturen i olika delar av Asien.',
 ['Vilken del av Asien skulle du helst vilja resa till? Varför?', 'Har du varit i ett tropiskt land under regntiden? Hur var det?',
  'Vad används bambu till i Japan?', 'Varför tror du att människor har bott längs stora floder i tusentals år?'])
fd(133, 'fran-gobioknen-till-sydostasiens-ovarld', 'Från Gobiöknen till Sydostasiens övärld', 'ゴビ{砂漠|さばく}から{東南|とうなん}アジアの{島々|しまじま}まで',
   'Lär dig beskriva hur olika naturen är i Asien, från öknar och floder i norr till de tropiska öarna i söder.',
   'アジアの{自然|しぜん}が、{北|きた}の{砂漠|さばく}や{川|かわ}から{南|みなみ}の{熱帯|ねったい}の{島々|しまじま}までどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'asien'])
