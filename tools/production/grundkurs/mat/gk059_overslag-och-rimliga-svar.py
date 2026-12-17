import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.liggande-stolen.1: utan lodrätt
fix('s.liggande-stolen.1', explanation={
    'sv': 'Liggande stolen är ett vanligt sätt att räkna division på papper i svensk skola. Talet som ska delas står under ett vågrätt streck, och talet som man delar med står till höger, efter ett streck som går uppifrån och ner. Svaret skriver man ovanför strecket. Strecken liknar en stol som ligger ner, och därför kallas metoden så. Andra länder, till exempel Japan, ställer upp divisionen på andra sätt.',
    'ja': '「liggande stolen（{倒|たお}れた{椅子|いす}）」は、スウェーデンの{学校|がっこう}でよく{使|つか}われる{割|わ}り{算|ざん}の{筆算|ひっさん}の{書|か}き{方|かた}です。{割|わ}られる{数|かず}を{横線|よこせん}の{下|した}に{書|か}き、{割|わ}る{数|かず}を{縦線|たてせん}の{右|みぎ}に{書|か}きます。{答|こた}えは{横線|よこせん}の{上|うえ}に{書|か}きます。{線|せん}の{形|かたち}が{倒|たお}れた{椅子|いす}に{似|に}ているので、こう{呼|よ}ばれます。{日本|にほん}など、ほかの{国|くに}では{別|べつ}の{書|か}き{方|かた}をします。'})
# s.orimlig.1 (från m.press-och-krav): utan rättvist
fix('s.orimlig.1', explanation={
    'sv': 'Orimlig används om krav, priser eller tider som är mycket mer än vad som är bra eller möjligt. Motsatsen är rimlig.',
    'ja': '{要求|ようきゅう}や{値段|ねだん}、{時間|じかん}などが、{適切|てきせつ}な{範囲|はんい}や{可能|かのう}な{範囲|はんい}をはるかに{超|こ}えているときに{使|つか}います。{反対|はんたい}は rimlig（{妥当|だとう}な）です。'})
fix('s.rimlighet.1', explanation={
    'sv': 'Rimlighet betyder att något är rimligt, alltså att det kan stämma. I matematik talar man om att bedöma rimligheten i ett svar: Kan svaret stämma? En buss som är 120 meter lång är inte rimlig. Att bedöma rimligheten betyder att man tänker efter om svaret verkar rätt.',
    'ja': '「rimlighet」は、{何|なに}かが{妥当|だとう}である、つまりありうることを{表|あらわ}します。{数学|すうがく}では「{答|こた}えの{妥当性|だとうせい}を{判断|はんだん}する」と{言|い}います。その{答|こた}えはありうるでしょうか。{長|なが}さ120メートルのバスはありえません。{妥当性|だとうせい}を{判断|はんだん}するとは、{答|こた}えが{正|ただ}しそうかどうかをよく{考|かんが}えることです。'})
# andra betydelser av enhet och streck: utan surfplatta, apparat, avdelning, skärm, täckning
fix('s.enhet.2', defSv='En dator, mobil eller annan sak som kan kopplas till ett nätverk.',
    defJa='ネットワークにつなぐことができる、パソコンやスマホなどの{機械|きかい}。')
fix('s.enhet.3', defSv='En del av en organisation, till exempel på ett sjukhus eller i en kommun.')
fix('s.streck.2', defSv='De små strecken på mobilen som visar hur bra kontakt man har med nätet.',
    defJa='ネットにどのくらいよくつながっているかを{示|しめ}す、スマホの{小|ちい}さな{棒|ぼう}。')
reading = ('Överslag och rimliga svar', [
 'När man har räknat ut något, ska man alltid tänka på rimligheten i svaret. Kan svaret stämma? Om man räknar ut att en lärare är 300 år gammal, är svaret orimligt. Då har man gjort fel någonstans.',
 'Ett bra sätt att se om ett svar kan stämma är att göra ett överslag. Man räknar snabbt med runda tal. Ska man räkna 49 × 21, kan man först räkna 50 × 20 = 1 000. Svaret ska alltså vara ungefär 1 000. Det rätta svaret är 1 029, och det är ungefär lika stort som överslaget.',
 'Man kan också uppskatta hur mycket något är utan att räkna exakt. Karin ska handla och uppskattar att maten kostar 300 kronor. Hennes uppskattning är ett ungefärligt tal, men det hjälper henne att veta om pengarna räcker.',
 'Glöm inte enheten. En enhet är till exempel kilo, meter eller kronor. Utan enhet säger talet 70 ingenting: 70 gram och 70 kilo är mycket olika. Att en människa väger 70 kilo är rimligt, men att hon väger 70 gram är orimligt.',
 'I svensk skola räknar man ofta division på papper med liggande stolen. Talet som ska delas står under ett streck, och talet som man delar med står till höger om ett annat streck. Strecken ser ut som en stol som ligger ner. Även här är det bra att göra ett överslag först.'],
 [ch('q1', 'detail', 'Vilket överslag gör man för 49 × 21 i texten?', ['50 × 20 = 1 000', '49 × 21 = 1 029', '40 × 20 = 800', '50 × 30 = 1 500'],
     'Ska man räkna 49 × 21, kan man först räkna 50 × 20 = 1 000.', '49 × 21の{前|まえ}に、まず50 × 20 = 1000と{計算|けいさん}します。'),
  tf('q2', 'inference', 'Om ett svar är orimligt, har man troligen räknat fel.', True,
     'Då har man gjort fel någonstans.', '{答|こた}えがありえないなら、どこかで{間違|まちが}えています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Kilo, meter och kronor är exempel på …”', ['enheter', 'streck', 'överslag', 'uppskattningar'],
     'En enhet är till exempel kilo, meter eller kronor.', 'キロ、メートル、クローナは{単位|たんい}（enheter）の{例|れい}です。'),
  tf('q4', 'detail', 'Karin vet exakt hur mycket maten kostar.', False,
     'Hennes uppskattning är ett ungefärligt tal, men det hjälper henne att veta om pengarna räcker.', 'カリンの{見積|みつ}もりはおおよその{数|かず}で、{正確|せいかく}な{値段|ねだん}ではありません。'),
  ch('q5', 'inference', 'Vilket överslag passar bäst för 31 × 19?', ['30 × 20 = 600', '30 × 10 = 300', '40 × 20 = 800', '31 × 20 = 6 200'],
     'Man räknar snabbt med runda tal.', '31はだいたい30、19はだいたい20なので、30 × 20 = 600がいちばんよい{概算|がいさん}です。')])
conv = ('Ni pratar om att uppskatta och göra överslag i vardagen.',
 ['När gör du en uppskattning i vardagen, till exempel i affären eller när du planerar en resa?', 'Hur kontrollerar du att ett svar är rimligt?',
  'Hur ställer man upp en division på papper i Japan?', 'Har du någon gång fått ett orimligt svar på en miniräknare? Vad hade hänt?'])
gk(59, 'overslag-och-rimliga-svar', 'Överslag och rimliga svar', '{概算|がいさん}と{妥当|だとう}な{答|こた}え',
   'Lär dig kontrollera om ett svar kan stämma genom att räkna med runda tal, uppskatta mängder och priser och tänka på enheten.',
   'きりのいい{数|かず}で{計算|けいさん}したり、{量|りょう}や{値段|ねだん}を{見積|みつ}もったり、{単位|たんい}に{気|き}をつけたりして、{答|こた}えが{正|ただ}しそうかどうかを{確|たし}かめられるようになります。',
   'B1', reading, conv, tags=['matematik', 'räkning'])
