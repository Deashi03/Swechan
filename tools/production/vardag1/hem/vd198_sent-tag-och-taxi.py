import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.utrop.1', defSv='Ett meddelande som man hör i en högtalare, till exempel när man väntar på tåget eller sitter på bussen.',
    defJa='{電車|でんしゃ}を{待|ま}っているときやバスに{乗|の}っているときなどに、スピーカーから{聞|き}こえるお{知|し}らせ。',
    examples=[{'sv': 'Lyssna på utropen när du väntar på tåget.', 'ja': '{電車|でんしゃ}を{待|ま}っているときは、アナウンスを{聞|き}いてください。'}])
reading = ('Ett viktigt möte', [
 'Anders ska klockan tio träffa ett företag där han vill få ett nytt jobb. Han väntar på tåget när han hör ett utrop: ”Tåget är försenat med fyrtio minuter.”',
 'Anders blir stressad. Men han läser på mobilen att företaget som kör tågen har en resegaranti. När tåget är så sent får man ta en taxi och sedan söka pengarna tillbaka. Han ringer efter en taxi.',
 'Taxin kommer efter fem minuter. Men föraren hittar inte adressen. Anders ringer till Sofia på företaget. – Vik av från den stora vägen vid kyrkan, säger hon. Kör ända fram till parken. Sedan svänger ni in på den andra tvärgatan till höger.',
 'Föraren svänger in på den första tvärgatan i stället. – Det här är fel, säger Anders. Vi måste vända om. De kör tillbaka och tar nästa gata.',
 'De kommer fram till kontoret fem minuter i tio. Anders betalar och sparar kvittot. På kvällen söker han förseningsersättning på internet. Och mötet? Det gick bra.'],
 [ch('q1', 'detail', 'Hur får Anders veta att tåget är sent?', ['Han hör ett utrop.', 'Sofia ringer honom.', 'Han läser det i tidningen.', 'Föraren berättar det.'],
     'Han väntar på tåget när han hör ett utrop: ”Tåget är försenat med fyrtio minuter.”', 'スピーカーのアナウンスで、{電車|でんしゃ}が40{分|ぷん}{遅|おく}れると{知|し}ります。'),
  ch('q2', 'usage', 'Vad betyder resegarantin för Anders?', ['Han kan ta taxi och få pengarna tillbaka.', 'Han får en ny biljett gratis.', 'Tåget väntar på honom.', 'Han får komma sent till mötet.'],
     'När tåget är så sent får man ta en taxi och sedan söka pengarna tillbaka.', '{電車|でんしゃ}が{大幅|おおはば}に{遅|おく}れたら、タクシーに{乗|の}って、あとでお{金|かね}を{返|かえ}してもらえます。'),
  tf('q3', 'detail', 'Föraren svänger in på rätt gata första gången.', False,
     'Föraren svänger in på den första tvärgatan i stället.', '{運転手|うんてんしゅ}は2{本目|ほんめ}ではなく1{本目|ほんめ}の{横道|よこみち}に{入|はい}ってしまいます。'),
  ch('q4', 'detail', 'Var ska taxin vika av från den stora vägen?', ['Vid kyrkan', 'Vid parken', 'Vid kontoret', 'Vid tåget'],
     '– Vik av från den stora vägen vid kyrkan, säger hon.', '{大|おお}きな{道|みち}から{教会|きょうかい}のところでそれます。'),
  tf('q5', 'inference', 'Anders kom i tid till mötet.', True,
     'De kommer fram till kontoret fem minuter i tio.', '{面接|めんせつ}は10{時|じ}からで、{着|つ}いたのは10{時|じ}5{分前|ふんまえ}なので、{間|ま}に{合|あ}いました。')])
conv = ('Ni pratar om förseningar och om att hitta rätt: vad ni gör när tåget är sent och hur ni beskriver vägen.',
 ['Har du varit med om att tåget eller bussen var mycket sen? Vad gjorde du?', 'Har du sökt pengar tillbaka efter en försening?',
  'Hur beskriver du vägen till ditt hem för en taxiförare?', 'Är tåg ofta sena i Japan? Vad händer då?'])
vd(198, 'sent-tag-och-taxi', 'Sent tåg och taxi', '{遅|おく}れた{電車|でんしゃ}とタクシー',
   'Lär dig förstå meddelanden om förseningar, berätta vad du har rätt till och beskriva vägen för en förare.',
   '{遅延|ちえん}のお{知|し}らせを{理解|りかい}し、どんな{補償|ほしょう}が{受|う}けられるかを{話|はな}し、{運転手|うんてんしゅ}に{道|みち}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['trafik', 'resor', 'vägbeskrivning'])
