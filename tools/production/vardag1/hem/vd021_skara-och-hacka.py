import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Erik lär sig skära', [
 'Aiko och Erik ska laga middag. Erik ska göra i ordning grönsakerna, men han är inte så bra på att skära. Aiko visar honom hur man gör.',
 'Först sköljer de grönsakerna i kallt vatten. Sedan lägger Erik en lök på skärbrädan. – Kniven är slö, säger han. Aiko ger honom en annan kniv. – Den här är vass. Var försiktig med fingrarna!',
 'Erik skär löken i två delar och hackar den. – Mindre bitar, säger Aiko. Hacka den fint. Erik gråter lite, men han fortsätter. Sedan skär han potatisen och morötterna i bitar.',
 'Erik vill klippa salladen med en sax, men Aiko skrattar. – Sallad tar man med händerna, säger hon. Under tiden gör hon en sås. Det blir några klumpar i den, så hon rör länge tills de är borta.',
 'När allt är klart har Erik inte skurit sig i ett enda finger. – Nästa gång skär jag allt själv, säger han stolt.'],
 [ch('q1', 'detail', 'Varför ger Aiko Erik en annan kniv?', ['Den första kniven är slö.', 'Den första kniven är för stor.', 'Erik vill ha en sax.', 'Den första kniven är smutsig.'],
     '– Kniven är slö, säger han.', '{最初|さいしょ}のナイフは{切|き}れ{味|あじ}が{悪|わる}いからです。'),
  tf('q2', 'detail', 'Aiko och Erik sköljer grönsakerna i varmt vatten.', False,
     'Först sköljer de grönsakerna i kallt vatten.', '{冷|つめ}たい{水|みず}で{野菜|やさい}をすすぎます。'),
  ch('q3', 'usage', 'Aiko säger: ”Hacka den fint.” Vad ska Erik göra?', ['Skära löken i mycket små bitar', 'Skära löken i två delar', 'Skölja löken', 'Lägga löken på skärbrädan'],
     '– Mindre bitar, säger Aiko.', '「hacka」はとても{小|ちい}さく{切|き}ることです。アイコはもっと{小|ちい}さく{切|き}ってほしいと{言|い}っています。'),
  ch('q4', 'detail', 'Vad gör Aiko när det blir klumpar i såsen?', ['Hon rör länge.', 'Hon gör en ny sås.', 'Hon ger den till Erik.', 'Hon tar bort dem med en sax.'],
     'Det blir några klumpar i den, så hon rör länge tills de är borta.', 'ソースにだまができたので、だまがなくなるまで{長|なが}くかき{混|ま}ぜます。'),
  tf('q5', 'inference', 'Erik var försiktig med kniven.', True,
     'När allt är klart har Erik inte skurit sig i ett enda finger.', 'エリックは{一度|いちど}も{指|ゆび}を{切|き}らなかったので、{気|き}をつけていたことがわかります。')])
conv = ('Ni lagar mat tillsammans i tanken: du förklarar hur du skär olika grönsaker, och ni jämför knivar och sätt att skära i svenska och japanska kök.',
 ['Hur skär du lök, morötter och potatis till en vanlig maträtt?', 'Vilken kniv använder du hemma, och hur håller du den vass?',
  'Finns det sätt att skära grönsaker som är typiska för japansk mat?', 'Har du någon gång skurit dig i köket? Vad hände?'])
vd(21, 'skara-och-hacka', 'Skära och hacka', '{切|き}る・{刻|きざ}む',
   'Lär dig förklara hur man skär och hackar grönsaker och hur man använder en kniv utan att skära sig.',
   '{野菜|やさい}の{切|き}り{方|かた}や{刻|きざ}み{方|かた}、けがをしないナイフの{使|つか}い{方|かた}を{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['mat', 'matlagning', 'vardag'])
