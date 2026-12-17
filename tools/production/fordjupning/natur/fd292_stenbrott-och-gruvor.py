import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.schakt.2', explanation={'sv': 'Ett schakt i en gruva är en djup gång som går rakt ner, ofta flera hundra meter. Genom schaktet åker gruvarbetarna ner med en hiss, och malmen hissas upp. Från schaktet går det sedan gångar åt sidorna. Ordet används också om ett långt hål som man gräver vid en utgrävning.',
 'ja': '{鉱山|こうざん}の「schakt（{立坑|たてこう}）」は、まっすぐ{下|した}へ{続|つづ}く{深|ふか}い{通路|つうろ}で、{深|ふか}さが{何百|なんびゃく}メートルにもなることがあります。{鉱山|こうざん}で{働|はたら}く{人|ひと}はエレベーターで{下|お}り、{鉱石|こうせき}は{上|うえ}へ{運|はこ}び{上|あ}げられます。{立坑|たてこう}から{横|よこ}に{坑道|こうどう}がのびています。{発掘|はっくつ}のときに{掘|ほ}る{細長|ほそなが}い{穴|あな}も「schakt」と{言|い}います。'})
reading = ('Sten och malm ur berget', [
 'Sverige har länge levt av sitt berg. På många ställen finns stenbrott, där man tar upp sten för att bygga hus, vägar och gator. Förr gjorde stenhuggare det mesta för hand. De högg ut stora block och formade dem till trappor och gatsten. I Bohuslän fanns det många stenbrott, och granit därifrån skickades till hela Europa.',
 'För att ta upp malm, alltså sten med metall i, bygger man gruvor. En gruva kan ligga djupt under jorden. Då går ett schakt rakt ner i berget, och från schaktet går gruvgångar åt sidorna. Gruvarbetarna åker ner med en hiss och arbetar långt under marken. I gruvan i Kiruna tar man upp järnmalm mer än tusen meter under marken.',
 'Om malmen ligger nära ytan kan man i stället göra ett dagbrott, ett stort öppet hål i marken. Ett av de största i Europa ligger nära Gällivare, där man tar upp koppar. Ett dagbrott är billigare att arbeta i, men det förändrar landskapet mycket.',
 'Både i stenbrott och i gruvor måste man spränga berget. Förr gjorde man det med krut, men det var farligt och svårt att styra. På 1860-talet tog Alfred Nobel fram dynamit, ett sprängämne som var mindre farligt att hantera. Dynamiten gjorde honom rik, och pengarna gick senare till Nobelpriset. I dag använder man andra sprängämnen, men tanken är densamma.',
 'Gamla gruvor kan också vara viktiga för historien. Falu gruva i Dalarna gav koppar i ungefär tusen år och blev ett världsarv år 2001. I dag kan besökare gå ner i de gamla gruvgångarna och se hur gruvarbetarna levde och arbetade.'],
 [ch('q1', 'detail', 'Hur arbetade stenhuggare förr?', ['De gjorde det mesta för hand', 'De körde hissar i gruvor', 'De tog fram nya sprängämnen', 'De arbetade bara i dagbrott'],
     'Förr gjorde stenhuggare det mesta för hand.', '{昔|むかし}の{石工|いしく}は、ほとんどの{作業|さぎょう}を{手|て}で{行|おこな}っていました。'),
  tf('q2', 'detail', 'Från schaktet går gruvgångar åt sidorna.', True,
     'Då går ett schakt rakt ner i berget, och från schaktet går gruvgångar åt sidorna.', '{立坑|たてこう}が{岩|いわ}の{中|なか}をまっすぐ{下|した}へのび、そこから{横|よこ}に{坑道|こうどう}が{続|つづ}いています。'),
  ch('q3', 'inference', 'När kan man göra ett dagbrott i stället för en gruva under jorden?', ['När malmen ligger nära ytan', 'När malmen ligger mycket djupt', 'När gruvan är ett världsarv', 'När man inte har några sprängämnen'],
     'Om malmen ligger nära ytan kan man i stället göra ett dagbrott, ett stort öppet hål i marken.', '{鉱石|こうせき}が{地表|ちひょう}の{近|ちか}くにあれば、{露天掘|ろてんぼ}りの{採掘場|さいくつじょう}を{作|つく}ることができます。'),
  ch('q4', 'usage', 'Vad betyder det att spränga berget?', ['Få berget att gå sönder i bitar', 'Bygga en hiss i berget', 'Mäta hur djupt berget är', 'Måla en bild på berget'],
     'Både i stenbrott och i gruvor måste man spränga berget.', '{採石場|さいせきじょう}でも{鉱山|こうざん}でも、{岩|いわ}を{爆破|ばくは}して{砕|くだ}く{必要|ひつよう}があります。'),
  tf('q5', 'inference', 'Dynamit var farligare att hantera än krut.', False,
     'På 1860-talet tog Alfred Nobel fram dynamit, ett sprängämne som var mindre farligt att hantera.', 'ノーベルが{作|つく}ったダイナマイトは、{火薬|かやく}より{安全|あんぜん}に{扱|あつか}える{爆薬|ばくやく}でした。')])
conv = ('Ni pratar om gruvor, sten och vad man tar ur berget.',
 ['Finns det gruvor eller stenbrott där du kommer ifrån?', 'Skulle du vilja arbeta som gruvarbetare? Varför eller varför inte?',
  'Vilka världsarv har du besökt eller vill du besöka?', 'Vad är bra och dåligt med ett stort dagbrott nära en stad?'])
fd(292, 'stenbrott-och-gruvor', 'Stenbrott och gruvor', '{採石場|さいせきじょう}と{鉱山|こうざん}',
   'Lär dig beskriva hur man tar upp sten och malm ur berget, i stenbrott, gruvor under jorden och dagbrott, och varför sprängämnen behövs.',
   '{採石場|さいせきじょう}、{地下|ちか}の{鉱山|こうざん}、{露天掘|ろてんぼ}りで{石|いし}や{鉱石|こうせき}をどう{取|と}り{出|だ}すか、そしてなぜ{爆薬|ばくやく}が{必要|ひつよう}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'gruvor'])
