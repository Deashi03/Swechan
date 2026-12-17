import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.braxen.1',
    defSv='En hög och platt sötvattensfisk med en brun kropp som glänser lite.',
    defJa='{体|からだ}が{高|たか}くて{平|ひら}たく、{少|すこ}し{光|ひか}る{茶色|ちゃいろ}の{淡水魚|たんすいぎょ}。')
fix('s.spö.1', defSv='En lång och smal pinne som man fiskar med. Den har en tunn tråd med en krok längst ut.')
fix('s.meta.1',
    defSv='Fiska med ett spö, en tunn tråd och en krok med bete, och vänta på att fisken ska ta betet.',
    defJa='{竿|さお}と、{餌|えさ}をつけた{針|はり}のついた{糸|いと}を{使|つか}って、{魚|さかな}が{餌|えさ}に{食|く}いつくのを{待|ま}つ。')
reading = ('Fiskar i sjöar och älvar', [
 'Sverige har nästan hundratusen sjöar, och i dem lever många sorters sötvattensfiskar. En av de vanligaste är abborren. Den är grön med mörka ränder. Abborrar lever ofta i stora grupper.',
 'Gäddan är en stor rovfisk. Den kan bli mer än en meter lång. Gäddan står stilla bland växterna och väntar, och sedan tar den en mört eller en abborre mycket snabbt. Gösen är också en rovfisk. Den trivs i stora sjöar med grumligt vatten, till exempel Mälaren. Mört och braxen är vanliga i nästan alla sjöar.',
 'Öring och röding vill ha rent och kallt vatten. Rödingen lever i djupa sjöar, till exempel i Vättern och i sjöar i fjällen. Laxen föds i en älv, vandrar ut i havet och kommer sedan tillbaka till samma älv för att lägga rom. Av rommen blir det yngel.',
 'Många svenskar tycker om att fiska. Barn metar ofta från en brygga, med lite bete på kroken. Längs kusten och i de största sjöarna, till exempel Vänern, Vättern och Mälaren, får alla fiska med spö gratis. I andra sjöar måste man ofta köpa ett kort för att få fiska.'],
 [ch('q1', 'detail', 'Hur ser abborren ut?', ['Den är grön med mörka ränder', 'Den ser ut som en orm', 'Den har en röd mage', 'Den är hög och platt'],
     'Den är grön med mörka ränder.', 'パーチは{緑色|みどりいろ}で、{黒|くろ}っぽい{縞|しま}があります。'),
  ch('q2', 'detail', 'Hur jagar gäddan?', ['Den står stilla och tar sedan fisken mycket snabbt', 'Den simmar efter fisken i många timmar', 'Den jagar i stora grupper', 'Den äter bara växter'],
     'Gäddan står stilla bland växterna och väntar, och sedan tar den en mört eller en abborre mycket snabbt.', 'じっと{待|ま}ってから、すばやく{魚|さかな}を{捕|と}らえます。'),
  tf('q3', 'detail', 'Rödingen trivs bäst i varmt och grumligt vatten.', False,
     'Öring och röding vill ha rent och kallt vatten.', 'ホッキョクイワナはきれいで{冷|つめ}たい{水|みず}を{好|この}みます。'),
  ch('q4', 'usage', 'Vad gör barnen när de metar från bryggan?', ['De fiskar med spö och bete och väntar.', 'De simmar efter fiskarna.', 'De säljer fisk.', 'De fiskar med stora nät från en båt.'],
     'Barn metar ofta från en brygga, med lite bete på kroken.', '「meta」は{竿|さお}と{餌|えさ}を{使|つか}って、{魚|さかな}がかかるのを{待|ま}つ{釣|つ}りです。'),
  tf('q5', 'inference', 'Man får fiska med spö gratis i Vänern.', True,
     'Längs kusten och i de största sjöarna, till exempel Vänern, Vättern och Mälaren, får alla fiska med spö gratis.', 'ヴェーネルン{湖|こ}のような{大|おお}きな{湖|みずうみ}では、{竿|さお}での{釣|つ}りは{無料|むりょう}です。')])
conv = ('Ni pratar om fiskar i sjöar och älvar och om att fiska.',
 ['Har du metat någon gång? Vad fick du?', 'Vilka sötvattensfiskar äter man i ditt land?', 'Vilken fisk tycker du är godast?', 'Skulle du vilja fiska i en sjö i fjällen?'])
v4(62, 'sotvattensfiskar', 'Sötvattensfiskar', '{淡水魚|たんすいぎょ}',
   'Lär dig känna igen de vanligaste fiskarna i svenska sjöar och älvar, förstå hur laxen vandrar och prata om att meta och fiska.',
   'スウェーデンの{湖|みずうみ}や{川|かわ}によくいる{魚|さかな}を{見分|みわ}けられるようになり、サケがどのように{回遊|かいゆう}するかを{理解|りかい}し、{釣|つ}りについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'natur'],
   factSources=[('Sverige har nära 100 000 sjöar som är större än en hektar.', 'SMHI Kunskapsbanken, ”Sveriges sjöar”', 'aldrig'), ('Abborren är en av de vanligaste fiskarna i svenska sjöar och känns igen på mörka tvärband. Gäddan jagar från bakhåll bland vattenväxter och kan bli över en meter lång. Gösen trivs i näringsrika, grumliga sjöar som Mälaren och Hjälmaren.', 'SLU Artdatabanken; Nationalencyklopedin, ”abborre”, ”gädda”, ”gös”', 'aldrig'), ('Rödingen lever i kalla, djupa och klara sjöar, bland annat Vättern och fjällsjöar; öringen kräver rent, syrerikt och kallt vatten.', 'SLU Artdatabanken; Havs- och vattenmyndigheten', 'aldrig'), ('Laxen leker i rinnande vatten, vandrar ut i havet och återvänder i regel till sin hemälv för att leka.', 'Havs- och vattenmyndigheten, ”Lax”', 'aldrig'), ('Fritt handredskapsfiske (till exempel med spö) gäller längs kusterna och i Vänern, Vättern, Mälaren, Hjälmaren och Storsjön; i andra vatten krävs oftast fiskekort.', 'Havs- och vattenmyndigheten, ”Fritt fiske”', 'årligen')])
