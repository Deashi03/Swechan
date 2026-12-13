import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.valuta.1', defSv='De pengar som används i ett land, till exempel kronor eller yen.',
    defJa='クローナや{円|えん}など、ある{国|くに}で{使|つか}われるお{金|かね}。')
fix('s.fjällkedja.1', explanation={
    'sv': 'En fjällkedja är en bergskedja med fjäll, alltså höga berg i Norden där inga träd växer högt upp. Den stora fjällkedjan på den skandinaviska halvön kallas Skanderna eller bara fjällkedjan. Den går från södra Norge hela vägen upp till de norra delarna av Norge, och Sveriges högsta berg Kebnekaise ligger där.',
    'ja': '「fjällkedja」は、{北欧|ほくおう}の{森林限界|しんりんげんかい}より{高|たか}い{山|やま}（fjäll）が{連|つら}なった{山脈|さんみゃく}です。スカンジナビア{半島|はんとう}の{大|おお}きな{山脈|さんみゃく}は「Skanderna（スカンジナビア{山脈|さんみゃく}）」または{単|たん}に「fjällkedjan」と{呼|よ}ばれます。ノルウェー{南部|なんぶ}からノルウェーの{北|きた}の{端|はし}まで{続|つづ}き、スウェーデンでいちばん{高|たか}いケブネカイセ{山|さん}もここにあります。'})
fix('s.fjord.1', explanation={
    'sv': 'En fjord är en lång och smal vik av havet som går långt in i landet mellan höga berg. Fjordar bildades när glaciärer under istiden grävde ut djupa dalar och havet sedan fyllde dalarna. De mest kända fjordarna finns i Norge, men det finns också fjordar i Sverige, till exempel i Bohuslän.',
    'ja': '「fjord（フィヨルド）」は、{高|たか}い{山|やま}の{間|あいだ}を{陸|りく}の{奥|おく}まで{入|はい}りこんだ、{細長|ほそなが}い{海|うみ}の{入|い}り{江|え}です。{氷河期|ひょうがき}に{氷河|ひょうが}が{深|ふか}い{谷|たに}をけずり、そこに{海|うみ}が{入|はい}ってできました。{最|もっと}も{有名|ゆうめい}なのはノルウェーのフィヨルドですが、スウェーデンのブーヒュースレーンなどにもあります。'})
reading = ('Norden – fjäll, sjöar och öar', [
 'Norden består av fem länder: Sverige, Norge, Danmark, Finland och Island. Dessutom hör Färöarna, Grönland och Åland till Norden. Nordborna har mycket gemensamt, och svenska liknar de andra nordiska språken i Norge och Danmark.',
 'Längs gränsen mellan Norge och Sverige går en lång fjällkedja. På Norges västkust har havet gått långt in mellan fjällen och bildat djupa fjordar. Danmark är tvärtom mycket flackt. Det högsta stället i landet är bara ungefär 170 meter över havet.',
 'Sverige och Finland har stora barrskogar och tusentals sjöar. Finland är så sjörikt att det ofta kallas de tusen sjöarnas land. Utanför Stockholm och Åbo ligger stora skärgårdar med många öar.',
 'De nordiska länderna har inte samma valuta. I Sverige, Norge, Danmark och Island betalar man med kronor, men det är inte samma pengar. Finland är det enda av de fem nordiska länderna som har euro.',
 'Den norra delen av Norden ligger så långt norrut att solen inte går ner mitt i sommaren. Då kan man se midnattssolen. Längst i norr kommer solen i stället inte upp alls på flera veckor på vintern.'],
 [ch('q1', 'detail', 'Vilket nordiskt land är mycket flackt?', ['Danmark', 'Norge', 'Island', 'Sverige'],
     'Danmark är tvärtom mycket flackt.', 'デンマークはとても{平|たい}らな{国|くに}です。'),
  ch('q2', 'detail', 'Vilken valuta har Finland?', ['Euro', 'Kronor', 'Yen', 'Samma som Sverige'],
     'Finland är det enda av de fem nordiska länderna som har euro.', 'フィンランドは、{北欧|ほくおう}5か{国|こく}の{中|なか}で{唯一|ゆいいつ}ユーロを{使|つか}っている{国|くに}です。'),
  tf('q3', 'inference', 'Man betalar med samma pengar i Sverige och Norge.', False,
     'I Sverige, Norge, Danmark och Island betalar man med kronor, men det är inte samma pengar.', 'どちらも「クローナ（クローネ）」ですが、{違|ちが}う{通貨|つうか}です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Finland har väldigt många sjöar. Det är ett … land.”', ['sjörikt', 'flackt', 'litet', 'glesbefolkat'],
     'Finland är så sjörikt att det ofta kallas de tusen sjöarnas land.', '{湖|みずうみ}がたくさんあるので「sjörikt（{湖|みずうみ}の{多|おお}い）」です。'),
  tf('q5', 'inference', 'Fjordarna i Norge finns där havet har gått in mellan höga fjäll.', True,
     'På Norges västkust har havet gått långt in mellan fjällen och bildat djupa fjordar.', 'フィヨルドは、{海|うみ}が{高|たか}い{山|やま}の{間|あいだ}に{入|はい}りこんでできたものです。')])
conv = ('Ni pratar om Norden och om naturen i era länder.',
 ['Vilket nordiskt land skulle du helst vilja resa till? Varför?', 'Har du sett en fjord, en skärgård eller ett fjäll?',
  'Finns det en natur i ditt land som liknar Nordens?', 'Vilken valuta har ditt land, och hur betalar du oftast?'])
facts = [
 {'text': 'Norden består av Danmark, Finland, Island, Norge och Sverige samt de självstyrande områdena Färöarna, Grönland och Åland.', 'source': 'Nordiska rådet och Nordiska ministerrådet, norden.org', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 {'text': 'Den skandinaviska fjällkedjan, Skanderna, går längs Skandinaviska halvön, och Norges västkust har många djupa fjordar. Danmarks högsta naturliga punkt, Møllehøj, är ungefär 171 meter över havet.', 'source': 'Encyclopaedia Britannica, ”Scandinavian Mountains”; Geodatastyrelsen (Danmark)', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 ('Sverige (SEK), Norge (NOK), Danmark (DKK) och Island (ISK) har egna kronor; Finland har euro sedan 1999 (sedlar och mynt sedan 2002).', 'Europeiska centralbanken; Sveriges riksbank', 'årligen'),
 ('Norr om polcirkeln går solen inte ner vid midsommar (midnattssol), och längst i norr är solen under horisonten i flera veckor mitt i vintern (polarnatt).', 'SMHI, ”Midnattssol och polarnatt”', 'aldrig'),
]
gk(238, 'lander-och-landskap-i-norden', 'Länder och landskap i Norden', '{北欧|ほくおう}の{国|くに}と{風景|ふうけい}',
   'Lär dig vilka länder som hör till Norden, hur landskapen skiljer sig åt och vad som är lika och olika mellan de nordiska länderna.',
   '{北欧|ほくおう}にどの{国|くに}が{含|ふく}まれるか、{風景|ふうけい}がどう{違|ちが}うか、そして{北欧|ほくおう}の{国々|くにぐに}の{共通点|きょうつうてん}と{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'geografi', 'europa'], factSources=facts)
