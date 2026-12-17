import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.trädlös.1', examples=[{'sv': 'Slätten är trädlös och blåsig.', 'ja': 'その{平野|へいや}には{木|き}がなく、{風|かぜ}が{強|つよ}いです。'}],
    explanation={'sv': 'Trädlös betyder att det inte växer några träd alls. Högt upp på fjället och på en stor, platt slätt är marken ofta trädlös.',
                 'ja': '「trädlös」は、{木|き}が{一本|いっぽん}も{生|は}えていないという{意味|いみ}です。{山|やま}の{高|たか}いところや、{広|ひろ}くて{平|たい}らな{平野|へいや}では、{木|き}がないことがよくあります。'})
fix('s.remsa.2', defSv='En kort rad med några små bilder som berättar något, till exempel i en tidning.',
    defJa='{新聞|しんぶん}などで、{何|なに}かを{伝|つた}える{数|すう}コマの{小|ちい}さな{絵|え}が{並|なら}んだもの。')
fix('s.skjuta-ut.1',
    examples=[{'sv': 'En smal bit land skjuter ut i havet.', 'ja': '{細|ほそ}い{陸地|りくち}が{海|うみ}に{突|つ}き{出|で}ています。'},
              {'sv': 'Taket sköt ut en bit över trappan.', 'ja': '{屋根|やね}が{階段|かいだん}の{上|うえ}に{少|すこ}し{張|は}り{出|だ}していました。'}],
    explanation={'sv': 'När något skjuter ut går det längre ut än det som finns runt omkring. Man säger att en bit land skjuter ut i havet, eller att en klippa eller ett tak skjuter ut. Verbet skjuta betyder annars att man skjuter med ett vapen eller att man trycker något framför sig.',
                 'ja': '「skjuta ut」は、{周|まわ}りより{外|そと}に{出|で}ているという{意味|いみ}です。{陸地|りくち}が{海|うみ}に{突|つ}き{出|で}ている、{岩|いわ}や{屋根|やね}が{張|は}り{出|だ}しているなどと{言|い}います。「skjuta」だけだと、{銃|じゅう}で{撃|う}つ、または{何|なに}かを{前|まえ}に{押|お}すという{意味|いみ}になります。'},
    frame={'subject': 'Halvön', 'complement': 'i havet'})

reading = ('En resa i Skåne', [
 'Hassan är guide i Skåne. – Vet ni att Sverige och Norge ligger på en stor halvö? frågar han turisterna. – Spanien och Portugal ligger också på en halvö, och Korea är en halvö mellan Kina och Japan.',
 'Bussen kör genom södra Skåne. Utanför fönstret ser de vidsträckta fält med säd. Landet är platt och nästan trädlöst. – Här finns några av Sveriges bästa jordar, säger Hassan.',
 'Sedan kommer de till Falsterbonäset. Det är en halvö som smalnar av närmast fastlandet. Där grävde man Falsterbokanalen under andra världskriget, så att båtarna slipper en lång omväg runt spetsen. – Ett näs är en smal remsa land som förbinder två större stycken land, säger Hassan.',
 'Nästa dag åker gruppen till Kullaberg längre norrut. Där ser de hur ett högt berg skjuter ut i havet, och längst ut står en fyr. Mellan klipporna finns smala klyftor, och några i gruppen klättrar försiktigt ner i en av dem.',
 'På kvällen sover gruppen i en stuga vid havet. – I morgon åker vi in i inlandet och ser på skog och sjöar, säger Hassan.',
 ], [
  ch('q1', 'detail', 'Vilket av de här länderna ligger på en halvö enligt Hassan?', ['Spanien', 'Kina', 'Danmark', 'Japan'],
     '– Spanien och Portugal ligger också på en halvö, och Korea är en halvö mellan Kina och Japan.', 'ハッサンによると、スペインとポルトガルも{半島|はんとう}にあります。'),
  ch('q2', 'detail', 'Hur ser landet ut i södra Skåne?', ['Platt, med stora fält och nästan inga träd', 'Högt, med många berg', 'Fullt av stora skogar', 'Täckt av sjöar'],
     'Landet är platt och nästan trädlöst.', '{南|みなみ}スコーネは{平|たい}らで、{広|ひろ}い{畑|はたけ}があり、{木|き}がほとんどありません。'),
  ch('q3', 'usage', 'Varför grävde man Falsterbokanalen?', ['Så att båtarna slipper en lång omväg runt spetsen', 'Så att turister kan bada där', 'Så att näset blir bredare', 'Så att man kan köra bil till Danmark'],
     'Där grävde man Falsterbokanalen under andra världskriget, så att båtarna slipper en lång omväg runt spetsen.', '{船|ふね}が{先端|せんたん}を{回|まわ}る{長|なが}い{遠回|とおまわ}りをしなくてすむように、{運河|うんが}を{掘|ほ}りました。'),
  tf('q4', 'detail', 'Vid Kullaberg finns smala klyftor mellan klipporna.', True,
     'Mellan klipporna finns smala klyftor, och några i gruppen klättrar försiktigt ner i en av dem.', 'クッラベリには{岩|いわ}の{間|あいだ}に{狭|せま}い{裂|さ}け{目|め}があります。'),
  tf('q5', 'inference', 'Gruppen har redan varit i inlandet.', False,
     '– I morgon åker vi in i inlandet och ser på skog och sjöar, säger Hassan.', '{内陸|ないりく}に{行|い}くのは{明日|あした}です。'),
 ])
conv = ('Ni pratar om landskap, kuster och resor i Sverige och Japan.',
 ['Vilket landskap tycker du mest om: kust, slätt, berg eller skog?', 'Finns det en halvö eller en udde i Japan som du tycker om?', 'Har du varit i Skåne eller i någon annan del av Sverige?', 'Hur ser landskapet ut där du bor?'])
v2(83, 'skanes-kust-och-slatt', 'Skånes kust och slätt', 'スコーネの{海岸|かいがん}と{平野|へいや}',
   'Lär dig beskriva hur landet ser ut vid kusten och på slätten, och förstå en guide som berättar om halvöar och berg.',
   '{海岸|かいがん}や{平野|へいや}の{地形|ちけい}を{説明|せつめい}し、{半島|はんとう}や{山|やま}について{話|はな}すガイドの{説明|せつめい}がわかるようになります。',
   'B2', reading, conv, tags=['fritid', 'natur', 'geografi'])
