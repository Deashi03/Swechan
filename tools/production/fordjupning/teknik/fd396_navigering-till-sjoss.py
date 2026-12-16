import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.lots.1', examples=[
 {'sv': 'Lotsen går ombord utanför skärgården.', 'ja': '{水先人|みずさきにん}は{群島|ぐんとう}の{外|そと}で{船|ふね}に{乗|の}り{込|こ}みます。'},
 {'sv': 'Lotsarna klättrar upp på fartyget längs en stege av rep.', 'ja': '{水先人|みずさきにん}たちは{縄|なわ}ばしごで{船|ふね}によじ{登|のぼ}ります。'}],
 explanation={
 'sv': 'En lots kan varje grund och varje sten i sitt område. Lotsen åker ut med en lotsbåt och klättrar upp på fartyget ute till havs. Kaptenen har fortfarande ansvaret, men lotsen ger råd om hur fartyget ska styras. Ett flygplan har en pilot, men på ett fartyg säger man lots.',
 'ja': '{水先人|みずさきにん}は、{担当|たんとう}する{区域|くいき}のすべての{浅瀬|あさせ}や{岩|いわ}を{知|し}っています。{水先艇|みずさきてい}で{沖|おき}に{出|で}て、{海|うみ}の{上|うえ}で{船|ふね}によじ{登|のぼ}ります。{責任|せきにん}は{船長|せんちょう}にありますが、{水先人|みずさきにん}はどう{操縦|そうじゅう}すればよいかを{助言|じょげん}します。{飛行機|ひこうき}の{操縦士|そうじゅうし}は「pilot」ですが、{船|ふね}の{場合|ばあい}は「lots」と{言|い}います。'})
fix('s.färjeläge.1', explanation={
 'sv': 'Ett färjeläge är mer än en vanlig kaj: där finns en ramp som man sänker ner mot färjan, så att bilar och lastbilar kan köra rakt in i färjan. Ofta finns det också en väntsal och filer där bilarna ställer sig i kö. Vid små färjor i skärgården är färjeläget bara en ramp vid vägen.',
 'ja': 'フェリー{乗|の}り{場|ば}はただの{岸壁|がんぺき}ではありません。フェリーに{向|む}けて{下|お}ろすスロープがあり、{車|くるま}やトラックがそのままフェリーの{中|なか}に{入|はい}れます。{待合室|まちあいしつ}や、{車|くるま}が{並|なら}ぶ{車線|しゃせん}もよくあります。{群島|ぐんとう}の{小|ちい}さなフェリーでは、{乗|の}り{場|ば}は{道路|どうろ}の{端|はし}にあるスロープだけです。'})
reading = ('Säkert in i hamnen', [
 'Till sjöss kan man inte köra var som helst. Under ytan finns grund, ställen där botten ligger nära ytan, ofta med stenar eller sand. Ett fartyg som kör upp på ett sådant ställe går på grund och kan få hål i skrovet. Det är en vanlig olycka i skärgården, särskilt i mörker och dimma.',
 'Därför följer fartygen farleder, säkra vägar genom vattnet som är tillräckligt djupa. Farlederna finns på sjökortet. I vattnet visar bojar, flytande märken, var man ska gå, och på land står fyrar. För att veta hur djupt det är under fartyget använder man ett ekolod. Det skickar ljud ner mot botten och mäter hur lång tid det tar innan ekot kommer tillbaka.',
 'I många farleder måste stora fartyg ta hjälp av en lots. Lotsen känner varje grund och varje sten i området. Hen åker ut med en liten båt och klättrar upp på fartyget ute till havs. Kaptenen har fortfarande ansvaret, men lotsen ger råd om hur fartyget ska styras.',
 'När det är mörkt tänder fartygen sina lanternor. Den röda lanternan sitter på babord sida och den gröna på styrbord sida. Ser man både rött och grönt ljus kommer fartyget rakt emot en.',
 'Väl framme ska fartyget lägga till. En färja lägger till vid ett färjeläge, där en ramp sänks ner så att bilarna kan köra rakt in i färjan. Längs kajen hänger fendrar av gummi, som tar emot stöten när fartyget kommer nära, ungefär som en kudde. Sedan läggs fartygets tjocka rep runt pollare, korta och starka stolpar av järn på kajen, så att fartyget inte driver iväg.'],
 [ch('q1', 'usage', 'Vad händer när ett fartyg går på grund?', ['Det kör fast på botten', 'Det lägger till vid kajen', 'Det följer farleden', 'Det tänder lanternorna'],
     'Ett fartyg som kör upp på ett sådant ställe går på grund och kan få hål i skrovet.', '「gå på grund」とは、{浅瀬|あさせ}に{乗|の}り{上|あ}げて{動|うご}けなくなることです。'),
  ch('q2', 'detail', 'Hur mäter ett ekolod djupet?', ['Med ljud och eko från botten', 'Med ljus från en fyr', 'Med en lång stång', 'Med hjälp av bojar'],
     'Det skickar ljud ner mot botten och mäter hur lång tid det tar innan ekot kommer tillbaka.', '{音響測深機|おんきょうそくしんき}は{音|おと}を{海底|かいてい}に{送|おく}り、{反響|はんきょう}が{戻|もど}るまでの{時間|じかん}を{測|はか}ります。'),
  tf('q3', 'detail', 'När lotsen har kommit upp på fartyget, har lotsen ansvaret för det.', False,
     'Kaptenen har fortfarande ansvaret, men lotsen ger råd om hur fartyget ska styras.', '{責任|せきにん}は{船長|せんちょう}にあり、{水先人|みずさきにん}は{助言|じょげん}をします。'),
  ch('q4', 'inference', 'Du ser bara ett rött ljus från ett fartyg i mörkret. Vilken sida av fartyget ser du?', ['Babord sida', 'Styrbord sida', 'Fören rakt framifrån', 'Ingen sida alls'],
     'Den röda lanternan sitter på babord sida och den gröna på styrbord sida.', '{赤|あか}い{航海灯|こうかいとう}は{左舷|さげん}についています。'),
  tf('q5', 'inference', 'Utan pollare skulle fartyget kunna driva iväg från kajen.', True,
     'Sedan läggs fartygets tjocka rep runt pollare, korta och starka stolpar av järn på kajen, så att fartyget inte driver iväg.', '{係船柱|けいせんちゅう}にロープをかけるのは、{船|ふね}が{流|なが}されないようにするためです。')])
conv = ('Ni pratar om båtar, skärgården och att resa på vatten.',
 ['Har du åkt båt i en skärgård? Hur var det?', 'Varför tror du att det är så vanligt att båtar går på grund i Sverige?',
  'Skulle du vilja arbeta som lots? Vad tror du är svårast?', 'Hur skiljer sig färjeresor i Japan från färjeresor i Sverige?'])
fd(396, 'navigering-till-sjoss', 'Navigering till sjöss', '{海上|かいじょう}での{航海|こうかい}',
   'Lär dig förklara hur fartyg undviker grund, hittar rätt i mörker och tar sig säkert in i en hamn.',
   '{船|ふね}がどのように{浅瀬|あさせ}を{避|さ}け、{暗|くら}やみの{中|なか}で{正|ただ}しい{方向|ほうこう}を{見|み}つけ、{安全|あんぜん}に{港|みなと}に{入|はい}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['sjöfart', 'navigation'])
