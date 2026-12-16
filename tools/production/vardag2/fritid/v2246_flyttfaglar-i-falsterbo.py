import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.sträck.1', examples=[
    {'sv': 'I dag var det ett stort sträck av gäss över sjön.', 'ja': '{今日|きょう}は{湖|みずうみ}の{上|うえ}をガンの{大|おお}きな{群|む}れが{渡|わた}っていきました。'},
    {'sv': 'Vid stranden kunde vi se sträcket av ejdrar hela morgonen.', 'ja': '{浜辺|はまべ}では、{朝|あさ}のあいだずっとホンケワタガモの{渡|わた}りが{見|み}られました。'}])
fix('s.vinterkvarter.1', defSv='Platsen där soldater stannade och bodde under vintern, när det inte var krig.',
    defJa='{戦|たたか}わない{冬|ふゆ}の{間|あいだ}、{兵士|へいし}たちがとどまって{過|す}ごした{場所|ばしょ}。',
    examples=[{'sv': 'Soldaterna gick i vinterkvarter i november.', 'ja': '{兵士|へいし}たちは11{月|がつ}に{冬営地|とうえいち}に{入|はい}りました。'},
              {'sv': 'Soldaterna låg i vinterkvarter i en liten stad.', 'ja': '{兵士|へいし}たちは{小|ちい}さな{町|まち}で{冬営|とうえい}していました。'}])

reading = ('Höst i Falsterbo', [
 'En morgon i september åker Ali till Falsterbo, längst ner i Skåne. Han har hört att det är en av de bästa platserna i Europa för att se flyttfåglar.',
 'Många fåglar som flyttar söderut vill inte flyga långt över öppet hav. Därför samlas de vid Falsterbo innan de flyger över till Danmark. I dag är det ett stort sträck av småfåglar, och högt uppe sträcker grupper av gäss mot söder.',
 'På fågelstationen sätter Karin en liten ring med ett nummer på en ung rödhakes ben. – Om någon hittar den i Spanien eller Frankrike får vi veta mer om dess flyttväg, säger hon.',
 'Karin berättar att svalorna övervintrar i Afrika, söder om Sahara. Tranorna har sitt vinterkvarter i Spanien och Frankrike. Stannfåglar som talgoxen och domherren flyttar inte alls, utan stannar i Sverige hela vintern.',
 '– Men på våren kommer flyttfåglarna tillbaka, säger Karin. Lärkan kommer först, och sedan kommer tranorna och storkarna. Ali bestämmer sig för att komma tillbaka i april.',
 ], [
  ch('q1', 'inference', 'Varför samlas så många fåglar vid Falsterbo?', ['De vill inte flyga långt över öppet hav.', 'Det finns mycket mat där.', 'Det är varmt där på hösten.', 'De bygger bo där.'],
     'Många fåglar som flyttar söderut vill inte flyga långt över öppet hav.', '{多|おお}くの{鳥|とり}は{広|ひろ}い{海|うみ}の{上|うえ}を{長|なが}く{飛|と}びたくないので、ファルステルボに{集|あつ}まります。'),
  ch('q2', 'usage', 'Varför sätter Karin en ring på fågelns ben?', ['För att lära sig mer om dess flyttväg', 'För att fågeln ska bli större', 'För att den inte ska flyga bort', 'För att kunna sälja den'],
     '– Om någon hittar den i Spanien eller Frankrike får vi veta mer om dess flyttväg, säger hon.', '{渡|わた}りのルートについてもっと{知|し}るためです。'),
  ch('q3', 'detail', 'Var övervintrar svalorna?', ['I Afrika, söder om Sahara', 'I Spanien', 'I Sverige', 'I Danmark'],
     'Karin berättar att svalorna övervintrar i Afrika, söder om Sahara.', 'ツバメはサハラ{砂漠|さばく}より{南|みなみ}のアフリカで{越冬|えっとう}します。'),
  tf('q4', 'detail', 'Talgoxen är en flyttfågel som flyger söderut på hösten.', False,
     'Stannfåglar som talgoxen och domherren flyttar inte alls, utan stannar i Sverige hela vintern.', 'シジュウカラは{留鳥|りゅうちょう}で、{渡|わた}りをしません。'),
  tf('q5', 'detail', 'Lärkan kommer tillbaka före tranorna.', True,
     'Lärkan kommer först, och sedan kommer tranorna och storkarna.', 'ヒバリが{最初|さいしょ}に{戻|もど}り、そのあとツルとコウノトリが{来|き}ます。'),
 ])
conv = ('Ni pratar om flyttfåglar och om tecken på att årstiderna byts.',
 ['Vilket är ditt första vårtecken?', 'Har du sett tranor eller gäss som flyttar?', 'Varför tror du att vissa fåglar flyttar och andra stannar?', 'Finns det flyttfåglar som kommer till ditt hemland på vintern?'])
v2(246, 'flyttfaglar-i-falsterbo', 'Flyttfåglar i Falsterbo', 'ファルステルボの{渡|わた}り{鳥|どり}',
   'Lär dig berätta varför många fåglar flyttar på hösten, vart de flyger och vilka fåglar som stannar i Sverige hela året.',
   'なぜ{多|おお}くの{鳥|とり}が{秋|あき}に{渡|わた}るのか、どこへ{飛|と}んでいくのか、どの{鳥|とり}が{一年中|いちねんじゅう}スウェーデンにとどまるのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'fåglar'],
   factSources=[('Falsterbonäset i sydvästra Skåne är en av Europas bästa platser för att se höstflyttning; många fåglar samlas där för att slippa en lång flygning över öppet hav.', 'Falsterbo fågelstation, ”Sträckräkning – metodik”', 'aldrig'),
                ('Ladusvalan övervintrar i Afrika söder om Sahara. Tranor som häckar i Sverige övervintrar främst i Spanien och Frankrike.', 'BirdLife Sverige, ”Ladusvala”, ”Trana”', 'aldrig'),
                ('Sånglärkan kommer tidigt på våren och räknas som ett vårtecken.', 'BirdLife Sverige, ”Sånglärka”', 'aldrig')])
