import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.spänna-ögonen-i.1',
    explanation={'sv': 'Att spänna ögonen i någon är starkare än att bara titta länge. Man tittar rakt in i den andras ögon utan att titta bort, så att hen känner sig liten. Lärare och föräldrar gör det ibland för att få barn att vara tysta. Det kan också vara ett sätt att visa att man inte är rädd.',
                 'ja': '「spänna ögonen i」は、ただ{長|なが}く{見|み}るよりも{強|つよ}い{表現|ひょうげん}です。{目|め}をそらさずに{相手|あいて}の{目|め}をまっすぐ{見|み}すえるので、{相手|あいて}は{小|ちい}さくなったように{感|かん}じます。{先生|せんせい}や{親|おや}が{子|こ}どもを{静|しず}かにさせるためにすることがあります。{怖|こわ}くないことを{示|しめ}す{方法|ほうほう}にもなります。'},
    usageNote={'sv': 'Spänna ögonen i är ett verb och används nästan alltid om en arg eller allvarlig blick. Glo är vardagligt och oartigt, och man gör det ofta utan att vara arg.',
                'ja': 'spänna ögonen i は{動詞|どうし}で、ほとんどいつも{怒|おこ}った{目|め}や{真剣|しんけん}な{目|め}について{使|つか}います。glo（じろじろ{見|み}る）はくだけた{失礼|しつれい}な{言|い}い{方|かた}で、{怒|おこ}っていなくてもすることがよくあります。'},
    synonyms=[{'senseId': 's.stirra.1', 'relation': 'near'}, {'senseId': 's.blänga.1', 'relation': 'near'},
              {'senseId': 's.bister.1', 'relation': 'related'}, {'senseId': 's.genomträngande.1', 'relation': 'related'}])
reading = ('En andra chans', [
 'I våras lovade Johan att göra sin del av ett stort projekt. Men han gjorde det inte, och han ljög för gruppen om det. När sanningen kom fram raserade lögnen allt förtroende. Kollegorna kände misstro mot honom.',
 'Förtroende går lätt sönder. Det tar lång tid att bygga upp, men det kan försvinna på en dag. Johan ville vinna tillbaka kollegornas förtroende, men hur?',
 'Det första Johan gjorde var att räcka ut handen. Han bad om förlåtelse och lovade att bli bättre. Men chefen spände ögonen i honom. – Om du inte ändrar något är det bara tomma ord, sa hon. Du måste visa i handling att du har förändrats.',
 'Johan fick en andra chans, lite på prov. Han var konsekvent: han gjorde alltid det han hade lovat, och han berättade direkt när något gick fel. Den öppenheten gjorde att hans trovärdighet växte.',
 'Efter ett halvår kunde gruppen gräva ner stridsyxan. Det blev en nystart för gruppen. Hans kollega Kenji tänkte att det går att återupprätta förtroende, men det kräver tid. Nu kan alla gå vidare.'],
 [ch('q1', 'inference', 'Varför kände kollegorna misstro mot Johan?', ['Han hade ljugit om projektet.', 'Han kom alltid för sent.', 'Han var ny på jobbet.', 'Han pratade för mycket.'],
     'Men han gjorde det inte, och han ljög för gruppen om det.', 'ヨハンがプロジェクトのことでグループにうそをついたからです。'),
  ch('q2', 'detail', 'Vad sa chefen till Johan?', ['Att han måste visa i handling att han har förändrats', 'Att han måste sluta', 'Att allt var glömt', 'Att han skulle byta grupp'],
     'Du måste visa i handling att du har förändrats.', '{変|か}わったことを{行動|こうどう}で{示|しめ}さなければならない、と{言|い}いました。'),
  ch('q3', 'usage', 'Vad betyder ”tomma ord” i texten?', ['Löften som inte följs av handling', 'Ord som ingen förstår', 'Ord utan bokstäver', 'Tysta ord'],
     '– Om du inte ändrar något är det bara tomma ord, sa hon.', '{行動|こうどう}がともなわない、{口先|くちさき}だけの{約束|やくそく}のことです。'),
  tf('q4', 'detail', 'Johan berättade direkt när något gick fel.', True,
     'Han var konsekvent: han gjorde alltid det han hade lovat, och han berättade direkt när något gick fel.', 'ヨハンは{何|なに}かがうまくいかないと、すぐに{報告|ほうこく}しました。'),
  tf('q5', 'inference', 'Det gick snabbt att återupprätta förtroendet.', False,
     'Efter ett halvår kunde gruppen gräva ner stridsyxan.', '{仲直|なかなお}りできるまでに{半年|はんとし}かかりました。')])
conv = ('Ni pratar om hur man bygger upp förtroende igen efter ett svek.',
 ['Hur kan man vinna tillbaka någons förtroende?', 'Skulle du ge en vän en andra chans efter en lögn?',
  'Varför är det svårare att bygga upp förtroende än att rasera det?', 'Finns det ett uttryck som gräva ner stridsyxan på japanska?'])
v3(177, 'ateruppratta-fortroende', 'Återupprätta förtroende', '{信頼|しんらい}を{取|と}り{戻|もど}す',
   'Lär dig prata om hur förtroende går sönder och hur man kan få det tillbaka genom att visa i handling att man har ändrat sig.',
   '{信頼|しんらい}がどう{崩|くず}れるか、そして{変|か}わったことを{行動|こうどう}で{示|しめ}して{信頼|しんらい}を{取|と}り{戻|もど}す{方法|ほうほう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'konflikt', 'kommunikation'])
