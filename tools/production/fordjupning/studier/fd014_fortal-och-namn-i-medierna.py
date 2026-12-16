import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.förtala.1', explanation={
    'sv': 'Förtala är verbet till förtal. Straffet för förtal är böter, men för grovt förtal kan man dömas till fängelse. Förtal kan vara grovt till exempel om uppgifterna sprids till väldigt många människor. Den som har förtalat någon kan också behöva betala pengar till den som har drabbats.',
    'ja': '「förtala」は「förtal（{名誉毀損|めいよきそん}）」の{動詞|どうし}です。{名誉毀損|めいよきそん}の{刑罰|けいばつ}は{罰金|ばっきん}ですが、{重|おも}い{名誉毀損|めいよきそん}では{刑務所|けいむしょ}に{入|はい}ることもあります。たとえば、とても{多|おお}くの{人|ひと}に{情報|じょうほう}が{広|ひろ}められた{場合|ばあい}は{重|おも}いとされます。{名誉|めいよ}を{傷|きず}つけた{人|ひと}は、{被害|ひがい}を{受|う}けた{人|ひと}にお{金|かね}を{払|はら}わなければならないこともあります。'})

reading = ('Vad får man skriva om andra?', [
 'I Sverige är yttrandefriheten stark, men den har gränser. Den som sprider uppgifter om en annan person som får andra att se ner på hen kan dömas för förtal. Det gäller också inlägg på nätet. Att förtala någon är alltså inte bara elakt, utan kan vara ett brott.',
 'Ett exempel: en förälder skriver i en grupp på nätet att en lärare har slagit en elev. Uppgiften är inte sann, men den sprids snabbt. Många smutskastar läraren i kommentarer, och någon skickar grova förolämpningar direkt till henne. Domstolen kommer fram till att föräldern har utpekat läraren som brottslig inför många människor. Det var inte försvarligt att sprida uppgiften, och han döms för förtal.',
 'Skillnaden mellan orden är viktig. Förtal handlar om vad man säger om en person till andra. En förolämpning riktas direkt mot personen. Båda kan vara kränkande, men det är inte allt som känns kränkande som är ett brott.',
 'Medierna har egna regler för att inte skada människor i onödan. Namnpublicering är en svår fråga: om en misstänkt person får sitt namn i tidningen kan det förstöra hens liv, även om hen är oskyldig. Därför skriver tidningarna ofta inte namnet, och de pixlar ansikten på bilder av misstänkta, brottsoffer och barn.',
 'Även reklam har regler. Ett företag får inte ge en falsk bild av en vara, och reklam ska tydligt synas som reklam. Det är Konsumentverket, en statlig myndighet, som kontrollerar att företagen följer lagen.',
 ], [
  ch('q1', 'detail', 'Vad skrev föräldern om läraren?', ['Att hon hade slagit en elev', 'Att hon hade tagit pengar från skolan', 'Att hon kom för sent varje dag', 'Att hon inte kunde svenska'],
     'Ett exempel: en förälder skriver i en grupp på nätet att en lärare har slagit en elev.', '{教師|きょうし}が{生徒|せいと}をたたいたと{書|か}きました。'),
  ch('q2', 'usage', 'Vad är skillnaden mellan förtal och en förolämpning, enligt texten?', ['Förtal sägs till andra, en förolämpning riktas direkt mot personen', 'Förtal är alltid sant, en förolämpning är alltid falsk', 'En förolämpning är alltid ett brott, förtal är det aldrig', 'Det finns ingen skillnad'],
     'Förtal handlar om vad man säger om en person till andra.', '{名誉毀損|めいよきそん}はほかの{人|ひと}に{向|む}けて{言|い}うこと、{侮辱|ぶじょく}は{本人|ほんにん}に{直接|ちょくせつ}{向|む}けることです。'),
  tf('q3', 'inference', 'Allt som känns kränkande är ett brott.', False,
     'Båda kan vara kränkande, men det är inte allt som känns kränkande som är ett brott.', '{傷|きず}つくと{感|かん}じることがすべて{犯罪|はんざい}になるわけではありません。'),
  ch('q4', 'inference', 'Varför är tidningar ofta försiktiga med namnpublicering?', ['En misstänkt person kan vara oskyldig', 'Alla namn är hemliga enligt lag', 'Läsarna vill inte veta namnen', 'Det kostar mycket pengar'],
     'Namnpublicering är en svår fråga: om en misstänkt person får sitt namn i tidningen kan det förstöra hens liv, även om hen är oskyldig.', '{容疑者|ようぎしゃ}が{無実|むじつ}かもしれず、{名前|なまえ}が{出|で}るとその{人|ひと}の{人生|じんせい}がだめになることがあるからです。'),
  ch('q5', 'detail', 'Vem kontrollerar att företagens reklam följer lagen?', ['Konsumentverket', 'Tidningarna', 'Domstolen', 'Polisen'],
     'Det är Konsumentverket, en statlig myndighet, som kontrollerar att företagen följer lagen.', 'スウェーデン{消費者庁|しょうひしゃちょう}が、{企業|きぎょう}が{法律|ほうりつ}を{守|まも}っているかを{監督|かんとく}しています。'),
 ])
conv = ('Ni pratar om förtal, kränkningar och vad medierna får visa om enskilda människor.',
 ['Har du sett någon bli smutskastad på nätet? Vad hände?', 'Vad är skillnaden mellan att kritisera någon och att förtala någon?', 'Ska tidningar skriva namnet på misstänkta personer? Hur gör man i Japan?', 'Är det lätt att se vad som är reklam på nätet i dag?'])
fd(14, 'fortal-och-namn-i-medierna', 'Förtal och namn i medierna', '{名誉毀損|めいよきそん}とメディアの{実名報道|じつめいほうどう}',
   'Lär dig förklara när det är ett brott att sprida uppgifter om någon och hur medierna skyddar enskilda människor.',
   '{人|ひと}についての{情報|じょうほう}を{広|ひろ}めることがいつ{犯罪|はんざい}になるのか、そしてメディアが{個人|こじん}をどう{守|まも}るのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['medier', 'juridik', 'brott'])
