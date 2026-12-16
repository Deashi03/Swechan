import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Kenjis nya träningsprogram', [
 'Efter fyra månader på gymmet får Kenji ett eget träningsprogram av Sara, som nu är hans personliga tränare. Det har två pass i veckan: på måndagar tränar han överkroppen och på torsdagar underkroppen. Varje pass tar ungefär en timme.',
 'Varje övning står på en egen rad. Bredvid står hur många set och hur många repetitioner han ska göra, till exempel bänkpress: tre set med åtta till tolv repetitioner. Mellan seten vilar han en eller två minuter.',
 'På måndagskvällen visar Kenji sitt gymkort och går till omklädningsrummet. Han byter om till träningskläder och tar fram träningsprogrammet i mobilen. – Om du klarar tolv repetitioner i alla tre seten kan du öka vikten nästa gång, har Sara sagt.',
 'På torsdagen gör han utfallssteg för första gången. Sara står bredvid och tittar på hans teknik. – Ta ett längre steg och håll ryggen rak, säger hon. Med rätt teknik blir övningen lättare, och risken att skada knäna blir mindre.',
 'På lördagar går han på gruppträning. Instruktören Johan leder cirkelträning med tio stationer. Vid varje station gör man en övning i fyrtio sekunder, och sedan går man vidare till nästa.',
 'Kenji tycker om att träna i grupp. – Det är som i skolan i Japan, säger han. Alla gör samma sak samtidigt, och man vill inte vara den som slutar först.',
 ], [
  ch('q1', 'detail', 'Vad tränar Kenji på torsdagar?', ['Underkroppen', 'Överkroppen', 'Kondition', 'Rörlighet'],
     'Det har två pass i veckan: på måndagar tränar han överkroppen och på torsdagar underkroppen.', '{木曜日|もくようび}は{下半身|かはんしん}を{鍛|きた}えます。'),
  ch('q2', 'usage', 'Vad betyder ”tre set med åtta till tolv repetitioner”?', ['Man gör övningen åtta till tolv gånger, vilar, och gör så tre gånger', 'Man gör tre övningar på tio minuter', 'Man tränar tre dagar i tio veckor', 'Man gör tio olika övningar tre gånger i veckan'],
     'Mellan seten vilar han en eller två minuter.', '8〜12{回|かい}の{動作|どうさ}を1セットとして、{休|やす}みをはさんで3セット{行|おこな}うという{意味|いみ}です。'),
  ch('q3', 'detail', 'När får Kenji öka vikten?', ['När han klarar tolv repetitioner i alla tre seten', 'Efter varje pass', 'När Sara är där', 'När han har haft gymkort i ett år'],
     '– Om du klarar tolv repetitioner i alla tre seten kan du öka vikten nästa gång, har Sara sagt.', '3セットすべてで12{回|かい}できたら、{次|つぎ}は{重|おも}さを{増|ふ}やせます。'),
  ch('q4', 'usage', 'Vad tittar Sara på när Kenji gör utfallssteg?', ['Hur han gör rörelsen', 'Hur mycket han väger', 'Vilka kläder han har', 'Hur länge han vilar'],
     'Sara står bredvid och tittar på hans teknik.', 'サラはケンジのフォーム、つまり{動作|どうさ}のやり{方|かた}を{見|み}ています。'),
  tf('q5', 'inference', 'Kenji tycker att det är tråkigt att träna med andra.', False,
     'Kenji tycker om att träna i grupp.', 'ケンジはグループでトレーニングするのが{好|す}きです。'),
 ])
conv = ('Ni pratar om hur ett träningspass kan se ut och om att träna själv eller i grupp.',
 ['Hur ser ett vanligt träningspass ut för dig?', 'Tränar du helst efter ett program, eller gör du det du har lust med?', 'Vad är bra med en personlig tränare? Vad är mindre bra?', 'Tycker du om gruppträning, eller tränar du hellre ensam?'])
v2(130, 'traningspass-och-set', 'Träningspass och set', 'トレーニングとセット',
   'Lär dig förstå ett träningsprogram och berätta hur ett pass på gymmet eller i en grupp går till.',
   'トレーニングメニューを{理解|りかい}し、ジムやグループでのトレーニングがどのように{進|すす}むかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'träning', 'hälsa'])
