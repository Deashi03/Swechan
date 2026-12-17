import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från blomma till nya växter', [
 'När en blomma är överblommad, faller kronbladen av. Men växtens arbete är inte slut. Om blomman har blivit befruktad, börjar fruktsättningen. Den del av blomman där fröna finns växer och blir en frukt.',
 'Frukter ser mycket olika ut. Hos ett plommon eller ett körsbär finns det mjuka fruktköttet runt en enda hård kärna. Sådana frukter kallas stenfrukter. Ärtor och bönor har i stället fröna i en lång balja, och vallmon har en frökapsel. När kapseln är torr, öppnar den sig, och fröna faller ut när vinden skakar den.',
 'Växter kan inte gå någonstans, så fröna måste spridas på andra sätt. Maskrosen har en maskrosboll med hundratals frön. Varje frö har små vita hår som fungerar som en fallskärm, så att vinden kan bära det långt. Kardborren har runda frukter med små krokar, som fastnar i djurens päls och i våra kläder. En ingenjör fick en gång idén till kardborrebandet när han tittade på kardborrar i sin hunds päls. Söta frukter sprids på ett tredje sätt: fåglar äter dem, och fröna kommer ut någon annanstans.',
 'Förökning kan också ske utan frön. Jordgubben skickar ut långa utlöpare längs marken, och där de rör jorden växer nya plantor. Många som har krukväxter hemma tar en bit av en stjälk och sätter den i vatten tills den får rötter. Den nya plantan blir då en kopia av moderplantan.',
 'Båda sätten har fördelar. Med frön blir det nya kombinationer, och växterna kan klara nya förhållanden. Utan frön går det snabbare, men alla plantor blir likadana.'],
 [ch('q1', 'detail', 'Vad händer med en blomma som är överblommad?', ['Kronbladen faller av', 'Den börjar blomma igen', 'Den får fler knoppar', 'Den blir en balja'],
     'När en blomma är överblommad, faller kronbladen av.', '{花|はな}が{咲|さ}き{終|お}わると、{花|はな}びらが{落|お}ちます。'),
  ch('q2', 'usage', 'Vilken frukt är en stenfrukt?', ['Plommon', 'Ärta', 'Vallmo', 'Maskros'],
     'Hos ett plommon eller ett körsbär finns det mjuka fruktköttet runt en enda hård kärna.', 'スモモやサクランボは、やわらかい{果肉|かにく}の{中|なか}にかたい{種|たね}が{一|ひと}つあります。'),
  tf('q3', 'detail', 'Vinden sprider fröna från en maskrosboll.', True,
     'Varje frö har små vita hår som fungerar som en fallskärm, så att vinden kan bära det långt.', '{種|たね}にはパラシュートのような{白|しろ}い{毛|け}があり、{風|かぜ}で{遠|とお}くまで{運|はこ}ばれます。'),
  tf('q4', 'inference', 'En planta som har vuxit från en bit stjälk är olik moderplantan.', False,
     'Den nya plantan blir då en kopia av moderplantan.', '{新|あたら}しい{苗|なえ}は{親株|おやかぶ}のコピーになります。'),
  ch('q5', 'inference', 'Vad är en fördel med förökning genom frön?', ['Det blir nya kombinationer', 'Det går snabbare', 'Alla plantor blir likadana', 'Man behöver inga blommor'],
     'Med frön blir det nya kombinationer, och växterna kan klara nya förhållanden.', '{種|たね}で{増|ふ}えると{新|あたら}しい{組|く}み{合|あ}わせが{生|う}まれ、{植物|しょくぶつ}は{新|あたら}しい{環境|かんきょう}に{対応|たいおう}できます。')])
conv = ('Ni pratar om frön, frukter och hur man kan få nya växter.',
 ['Har du blåst på en maskrosboll? Vad kallar man den på japanska?', 'Har du gjort en ny växt av en bit stjälk?',
  'Vilka frukter tycker du bäst om? Vet du hur deras frön sprids?', 'Vilka andra uppfinningar har kommit från naturen, tror du?'])
fd(536, 'vaxters-fortplantning', 'Växters fortplantning', '{植物|しょくぶつ}の{繁殖|はんしょく}',
   'Lär dig förklara vad som händer efter blomningen, hur olika frukter och frön sprids och hur man kan få nya växter utan frön.',
   '{花|はな}が{咲|さ}いた{後|あと}に{何|なに}が{起|お}こるか、さまざまな{果実|かじつ}や{種|たね}がどう{広|ひろ}がるか、{種|たね}を{使|つか}わずに{新|あたら}しい{植物|しょくぶつ}を{増|ふ}やす{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter'])
