import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.cellprov.1', defSv='Ett prov från den nedre delen av livmodern som visar om det finns celler som kan bli cancer.',
    explanation={'sv': 'Ett cellprov tas av en barnmorska och visar om det finns förändrade celler i den nedre delen av livmodern, som kan bli cancer om man inte behandlar dem. I Sverige kallas kvinnor mellan 23 och 70 år till cellprov regelbundet. Det går snabbt och är ett viktigt sätt att förebygga cancer.',
                 'ja': '「cellprov」は{助産師|じょさんし}が{行|おこな}う{検査|けんさ}で、{治療|ちりょう}しないとがんになるかもしれない{変化|へんか}した{細胞|さいぼう}が{子宮|しきゅう}の{下|した}の{部分|ぶぶん}（{子宮頸部|しきゅうけいぶ}）にないかを{調|しら}べます。スウェーデンでは23～70{歳|さい}の{女性|じょせい}が{定期的|ていきてき}に{呼|よ}ばれます。すぐに{終|お}わる{検査|けんさ}で、がんを{予防|よぼう}する{大切|たいせつ}な{方法|ほうほう}です。'})
reading = ('En vecka med kontroller', [
 'Karin är 52 år och tycker inte om att gå till vården. Men den här hösten har hon fått tre brev på samma gång. Hon bestämmer sig för att ta allt på en vecka.',
 'På måndagen går hon på en hälsoundersökning som hennes jobb betalar. Hon får väga sig, och sköterskan gör en blodtrycksmätning och tar blodprov. – Det är en vanlig hälsokontroll, säger sköterskan. Blodvärdena får du om en vecka.',
 'På onsdagen är det mammografi. Alla kvinnor i hennes ålder kallas regelbundet, och det kostar inget. – Det är en screening, förklarar sköterskan. Vi undersöker alla, så att vi kan hitta cancer innan den ger symtom.',
 'På torsdagen tar en barnmorska ett cellprov. Det går på några minuter. Karin tänker att det inte var så farligt som hon trodde. Och på fredagen gör hon ett hörseltest, eftersom hon har svårt att höra vad folk säger på möten.',
 'Veckan efter kommer svaren. Alla blodvärden är bra, och hörseln är bara lite sämre än förut. – Nu är jag klar för den här gången, säger Karin till sin man. – Bra, säger han. Men en rutinkontroll om några år behöver du ändå.'],
 [ch('q1', 'detail', 'Vem betalar Karins hälsoundersökning?', ['Hennes jobb', 'Hennes man', 'Hon själv', 'Hennes läkare'],
     'På måndagen går hon på en hälsoundersökning som hennes jobb betalar.', '{健康診断|けんこうしんだん}は{会社|かいしゃ}が{払|はら}います。'),
  ch('q2', 'usage', 'Vad är en screening enligt sköterskan?', ['Man undersöker många för att hitta sjukdom tidigt.', 'Man tittar på en skärm.', 'Man undersöker bara den som är sjuk.', 'Man mäter blodtrycket.'],
     'Vi undersöker alla, så att vi kan hitta cancer innan den ger symtom.', '{症状|しょうじょう}が{出|で}る{前|まえ}にがんを{見|み}つけるため、{全員|ぜんいん}を{調|しら}べることです。'),
  tf('q3', 'detail', 'Cellprovet tar lång tid.', False,
     'Det går på några minuter.', '{数分|すうふん}で{終|お}わります。'),
  tf('q4', 'inference', 'Karin var orolig innan hon gick till barnmorskan.', True,
     'Karin tänker att det inte var så farligt som hon trodde.', '{思|おも}っていたほど{大変|たいへん}ではなかったので、{前|まえ}は{心配|しんぱい}していたと{分|わ}かります。'),
  ch('q5', 'detail', 'Varför gör Karin ett hörseltest?', ['Hon har svårt att höra på möten.', 'Hennes man vill det.', 'Hon har ont i örat.', 'Alla på jobbet måste göra det.'],
     'Och på fredagen gör hon ett hörseltest, eftersom hon har svårt att höra vad folk säger på möten.', '{会議|かいぎ}で{人|ひと}の{話|はなし}が{聞|き}き{取|と}りにくいからです。')],
)
conv = ('Ni pratar om hälsokontroller och om att gå till vården fast man inte är sjuk.',
 ['Brukar du gå på hälsoundersökningar? Hur ofta?', 'Vad tycker du om att väga sig?',
  'Varför tror du att screening är viktigt?', 'Hur fungerar hälsokontroller på jobbet i Japan och i Sverige?'])
v4(53, 'halsoundersokningar', 'Hälsoundersökningar', '{健康診断|けんこうしんだん}',
   'Lär dig förstå vilka kontroller och undersökningar man kallas till i Sverige och berätta om en hälsokontroll.',
   'スウェーデンで{受|う}けるよう{呼|よ}ばれる{検査|けんさ}や{健診|けんしん}が{分|わ}かり、{健康|けんこう}チェックについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hälsa', 'vården'],
   factSources=[('I Sverige kallas kvinnor regelbundet till mammografi, och screeningen är avgiftsfri.', '1177: Mammografi och cellprovtagning', 'årligen')])
