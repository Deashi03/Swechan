import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När naturen behöver skydd', [
 'En miljöskada är en skada på mark, vatten, luft, djur eller växter. Den kan hända av misstag, men ibland är den ett brott. Den som med flit eller av slarv släpper ut olja i en sjö eller gräver ner farligt avfall kan dömas för miljöbrott. Då blir det en sak för polisen och domstolen, och straffet kan bli böter eller fängelse.',
 'Mindre fel hanteras på ett annat sätt. Om ett företag till exempel glömmer att lämna en rapport i tid, kan det få betala en miljösanktionsavgift. Avgiften måste betalas även om ingen ville göra fel. Det ska löna sig att följa reglerna.',
 'Ett annat sätt att skydda miljön är att skydda platser. Sverige var först i Europa med att inrätta nationalparker, redan för mer än hundra år sedan. I dag finns det många sorters skyddade områden, till exempel nationalparker, naturreservat och fågelskyddsområden.',
 'Skyddet kan också gälla något mycket litet. Stenmurar och alléer i jordbrukslandskapet har biotopskydd, eftersom många växter och insekter lever där. Ett naturminne är ett enda föremål, till exempel ett flera hundra år gammalt träd eller ett stort stenblock. Många mycket gamla ekar i Sverige är naturminnen.',
 'Varje område har sina egna regler. I ett fågelskyddsområde är det ofta tillträdesförbud på våren och sommaren, när fåglarna lägger ägg och har ungar. Till varje naturreservat finns också en skötselplan. Den säger hur naturen ska tas om hand, till exempel om man ska låta kor beta eller låta skogen vara i fred.'],
 [ch('q1', 'detail', 'Vad kan straffet bli för ett miljöbrott?', ['Böter eller fängelse', 'Bara en varning', 'En skötselplan', 'Ett tillträdesförbud'],
     'Då blir det en sak för polisen och domstolen, och straffet kan bli böter eller fängelse.', '{警察|けいさつ}と{裁判所|さいばんしょ}の{問題|もんだい}になり、{罰|ばつ}は{罰金|ばっきん}か{懲役|ちょうえき}になることがあります。'),
  tf('q2', 'detail', 'Ett företag måste bara betala en miljösanktionsavgift om det ville göra fel.', False,
     'Avgiften måste betalas även om ingen ville göra fel.', 'だれも{違反|いはん}するつもりがなくても、{課徴金|かちょうきん}は{払|はら}わなければなりません。'),
  ch('q3', 'usage', 'Vilket är ett exempel på ett naturminne?', ['Ett mycket gammalt träd', 'En stor nationalpark', 'En lång stenmur', 'Ett fågelskyddsområde'],
     'Ett naturminne är ett enda föremål, till exempel ett flera hundra år gammalt träd eller ett stort stenblock.', '{天然記念物|てんねんきねんぶつ}は、{何百年|なんびゃくねん}も{生|い}きた{木|き}や{大|おお}きな{岩|いわ}など、{一|ひと}つのものです。'),
  tf('q4', 'inference', 'Man får alltid gå in i ett fågelskyddsområde.', False,
     'I ett fågelskyddsområde är det ofta tillträdesförbud på våren och sommaren, när fåglarna lägger ägg och har ungar.', '{鳥獣保護区|ちょうじゅうほごく}では、{春|はる}と{夏|なつ}は{立入禁止|たちいりきんし}になることがよくあります。'),
  ch('q5', 'inference', 'Varför har stenmurar och alléer biotopskydd?', ['Många växter och insekter lever där', 'De är mycket gamla byggnader', 'Bönderna vill ha dem', 'De skyddar mot vind'],
     'Stenmurar och alléer i jordbrukslandskapet har biotopskydd, eftersom många växter och insekter lever där.', '{石垣|いしがき}や{並木|なみき}には{多|おお}くの{植物|しょくぶつ}や{昆虫|こんちゅう}がすんでいるので、{保護|ほご}されています。')])
conv = ('Ni pratar om naturskydd och om vad som händer när någon skadar miljön.',
 ['Har du besökt en nationalpark eller ett naturreservat? Vad fanns där?', 'Finns det träd eller stenar i Japan som är skyddade?',
  'Hur hårt ska man straffa miljöbrott, tycker du?', 'Är det rätt att man inte får gå in i vissa områden? Varför?'])
fd(516, 'miljobrott-och-skyddad-natur', 'Miljöbrott och skyddad natur', '{環境犯罪|かんきょうはんざい}と{自然保護|しぜんほご}',
   'Lär dig förklara skillnaden mellan ett miljöbrott och en avgift för ett mindre fel, och beskriva hur och varför natur skyddas i Sverige.',
   '{環境犯罪|かんきょうはんざい}と{小|ちい}さな{違反|いはん}への{課徴金|かちょうきん}の{違|ちが}いを{説明|せつめい}し、スウェーデンで{自然|しぜん}がどのように、なぜ{保護|ほご}されているかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['miljö', 'naturskydd'])
