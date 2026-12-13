import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.ta-ställning.1', usageNote={'sv': 'Ta ställning är att bestämma vad man tycker i en fråga. Man tar ställning till något, eller tar ställning för eller mot något.',
    'ja': '「ta ställning」は、ある{問題|もんだい}について{自分|じぶん}の{考|かんが}えを{決|き}めることです。「ta ställning till（〜について{態度|たいど}を{決|き}める）」「ta ställning för/mot（〜に{賛成|さんせい}／{反対|はんたい}の{立場|たちば}をとる）」と{言|い}います。'})

reading = ('Varför började kriget?', [
 'På ett seminarium i historia ska en grupp studenter diskutera en svår fråga: Varför började första världskriget år 1914? Läraren vill att de ska ha en dialog, alltså ett samtal där alla lyssnar på varandra och försöker förstå varandra. Ingen behöver ta ställning direkt.',
 'Jonas börjar. Han menar att Tyskland bar hela skulden. Maria tycker att det är en för svartvit bild. – Före kriget handlade mycket om maktbalansen i Europa, säger hon. De stora länderna gick ihop i två grupper, så att ingen skulle bli för stark. När två länder började kriga följde därför de andra med.',
 'Det finns tydliga meningsskiljaktigheter i gruppen. Läraren ber alla att förklara sin tankegång steg för steg. Hon påminner dem också om att hålla isär två frågor: vad som hände och vem som bär skulden. Den första frågan handlar om fakta, den andra om värderingar.',
 'Ali har läst brev från den tiden. Han berättar att många soldater åkte ut i kriget i tron att det skulle vara slut till jul. Så blev det inte. Kriget varade i mer än fyra år, och miljontals människor dog.',
 'Efter seminariet säger Jonas att han vill ompröva sin åsikt. – Jag var inte särskilt fördomsfri när vi började, säger han. Nu ser jag att frågan är svårare än jag trodde.',
 ], [
 ch('q1', 'detail', 'Vad är en dialog enligt texten?', ['Ett samtal där alla lyssnar och försöker förstå varandra', 'Ett tal av läraren', 'Ett brev från kriget', 'En fråga med ett rätt svar'],
    'Läraren vill att de ska ha en dialog, alltså ett samtal där alla lyssnar på varandra och försöker förstå varandra.',
    '「dialog」とは、{全員|ぜんいん}が{互|たが}いに{耳|みみ}を{傾|かたむ}け、{理解|りかい}しようとする{会話|かいわ}のことです。'),
 ch('q2', 'inference', 'Varför tycker Maria att Jonas bild är för svartvit?', ['Han ser bara ett land som skyldigt', 'Han talar för länge', 'Han vet inget om kriget', 'Han tror att kriget var bra'],
    'Han menar att Tyskland bar hela skulden.',
    'ヨナスはドイツだけに{責任|せきにん}があると{考|かんが}えていて、{白|しろ}か{黒|くろ}かの{見方|みかた}をしているからです。'),
 tf('q3', 'detail', 'Soldaterna trodde att kriget skulle bli mycket långt.', False,
    'Han berättar att många soldater åkte ut i kriget i tron att det skulle vara slut till jul.',
    '{多|おお}くの{兵士|へいし}は、クリスマスまでには{終|お}わると{思|おも}って{戦争|せんそう}に{行|い}きました。'),
 ch('q4', 'usage', 'Vilka två frågor ska studenterna hålla isär?', ['Vad som hände och vem som bär skulden', 'Tyskland och Sverige', 'Brev och böcker', 'Krig och fred'],
    'Hon påminner dem också om att hålla isär två frågor: vad som hände och vem som bär skulden.',
    '「{何|なに}が{起|お}きたか」と「{誰|だれ}に{責任|せきにん}があるか」を{区別|くべつ}するように{言|い}われています。'),
 tf('q5', 'inference', 'Jonas ser annorlunda på frågan efter seminariet.', True,
    'Efter seminariet säger Jonas att han vill ompröva sin åsikt.',
    'ヨナスは{自分|じぶん}の{意見|いけん}を{見直|みなお}したいと{言|い}っています。'),
 ])
conv = ('Ni har en dialog om en fråga där ni inte tycker likadant.',
 ['När har du omprövat en åsikt efter ett samtal?', 'Hur kan man vara fördomsfri när man redan har en stark åsikt?',
  'Varför är det viktigt att hålla isär fakta och värderingar?', 'Vilka frågor om historien ser man olika på i Japan och i Sverige?'])
fo(47, 'dialog-och-meningsskiljaktigheter', 'Dialog och meningsskiljaktigheter', '{対話|たいわ}と{意見|いけん}の{相違|そうい}',
   'Lär dig diskutera en svår historisk fråga med andra, förklara hur du tänker och lyssna på dem som tycker annorlunda.',
   '{難|むずか}しい{歴史|れきし}の{問|と}いについて{他|ほか}の{人|ひと}と{話|はな}し{合|あ}い、{自分|じぶん}の{考|かんが}えを{説明|せつめい}し、{違|ちが}う{意見|いけん}の{人|ひと}の{話|はなし}に{耳|みみ}を{傾|かたむ}けられるようになります。',
   'B2', reading, conv, tags=['filosofi', 'samtal', 'historia'])
