import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Försvar av jord och trä', [
 'När gevär och kanoner blev bättre på 1600- och 1700-talet, ökade arméernas eldkraft mycket. En soldat som stod på öppen mark kunde lätt bli träffad. Därför blev det allt viktigare att skydda sig, inte bara bakom tjocka murar i städerna, utan också ute på fältet.',
 'Konsten att bygga befästningar kallas fortifikation. En stad kunde få murar av sten som tog många år att bygga. Men en armé på väg behövde skydd på några dagar eller till och med några timmar. Då byggde man en fältbefästning av det som fanns på platsen: jord, trä och grenar.',
 'Soldaterna fick gräva ner sig. Med spade och hacka bröt de upp den hårda marken och kastade upp jorden till en vall. Ett sådant jordverk kunde stoppa kanonkulor bättre än en tunn mur av sten, eftersom jorden tog emot kulan. För att vallen inte skulle rasa använde man skanskorgar, stora korgar utan botten som fylldes med jord, och faskiner, långa grenar som band ihop och lades i vallen.',
 'En viktig sorts fältbefästning var redutten, en liten fyrkantig skans som var stängd på alla sidor. Soldaterna i en redutt kunde försvara sig åt alla håll. Vid Poltava 1709 hade armén från Ryssland byggt en rad med redutter, och de svenska soldaterna förlorade många man när de måste ta sig förbi dem.',
 'I skogen kunde man också göra en förhuggning. Man fällde träd och lade dem så att grenarna pekade mot fienden. Då var det svårt för både fotsoldater och hästar att komma fram, medan försvararna sköt från andra sidan.'],
 [ch('q1', 'detail', 'Varför blev det viktigare att skydda sig på fältet?', ['Arméernas eldkraft ökade', 'Städerna hade inga murar', 'Det fanns färre soldater', 'Kanonerna blev mindre'],
     'När gevär och kanoner blev bättre på 1600- och 1700-talet, ökade arméernas eldkraft mycket.', '1600〜1700{年代|ねんだい}に{銃|じゅう}や{大砲|たいほう}がよくなり、{軍隊|ぐんたい}の{火力|かりょく}が{大|おお}きく{増|ふ}えたからです。'),
  tf('q2', 'inference', 'En vall av jord kunde skydda bättre mot kanonkulor än en tunn mur av sten.', True,
     'Ett sådant jordverk kunde stoppa kanonkulor bättre än en tunn mur av sten, eftersom jorden tog emot kulan.', '{土|つち}が{弾|たま}を{受|う}け{止|と}めるので、{土塁|どるい}は{薄|うす}い{石|いし}の{壁|かべ}よりも{砲弾|ほうだん}をよく{止|と}めました。'),
  ch('q3', 'usage', 'Vad använde soldaterna en hacka till?', ['Att bryta upp den hårda marken', 'Att skjuta på fienden', 'Att binda ihop grenar', 'Att fälla stora träd'],
     'Med spade och hacka bröt de upp den hårda marken och kastade upp jorden till en vall.', 'シャベルとつるはしで{硬|かた}い{地面|じめん}を{掘|ほ}り{起|お}こし、{土|つち}を{盛|も}り{上|あ}げて{土塁|どるい}にしました。'),
  ch('q4', 'detail', 'Vad var speciellt med en redutt?', ['Den var stängd på alla sidor', 'Den var byggd av sten', 'Den låg alltid i en stad', 'Den var gjord av träd som man hade tagit ner'],
     'En viktig sorts fältbefästning var redutten, en liten fyrkantig skans som var stängd på alla sidor.', '{角面堡|かくめんほ}は、すべての{側|がわ}が{閉|と}じられた{小|ちい}さな{四角|しかく}い{陣地|じんち}でした。'),
  tf('q5', 'detail', 'Vid Poltava var det den svenska armén som hade byggt redutterna.', False,
     'Vid Poltava 1709 hade armén från Ryssland byggt en rad med redutter, och de svenska soldaterna förlorade många man när de måste ta sig förbi dem.', 'ポルタヴァでは、{角面堡|かくめんほ}を{築|きず}いたのはロシア{軍|ぐん}で、スウェーデン{兵|へい}はその{横|よこ}を{通|とお}るときに{多|おお}くの{兵|へい}を{失|うしな}いました。')])
conv = ('Ni pratar om hur soldater byggde skydd i krig förr.',
 ['Varför tror du att jord kunde skydda bättre än sten?', 'Hur lång tid tror du att det tog att bygga en redutt?',
  'Finns det gamla befästningar nära där du bor?', 'Vad vet du om borgar och murar i Japans historia?'])
fd(432, 'faltbefastningar', 'Fältbefästningar', '{野戦築城|やせんちくじょう}',
   'Lär dig förklara varför arméerna började bygga skydd ute på fältet och hur de gjorde det med jord, trä och grenar. Du kan också beskriva vad som hände vid ett slag där sådana skydd spelade stor roll.',
   '{軍隊|ぐんたい}がなぜ{野外|やがい}に{防御|ぼうぎょ}{施設|しせつ}を{作|つく}るようになったのか、{土|つち}や{木|き}や{枝|えだ}でどのように{作|つく}ったのかを{説明|せつめい}できるようになります。また、そのような{施設|しせつ}が{大|おお}きな{役割|やくわり}を{果|は}たした{戦|たたか}いについても{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'krig', '1700-talet'])
