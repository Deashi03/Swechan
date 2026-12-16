import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.stillastående.1', examples=[
 {'sv': 'Myggor lägger ägg i stillastående vatten.', 'ja': '{蚊|か}は{流|なが}れのない{水|みず}に{卵|たまご}を{産|う}みます。'},
 {'sv': 'Det luktade illa från det stillastående vattnet i dammen.', 'ja': '{池|いけ}のよどんだ{水|みず}から、いやなにおいがしました。'}])
reading = ('Från sjön till kusten', [
 'I en svensk sjö lever många sorters fisk. Gäddan är en lång, grön fisk med många vassa tänder. Den står stilla bland växterna nära stranden och väntar på att en mindre fisk ska simma förbi. Längst ner, på sjöbotten, är det mörkt och kallt, och där lever små djur som äter det som sjunker ner.',
 'Öringen är mer krävande. Den behöver rent och kallt vatten med mycket syre, och den trivs bäst i rinnande vatten. I stillastående vatten, som i en liten göl, finns det ofta mindre syre, särskilt på sommaren. Där klarar sig andra fiskar bättre.',
 'Skäggdoppingen är en fågel med lång, smal hals som dyker efter fisk. På våren har den bruna fjädrar som en krage runt huvudet. Paren dansar mot varandra på vattnet innan de bygger ett bo som flyter bland vassen.',
 'Östersjön är inte ett vanligt hav. Vattnet är bräckt vatten, en blandning av sötvatten från alla älvar och saltvatten som kommer in från Nordsjön. Därför kan både vissa sötvattensfiskar, som gädda, och vissa havsfiskar leva där. Ju längre norrut man kommer, desto mindre salt är vattnet.',
 'Längs kusten finns olika sorters stränder. På en stenstrand ligger runda stenar som vågorna har format under lång tid. På en strandäng betar kor, så att gräset hålls kort. Där trivs strandskatan, en svart och vit fågel med lång röd näbb. Ute i havet ligger små fågelskär, där tusentals sjöfåglar häckar tätt ihop, långt från rävar och andra djur som vill äta deras ägg.'],
 [ch('q1', 'detail', 'Hur får gäddan tag i sin mat?', ['Den står stilla och väntar', 'Den simmar snabbt i öppet vatten', 'Den äter mest växter', 'Den letar på stranden'],
     'Den står stilla bland växterna nära stranden och väntar på att en mindre fisk ska simma förbi.', 'カワカマスは{岸|きし}の{近|ちか}くの{水草|みずくさ}の{間|あいだ}でじっとして、{小|ちい}さな{魚|さかな}が{通|とお}るのを{待|ま}ちます。'),
  tf('q2', 'inference', 'Öringen trivs bättre i en liten göl än i rinnande vatten.', False,
     'Den behöver rent och kallt vatten med mycket syre, och den trivs bäst i rinnande vatten.', 'ブラウントラウトは{酸素|さんそ}の{多|おお}いきれいで{冷|つめ}たい{水|みず}が{必要|ひつよう}で、{流|なが}れる{水|みず}をいちばん{好|この}みます。'),
  ch('q3', 'usage', 'Vad är bräckt vatten?', ['En blandning av sötvatten och saltvatten', 'Mycket salt vatten', 'Smutsigt vatten från städer', 'Brunt vatten från en myr'],
     'Vattnet är bräckt vatten, en blandning av sötvatten från alla älvar och saltvatten som kommer in från Nordsjön.', 'バルト{海|かい}の{水|みず}は{汽水|きすい}で、{川|かわ}からの{淡水|たんすい}と{北海|ほっかい}から{入|はい}ってくる{海水|かいすい}が{混|ま}ざったものです。'),
  ch('q4', 'detail', 'Var bygger skäggdoppingen sitt bo?', ['På vattnet bland vassen', 'Ute på ett fågelskär', 'Högt upp i ett träd', 'På en stenstrand'],
     'Paren dansar mot varandra på vattnet innan de bygger ett bo som flyter bland vassen.', 'カンムリカイツブリのつがいは{水|みず}の{上|うえ}で{踊|おど}り、そのあと{葦|あし}の{間|あいだ}に{浮|う}かぶ{巣|す}を{作|つく}ります。'),
  ch('q5', 'inference', 'Varför häckar sjöfåglarna på fågelskär?', ['Där är de långt från djur som vill äta äggen', 'Där finns det mest gräs', 'Där är vattnet sött', 'Där är det varmast'],
     'Ute i havet ligger små fågelskär, där tusentals sjöfåglar häckar tätt ihop, långt från rävar och andra djur som vill äta deras ägg.', '{海|うみ}の{小|ちい}さな{岩礁|がんしょう}では、キツネなど{卵|たまご}をねらう{動物|どうぶつ}から{離|はな}れて、{何千羽|なんぜんわ}もの{海鳥|うみどり}が{集|あつ}まって{子育|こそだ}てをします。')])
conv = ('Ni pratar om sjöar, hav och kuster.',
 ['Har du fiskat i en sjö eller i havet? Vad fick du?', 'Vilken sorts strand tycker du bäst om: sand, sten eller klippor?',
  'Vilka fåglar ser man vid kusten där du kommer ifrån?', 'Varför tror du att Östersjön är känsligare än många andra hav?'])
fd(328, 'fiskar-och-faglar-vid-sjo-och-kust', 'Fiskar och fåglar vid sjö och kust', '{湖|みずうみ}と{海岸|かいがん}の{魚|さかな}と{鳥|とり}',
   'Lär dig beskriva var olika fiskar och fåglar lever i sjöar och längs kusten, och förklara varför Östersjön är ett speciellt hav.',
   '{湖|みずうみ}や{海岸|かいがん}で、いろいろな{魚|さかな}や{鳥|とり}がどこにすんでいるかを{説明|せつめい}し、バルト{海|かい}がなぜ{特別|とくべつ}な{海|うみ}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'vatten', 'hav'])
