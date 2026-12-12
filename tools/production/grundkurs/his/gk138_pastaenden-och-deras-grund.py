import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "filosofi", "filosof", "logik", "vittne", "juridik", "undersöka", "pröva", "spola" och "ljuga" lärs inte ut före modulen.
fix('s.tillräckligt-villkor.1', explanation={'sv': 'Om ett tillräckligt villkor gäller, så gäller också det andra. Om det regnar blir gatan våt. Men gatan kan bli våt på andra sätt också, till exempel när någon häller vatten på den. Därför är regn inte ett nödvändigt villkor för en våt gata.',
    'ja': '{十分条件|じゅうぶんじょうけん}が{成|な}り{立|た}てば、もう{一方|いっぽう}も{成|な}り{立|た}ちます。{雨|あめ}が{降|ふ}れば{道|みち}は{濡|ぬ}れます。しかし、{誰|だれ}かが{水|みず}をまいた{場合|ばあい}など、{他|ほか}の{理由|りゆう}でも{道|みち}は{濡|ぬ}れます。だから{雨|あめ}は、{道|みち}が{濡|ぬ}れるための{必要条件|ひつようじょうけん}ではありません。'})
fix('s.motexempel.1', explanation={'sv': 'Ett motexempel räcker för att visa att ett påstående om ”alla” inte stämmer. Om någon säger att alla djur i havet är fiskar, räcker det att visa en enda val. När man vill visa att en definition inte håller, letar man efter motexempel.',
    'ja': '「すべて」についての{主張|しゅちょう}が{正|ただ}しくないことを{示|しめ}すには、{反例|はんれい}が{一|ひと}つあれば{十分|じゅうぶん}です。「{海|うみ}の{動物|どうぶつ}はすべて{魚|さかな}だ」と{言|い}う{人|ひと}には、クジラを{一頭|いっとう}{示|しめ}せば{足|た}ります。{定義|ていぎ}が{成|な}り{立|た}たないことを{示|しめ}したいときには、{反例|はんれい}を{探|さが}します。'})
fix('s.distinktion.1', examples=[
    {'sv': 'Läraren gör en distinktion mellan att veta och att tro.', 'ja': '{先生|せんせい}は「{知|し}る」ことと「{信|しん}じる」ことを{区別|くべつ}しています。'},
    {'sv': 'Det finns en viktig distinktion mellan att förklara och att ursäkta.', 'ja': '{説明|せつめい}することと{言|い}い{訳|わけ}をすることの{間|あいだ}には、{大切|たいせつ}な{区別|くべつ}があります。'}],
    explanation={'sv': 'Att göra en distinktion betyder att man säger tydligt att två saker är olika, fast de kan se lika ut. Ordet är formellt och vanligt i vetenskap och på universitetet. I vardagen säger man oftare att man skiljer mellan två saker.',
                 'ja': '「distinktion」をするとは、{似|に}て{見|み}えても{二|ふた}つのものは{違|ちが}う、とはっきり{言|い}うことです。かたい{言葉|ことば}で、{学問|がくもん}や{大学|だいがく}でよく{使|つか}われます。ふだんは「skilja mellan（〜を{区別|くべつ}する）」と{言|い}うことが{多|おお}いです。'})
fix('s.utsaga.1', examples=[
    {'sv': 'Forskaren vill veta om utsagan är sann.', 'ja': '{研究者|けんきゅうしゃ}は、その{言明|げんめい}が{正|ただ}しいかどうかを{知|し}りたいと{思|おも}っています。'},
    {'sv': 'Hennes utsaga stämde inte med polisens bilder.', 'ja': '{彼女|かのじょ}の{供述|きょうじゅつ}は、{警察|けいさつ}の{写真|しゃしん}と{合|あ}いませんでした。'}],
    explanation={'sv': 'Utsaga är ett formellt ord för något som någon säger. På universitetet betyder det ofta en mening som påstår något och som därför kan vara sann eller falsk. Polisen och domstolen talar också om utsagor, alltså om vad människor har sett eller hört.',
                 'ja': '「utsaga」は、{誰|だれ}かが{言|い}ったことを{表|あらわ}すかたい{言葉|ことば}です。{大学|だいがく}では、{何|なに}かを{主張|しゅちょう}していて、そのため{正|ただ}しいか{間違|まちが}っているかのどちらかである{文|ぶん}を{指|さ}すことがよくあります。{警察|けいさつ}や{裁判所|さいばんしょ}でも、{人|ひと}が{見|み}たり{聞|き}いたりしたことについて「utsaga（{供述|きょうじゅつ}）」と{言|い}います。'})
fix('s.värdepåstående.1', examples=[
    {'sv': '”Stockholm är Sveriges finaste stad” är ett värdepåstående.', 'ja': '「ストックホルムはスウェーデンでいちばん{素敵|すてき}な{町|まち}だ」は{価値判断|かちはんだん}です。'},
    {'sv': '”Det är fel att äta kött” är ett värdepåstående.', 'ja': '「{肉|にく}を{食|た}べるのは{間違|まちが}っている」は{価値判断|かちはんだん}です。'}])

reading = ('Påståenden och deras grund', [
 'Allt som någon säger eller skriver om hur något är kallas en utsaga. Men alla utsagor är inte av samma slag. Det finns en viktig distinktion mellan sakpåståenden och värdepåståenden.',
 '”Stockholm är Sveriges huvudstad” är ett sakpåstående. Det är antingen sant eller falskt, och man kan kontrollera det. ”Stockholm är Sveriges finaste stad” är ett värdepåstående. Det visar vad någon tycker. Man kan inte mäta vem som har rätt, men man kan fråga efter skäl.',
 'Ett påstående är välgrundat när det bygger på fakta och goda skäl. Ett påstående utan sådana skäl är grundlöst. Ofta räcker ett enda motexempel för att visa att ett påstående om ”alla” är fel. Om någon säger att alla djur i havet är fiskar, räcker det att visa en val.',
 'Ett bra påstående är också entydigt, alltså går det bara att förstå på ett sätt. ”Sara ringde Karin när hon kom hem” är inte entydigt. Vem kom hem, Sara eller Karin?',
 'Ibland säger någon att en sak alltid leder till en annan. Att det regnar är ett tillräckligt villkor för att gatan blir våt: om det regnar, blir gatan alltid våt. Men gatan kan också bli våt på andra sätt. Den som är tvärsäker tror att hen alltid har rätt. Men att vara säker är inte samma sak som att ha goda skäl. En bra tänkare frågar därför alltid: Vad bygger påståendet på?'],
 [ch('q1', 'usage', 'Vilken mening är ett värdepåstående?', ['Stockholm är Sveriges finaste stad', 'Stockholm är Sveriges huvudstad', 'Kenji är tjugo år', 'Det regnar i dag'],
     '”Stockholm är Sveriges finaste stad” är ett värdepåstående.', '「ストックホルムはスウェーデンでいちばん{素敵|すてき}な{町|まち}だ」は、{人|ひと}がどう{思|おも}うかを{示|しめ}す{価値判断|かちはんだん}です。'),
  tf('q2', 'detail', 'Man kan kontrollera om ett sakpåstående är sant.', True,
     'Det är antingen sant eller falskt, och man kan kontrollera det.', '{事実|じじつ}についての{主張|しゅちょう}は{正|ただ}しいか{間違|まちが}っているかのどちらかで、{確|たし}かめることができます。'),
  ch('q3', 'detail', 'Hur kan man visa att påståendet ”alla djur i havet är fiskar” är fel?', ['Med ett enda motexempel', 'Med ett värdepåstående', 'Genom att vara tvärsäker', 'Med många fiskar'],
     'Ofta räcker ett enda motexempel för att visa att ett påstående om ”alla” är fel.', '「すべて」についての{主張|しゅちょう}が{間違|まちが}っていることは、{反例|はんれい}が{一|ひと}つあれば{示|しめ}せます。'),
  tf('q4', 'inference', 'Den som är mycket säker har alltid goda skäl.', False,
     'Men att vara säker är inte samma sak som att ha goda skäl.', '{自信|じしん}があることと、よい{理由|りゆう}があることは{同|おな}じではありません。'),
  ch('q5', 'inference', 'Varför är regn inte ett nödvändigt villkor för en våt gata?', ['Gatan kan också bli våt på andra sätt', 'Det regnar aldrig i staden', 'Regn gör inte gatan våt', 'Regn är ett värdepåstående'],
     'Men gatan kan också bli våt på andra sätt.', '{道|みち}は{雨|あめ}{以外|いがい}の{理由|りゆう}でも{濡|ぬ}れるので、{雨|あめ}は{必要条件|ひつようじょうけん}ではありません。')])
conv = ('Ni läser nyheter och reklam tillsammans och tittar på vilka påståenden som finns där.',
 ['Hitta ett sakpåstående och ett värdepåstående i en reklam. Hur ser man skillnaden?',
  'Har du varit tvärsäker på något och sedan märkt att du hade fel?',
  'Ge ett exempel på ett grundlöst rykte. Varför sprids sådana rykten?',
  'Finns det meningar på japanska som inte är entydiga? Ge ett exempel.'])
gk(138, 'pastaenden-och-deras-grund', 'Påståenden och deras grund', '{主張|しゅちょう}とその{根拠|こんきょ}',
   'Lär dig skilja mellan påståenden om fakta och påståenden om värden, avgöra om ett påstående har goda skäl och se hur ett enda exempel kan visa att ett påstående är fel.',
   '{事実|じじつ}についての{主張|しゅちょう}と{価値|かち}についての{主張|しゅちょう}を{区別|くべつ}し、{主張|しゅちょう}によい{根拠|こんきょ}があるかどうかを{判断|はんだん}し、たった{一|ひと}つの{例|れい}で{主張|しゅちょう}の{誤|あやま}りを{示|しめ}せることを{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'logik', 'argumentation'])
