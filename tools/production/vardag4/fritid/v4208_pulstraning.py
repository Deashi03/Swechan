import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Karin och pulsklockan', [
 'Karin har fått en pulsklocka i födelsedagspresent. Klockan visar hur många slag per minut hjärtat slår, både när hon vilar och när hon tränar. På morgonen ligger hennes vilopuls på 58.',
 'Klockan delar in pulsen i fem pulszoner. Den lägsta zonen är lugn och lågintensiv, och den högsta ligger nära maxpulsen. För att få veta sin maxpuls gör Karin ett konditionstest på löpband, där hon springer tills hon inte orkar mer.',
 'Karin blir förvånad över resultatet: hon har nästan alltid sprungit för fort. På de flesta pass har pulsen legat högt, och hon har varit andfådd hela tiden. Tränaren på gymmet ger henne ett råd: ”Spring de flesta passen lugnt, i en låg pulszon. Kör högintensiv träning en eller två gånger i veckan.”',
 'Nu springer Karin pass med olika intensitet. De lugna passen känns nästan för lätta. På onsdagar har hon ett tröskelpass, och på fredagar springer hon intervaller. Då har hon ett pulsband runt bröstet, eftersom det mäter pulsen mer exakt än klockan. Efter varje pass stretchar hon på en träningsmatta i vardagsrummet.',
 'På vårdcentralen mäter en sjuksköterska hennes hjärtfrekvens, och de pratar om träning. ”Det låter bra”, säger sjuksköterskan. ”Vuxna rekommenderas att röra sig 150 till 300 minuter i veckan med måttlig intensitet, och pulshöjande träning är bra för konditionen. Men lyssna också på kroppen, inte bara på klockan.”',
 ],
 [
  ch('q1', 'detail', 'Vad var Karins vilopuls på morgonen?', ['58 slag per minut', '150 slag per minut', '190 slag per minut', '300 slag per minut'],
     'På morgonen ligger hennes vilopuls på 58.', '{朝|あさ}の{安静時心拍数|あんせいじしんぱくすう}は58でした。'),
  ch('q2', 'cause', 'Varför gjorde Karin ett konditionstest?', ['För att få veta sin maxpuls', 'För att få en ny klocka', 'För att hon var sjuk', 'För att vinna ett lopp'],
     'För att få veta sin maxpuls gör Karin ett konditionstest på löpband …', '{最大心拍数|さいだいしんぱくすう}を{知|し}るためです。'),
  ch('q3', 'usage', 'Vad är lågintensiv träning?', ['Lugn träning med låg puls', 'Mycket hård träning', 'Träning utan klocka', 'Träning tidigt på morgonen'],
     'Den lägsta zonen är lugn och lågintensiv …', '{心拍数|しんぱくすう}の{低|ひく}い、{楽|らく}なトレーニングです。'),
  tf('q4', 'detail', 'Karin har ett pulsband när hon springer intervaller.', True,
     'Då har hon ett pulsband runt bröstet …', 'インターバルのときは{心拍|しんぱく}センサーをつけます。'),
  tf('q5', 'inference', 'Tränaren tycker att Karin ska springa alla pass hårt.', False,
     '”Spring de flesta passen lugnt, i en låg pulszon.”', 'ほとんどの{練習|れんしゅう}はゆっくり{走|はし}るように{言|い}っています。'),
 ])
conv = ('Ni pratar om puls, intensitet och om att mäta sin träning.',
 ['Vet du ungefär vad din vilopuls är?', 'Tränar du hellre med eller utan pulsklocka? Varför?', 'Vilken sorts träning gör dig andfådd?', 'Vad tycker du om att mäta allt med klockor och appar?'])
fs = [{'text': 'Vuxna rekommenderas att vara fysiskt aktiva 150–300 minuter i veckan med måttlig intensitet.', 'source': '1177, ”Fysisk aktivitet – all rörelse räknas” (bygger på Folkhälsomyndighetens riktlinjer från 2021; kontrollerat via webbsökning)', 'checked': '2026-11-27', 'recheck': 'årligen'}]
v4(208, 'pulstraning', 'Pulsträning', '{心拍|しんぱく}トレーニング',
   'Du lär dig att prata om träning efter puls: hur man mäter pulsen, vad pulszoner är och hur man skiljer lugn träning från hård.',
   '{心拍数|しんぱくすう}を{目安|めやす}にしたトレーニングについて{話|はな}せるようになります。{心拍数|しんぱくすう}の{測|はか}り{方|かた}、{心拍|しんぱく}ゾーンとは{何|なに}か、そして{楽|らく}なトレーニングときついトレーニングの{見分|みわ}け{方|かた}を{学|まな}びます。',
   'B2', reading, conv, tags=['sport', 'träning', 'kropp'], factSources=fs)
