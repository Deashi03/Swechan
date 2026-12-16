import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kärnfusion.1', explanation={
 'sv': 'Vid kärnfusion slås två lätta kärnor, till exempel väte, ihop till en tyngre kärna, och då frigörs mycket energi. Det är så solen och stjärnorna får sin energi. Det motsatta, när en tung kärna delas, används i dagens kärnkraftverk. Forskare försöker bygga kraftverk med kärnfusion, men det är mycket svårt, eftersom det krävs en temperatur på mer än 100 miljoner grader.',
 'ja': '{核融合|かくゆうごう}では、{水素|すいそ}などの{二|ふた}つの{軽|かる}い{原子核|げんしかく}がくっついて{重|おも}い{原子核|げんしかく}になり、{大|おお}きなエネルギーが{出|で}ます。{太陽|たいよう}や{星|ほし}はこうしてエネルギーを{得|え}ています。{重|おも}い{原子核|げんしかく}が{分|わ}かれる{逆|ぎゃく}の{反応|はんのう}は、{今|いま}の{原子力発電所|げんしりょくはつでんしょ}で{使|つか}われています。{研究者|けんきゅうしゃ}は{核融合|かくゆうごう}の{発電所|はつでんしょ}をつくろうとしていますが、1{億度|おくど}{以上|いじょう}の{温度|おんど}が{必要|ひつよう}なので、とても{難|むずか}しいのです。'})
fix('s.GPS.1', defSv='Ett system som visar var man är med hjälp av signaler från rymden. Också en liten apparat som använder systemet.',
 defJa='{宇宙|うちゅう}からの{信号|しんごう}を{使|つか}って{現在地|げんざいち}を{示|しめ}すしくみ。また、それを{使|つか}う{小|ちい}さな{機械|きかい}。')
fix('s.solstorm.1', explanation={
 'sv': 'En solstorm börjar med ett stort utbrott på solen. Partiklarna når jorden efter ett eller några dygn. Då kan man se norrsken längre söderut än vanligt, men solstormen kan också störa radio, GPS och elen. Därför håller forskare hela tiden koll på solen, ungefär som man följer vädret.',
 'ja': '「solstorm」は、{太陽|たいよう}の{大|おお}きな{爆発|ばくはつ}から{始|はじ}まります。{粒子|りゅうし}は{一日|いちにち}から{数日|すうじつ}で{地球|ちきゅう}に{届|とど}きます。そのときはふだんより{南|みなみ}でもオーロラが{見|み}えますが、ラジオやGPS、{電気|でんき}に{影響|えいきょう}が{出|で}ることもあります。そのため、{研究者|けんきゅうしゃ}は{天気|てんき}のように{太陽|たいよう}をいつも{観測|かんそく}しています。'})
reading = ('Solen och de inre planeterna', [
 'Solen är en stjärna, en stor boll av het gas som lyser av sig själv. Den är den himlakropp som betyder mest för oss. Solen är så stor att mer än en miljon jordklot skulle få plats i den. Ljuset från solen tar ungefär åtta minuter till jorden.',
 'Inne i solen är det omkring 15 miljoner grader varmt. Där sker kärnfusion: lätta kärnor av väte slås ihop till helium, och då frigörs mycket energi. Den energin kommer till oss som ljus och värme.',
 'Solens yta är inte lika överallt. Där det är lite kallare syns mörka solfläckar. Antalet solfläckar går upp och ner under ungefär elva år. När det finns många, blir det oftare en solstorm. Då kastar solen ut mängder av partiklar i rymden. När de når jorden kan man se norrsken långt söderut, men de kan också störa radio och GPS.',
 'Närmast solen ligger de fyra inre planeterna: Merkurius, Venus, jorden och Mars. Alla är stenplaneter med en fast yta. Merkurius har nästan ingen atmosfär och är full av kratrar, ungefär som månen. Eftersom det inte finns något väder där, kan kratrarna finnas kvar i miljarder år.',
 'Venus ligger längre från solen än Merkurius, men den är ändå den varmaste planeten. Den har en tjock atmosfär av koldioxid, och växthuseffekten gör att det är över 400 grader vid ytan. På jorden är växthuseffekten svagare. Den gör att det är lagom varmt för liv.'],
 [ch('q1', 'detail', 'Vad händer inne i solen?', ['Lätta kärnor slås ihop och ger energi', 'Tunga kärnor delas', 'Vatten kokar', 'Sten blir till gas'],
     'Där sker kärnfusion: lätta kärnor av väte slås ihop till helium, och då frigörs mycket energi.', '{太陽|たいよう}の{中|なか}では{核融合|かくゆうごう}が{起|お}き、{水素|すいそ}の{原子核|げんしかく}がくっついてヘリウムになり、{大|おお}きなエネルギーが{出|で}ます。'),
  tf('q2', 'detail', 'Solfläckar är varmare än resten av solens yta.', False,
     'Där det är lite kallare syns mörka solfläckar.', '{黒点|こくてん}は、まわりより{少|すこ}し{温度|おんど}が{低|ひく}いところです。'),
  ch('q3', 'inference', 'Varför är Venus varmare än Merkurius?', ['Den har en tjock atmosfär som håller kvar värmen', 'Den ligger närmare solen', 'Den har fler kratrar', 'Den är större än solen'],
     'Den har en tjock atmosfär av koldioxid, och växthuseffekten gör att det är över 400 grader vid ytan.', '{金星|きんせい}には{二酸化炭素|にさんかたんそ}の{厚|あつ}い{大気|たいき}があり、{温室効果|おんしつこうか}で{表面|ひょうめん}は400{度|ど}を{超|こ}えます。'),
  ch('q4', 'usage', 'Vilket ord kan man använda om både solen, månen och jorden?', ['Himlakropp', 'Stenplanet', 'Inre planet', 'Stjärna'],
     'Den är den himlakropp som betyder mest för oss.', '「himlakropp（{天体|てんたい}）」は、{太陽|たいよう}、{月|つき}、{地球|ちきゅう}など{宇宙|うちゅう}にある{大|おお}きなものすべてに{使|つか}えます。'),
  tf('q5', 'inference', 'Under en solstorm kan GPS:en i mobilen visa fel.', True,
     'När de når jorden kan man se norrsken långt söderut, men de kan också störa radio och GPS.', '{太陽嵐|たいようあらし}の{粒子|りゅうし}はGPSを{乱|みだ}すことがあるので、{携帯電話|けいたいでんわ}の{位置|いち}がずれることがあります。')])
conv = ('Ni pratar om solen och planeterna närmast den.',
 ['Har du sett norrsken? Var och när?', 'Vilken av de inre planeterna skulle du helst besöka, och varför?',
  'Vad tycker du om forskningen på kärnfusion som energikälla?', 'Hur märker du växthuseffekten där du bor?'])
fd(22, 'solen', 'Solen', '{太陽|たいよう}',
   'Lär dig förklara varifrån solen får sin energi, vad som händer på solens yta och hur de inre planeterna skiljer sig från varandra.',
   '{太陽|たいよう}がどこからエネルギーを{得|え}ているか、{太陽|たいよう}の{表面|ひょうめん}で{何|なに}が{起|お}きているか、そして{内側|うちがわ}の{惑星|わくせい}がどう{違|ちが}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'solen'])
