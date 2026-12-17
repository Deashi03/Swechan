import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.inhalator.1',
    defSv='En liten sak som man andas in medicin med, till exempel när man har svårt att andas.',
    defJa='{息|いき}が{苦|くる}しいときなどに、{薬|くすり}を{吸|す}い{込|こ}むための{小|ちい}さな{道具|どうぐ}。',
    explanation={'sv': 'En inhalator är en liten behållare med medicin som man sätter i munnen och andas in. Medicinen går direkt ner i luftvägarna och gör dem bredare, så att det blir lättare att andas. Den som lätt får svårt att andas har ofta en inhalator med sig, till exempel när hon tränar.',
                 'ja': '「inhalator」は{薬|くすり}の{入|はい}った{小|ちい}さな{容器|ようき}で、{口|くち}にくわえて{吸|す}い{込|こ}みます。{薬|くすり}が{直接|ちょくせつ}{気道|きどう}に{届|とど}いて{気道|きどう}を{広|ひろ}げ、{呼吸|こきゅう}が{楽|らく}になります。{息|いき}が{苦|くる}しくなりやすい{人|ひと}は、{運動|うんどう}するときなどによく{持|も}ち{歩|ある}きます。'})
reading = ('En dag på vårdcentralen', [
 'Maria är läkare på en vårdcentral i Umeå. Hennes första patient på måndagen är en ung man som har haft feber i en vecka. Han har ont i pannan och kinderna. Maria tittar i hans svalg och känner på ansiktet. – Du har en inflammation i bihålorna, säger hon.',
 'Sedan kommer en kvinna som sjunger i kör. Hon har varit hes länge. Maria skickar henne till en specialist som ska titta på struphuvudet, där stämbanden sitter.',
 'Efter lunch kommer Nils, som är rökare sedan fyrtio år. Han blir andfådd i trappor. Ett test visar att hans lungkapacitet har blivit mindre. Han får en inhalator och hjälp att sluta röka.',
 'På eftermiddagen handlar det om leder. En äldre kvinna har artros i knäna, och en annan har haft reumatism sedan hon var ung. En löpare har fått ledinflammation i foten efter ett lopp och måste vila några veckor.',
 'Sist frågar en man om en dryck som ska avgifta kroppen. – Det behövs inte, svarar Maria. Det gör levern varje dag, helt gratis.'],
 [ch('q1', 'detail', 'Var har den unga mannen ont?', ['I pannan och kinderna', 'I knäna', 'I foten', 'I magen'],
     'Han har ont i pannan och kinderna.', 'その{若|わか}い{男性|だんせい}は、おでこと{頬|ほお}が{痛|いた}いです。'),
  ch('q2', 'inference', 'Varför ska kvinnan som sjunger i kör träffa en specialist?', ['Hon har varit hes länge.', 'Hon har ont i knäna.', 'Hon röker mycket.', 'Hon har feber.'],
     'Hon har varit hes länge.', '{長|なが}い{間|あいだ}{声|こえ}がかれているので、{声帯|せいたい}のある{喉頭|こうとう}を{専門医|せんもんい}に{見|み}てもらいます。'),
  tf('q3', 'detail', 'Nils kan andas in mer luft nu än förut.', False,
     'Ett test visar att hans lungkapacitet har blivit mindre.', '{検査|けんさ}で、ニルスの{肺活量|はいかつりょう}が{小|ちい}さくなったことが{分|わ}かりました。'),
  tf('q4', 'detail', 'Löparen måste vila några veckor.', True,
     'En löpare har fått ledinflammation i foten efter ett lopp och måste vila några veckor.', 'ランナーは{足|あし}に{関節炎|かんせつえん}を{起|お}こしたので、{数週間|すうしゅうかん}{休|やす}まなければなりません。'),
  ch('q5', 'usage', 'Vad menar Maria när hon säger att levern gör det?', ['Levern tar bort farliga ämnen själv.', 'Levern behöver drycken.', 'Drycken är gratis.', 'Mannen måste gå till en specialist.'],
     'Det gör levern varje dag, helt gratis.', '{肝臓|かんぞう}が{毎日|まいにち}{体|からだ}を{解毒|げどく}しているので、{特別|とくべつ}な{飲|の}み{物|もの}は{必要|ひつよう}ない、という{意味|いみ}です。')])
conv = ('Ni pratar om att gå till läkaren och om vanliga besvär i luftvägar och leder.',
 ['Hur fungerar det att gå till läkaren i Japan och i Sverige?', 'Vad gör du när du har ont i halsen eller i bihålorna?',
  'Vad kan man göra för att lederna ska må bra?', 'Vad tycker du om drycker och produkter som ska avgifta kroppen?'])
v4(133, 'luftvagar-och-leder', 'Luftvägar och leder', '{気道|きどう}と{関節|かんせつ}',
   'Lär dig förstå vad läkaren säger om vanliga besvär i halsen, näsan, lungorna och lederna.',
   'のど・{鼻|はな}・{肺|はい}・{関節|かんせつ}によくある{不調|ふちょう}について、{医者|いしゃ}の{説明|せつめい}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'kroppen'])
