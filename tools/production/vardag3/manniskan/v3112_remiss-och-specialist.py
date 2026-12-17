import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.hudläkare.1', examples=[{'sv': 'Hudläkaren tittar på hans torra och röda hud.', 'ja': '{皮膚科医|ひふかい}が{彼|かれ}の{乾燥|かんそう}して{赤|あか}くなった{肌|はだ}を{診|み}ます。'}])
fix('s.fysioterapeut.1', explanation={'sv': 'En fysioterapeut hjälper människor som har ont i leder och muskler eller har svårt att röra sig, till exempel efter en operation. Man får övningar att göra hemma. I Sverige kan man ofta gå till en fysioterapeut utan remiss.', 'ja': '「fysioterapeut」は、{関節|かんせつ}や{筋肉|きんにく}が{痛|いた}む{人|ひと}や、{手術|しゅじゅつ}のあとなどで{動|うご}きにくい{人|ひと}を{助|たす}けます。{家|いえ}でする{運動|うんどう}を{教|おし}えてもらえます。スウェーデンでは、{紹介状|しょうかいじょう}なしで{理学療法士|りがくりょうほうし}にかかれることが{多|おお}いです。'})
reading = ('Vidare till en specialist', [
 'Läkaren på vårdcentralen kan inte hjälpa Sara med hennes torra, röda hud som kliar. – Du behöver träffa en specialist, säger han. Jag skriver en remiss till en hudläkare.',
 'Saras pappa har ont i knät efter en skada. Han blir remitterad till en fysioterapeut som ger honom övningar att göra hemma.',
 'Saras lillebror hör dåligt och ska till en öronläkare. Han har också svårt att säga vissa ljud, så han träffar en logoped varje vecka.',
 'Saras moster är gravid. Hon träffar en barnmorska på en mottagning för gravida, och en gynekolog på sjukhuset. När bebisen kommer får den träffa en barnläkare.',
 'Sara själv har mått dåligt i skolan och har pratat med skolans kurator. Kuratorn tyckte att hon skulle träffa en terapeut också.',
 'Det är lång väntetid till hudläkaren. – Men enligt vårdgarantin ska du få en tid inom 90 dagar, säger mamma. Specialistläkaren ringer redan efter fem veckor.'],
 [ch('q1', 'detail', 'Vart får Sara en remiss?', ['Till en hudläkare', 'Till en öronläkare', 'Till en logoped', 'Till en barnläkare'],
     'Jag skriver en remiss till en hudläkare.', '{医者|いしゃ}は{皮膚科医|ひふかい}への{紹介状|しょうかいじょう}を{書|か}きます。'),
 ch('q2', 'usage', 'Vad betyder det att pappa blir remitterad till en fysioterapeut?', ['Läkaren skickar honom vidare dit', 'Han får välja själv', 'Han måste betala mer', 'Han får vänta ett år'],
     'Han blir remitterad till en fysioterapeut som ger honom övningar att göra hemma.', '「remittera」は、{医者|いしゃ}が{患者|かんじゃ}をほかの{専門家|せんもんか}に{紹介|しょうかい}することです。'),
 tf('q3', 'detail', 'Lillebror träffar en logoped för att han hör dåligt.', False,
     'Han har också svårt att säga vissa ljud, så han träffar en logoped varje vecka.', '{言語聴覚士|げんごちょうかくし}に{会|あ}うのは、{耳|みみ}のためではなく、{発音|はつおん}が{苦手|にがて}だからです。'),
 ch('q4', 'detail', 'Inom hur lång tid ska Sara få en tid enligt vårdgarantin?', ['90 dagar', 'En vecka', 'Ett år', 'Tre dagar'],
     '– Men enligt vårdgarantin ska du få en tid inom 90 dagar, säger mamma.', '{医療保証制度|いりょうほしょうせいど}では、90{日|にち}{以内|いない}に{予約|よやく}がもらえることになっています。'),
 tf('q5', 'inference', 'Sara får vänta kortare än vårdgarantin säger.', True,
     'Specialistläkaren ringer redan efter fem veckor.', '90{日|にち}より{早|はや}く、5{週間|しゅうかん}で{連絡|れんらく}が{来|き}ました。')])
conv = ('Ni pratar om olika sorters vårdpersonal.',
 ['Vilka specialister har du träffat?', 'Behöver man remiss för att träffa en specialist i Japan?', 'Finns det kuratorer i japanska skolor?', 'Hur lång är vårdkön där du bor?'])
v3(112, 'remiss-och-specialist', 'Remiss och specialist', '{紹介状|しょうかいじょう}と{専門医|せんもんい}',
   'Lär dig hur man kommer vidare till rätt specialist i vården, vem som gör vad och hur länge man kan behöva vänta.',
   '{医療|いりょう}で{適切|てきせつ}な{専門家|せんもんか}にかかるにはどうするか、だれが{何|なに}をするか、どのくらい{待|ま}つことがあるかがわかるようになります。',
   'B1', reading, conv, tags=['hälsa', 'vård', 'vårdbesök'],
   factSources=[('Vårdgarantin: besök hos specialist inom 90 dagar efter remiss', '1177, 1177.se/vårdgaranti', 'årligen')])
