import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ta-upp-kropp.3', explanation={
 'sv': 'När en atom tar upp en elektron, får den fler elektroner än protoner och får en negativ laddning. Icke-metaller, som klor och syre, tar gärna upp elektroner, eftersom de då får ett fullt skal längst ut. Motsatsen är att avge en elektron.',
 'ja': '{原子|げんし}が{電子|でんし}を「ta upp」すると、{電子|でんし}が{陽子|ようし}より{多|おお}くなり、マイナスの{電荷|でんか}をもつようになります。{塩素|えんそ}や{酸素|さんそ}のような{非金属|ひきんぞく}は、いちばん{外側|そとがわ}の{電子殻|でんしかく}が{満|み}たされるので、{電子|でんし}を{受|う}け{取|と}りやすい{性質|せいしつ}があります。{反対|はんたい}は「avge（{放出|ほうしゅつ}する）」です。'})
fix('s.formel.2', defSv='En uträkning som man skriver i en cell, så att datorn räknar ut svaret själv.',
 defJa='セルに{入力|にゅうりょく}する{計算|けいさん}の{式|しき}。コンピューターが{自動的|じどうてき}に{答|こた}えを{出|だ}してくれる。')
fix('s.koldioxid.1', explanation={
 'sv': 'Koldioxid är en gas utan färg och lukt. Kroppens celler gör koldioxid när de använder syre, och den följer med blodet tills man andas ut den. Växter tar upp koldioxid och gör syre. Koldioxid kommer också från bilar och fabriker, och för mycket koldioxid i luften gör att jorden blir varmare.',
 'ja': '「koldioxid」は{色|いろ}もにおいもないガスです。{体|からだ}の{細胞|さいぼう}が{酸素|さんそ}を{使|つか}うときにつくられ、{血液|けつえき}に{乗|の}って{運|はこ}ばれ、{息|いき}といっしょに{吐|は}き{出|だ}されます。{植物|しょくぶつ}は{二酸化炭素|にさんかたんそ}を{取|と}り{込|こ}んで{酸素|さんそ}をつくります。{車|くるま}や{工場|こうじょう}からも{出|で}て、{空気|くうき}{中|ちゅう}に{多|おお}すぎると{地球|ちきゅう}が{暖|あたた}かくなります。'})
reading = ('Hur man skriver och bygger molekyler', [
 'Atomer kan hålla ihop på olika sätt. Ibland avger en atom en elektron, och en annan atom tar upp den. Då får båda en laddning och blir joner. Vanligt salt består av joner av natrium och klor.',
 'Andra atomer delar på elektroner och bildar molekyler. För att visa vad en molekyl består av skriver man en kemisk formel. Vattnets formel är H₂O. Den lilla tvåan kallas index och visar att det finns två väteatomer. Syreatomen har ingen siffra, eftersom det bara finns en.',
 'En formel säger inte hur atomerna sitter ihop. Det visar en strukturformel, där varje bindning ritas som ett streck. För vatten skriver man H–O–H, och då ser man att syreatomen sitter i mitten.',
 'Man kan också bygga en molekylmodell med kulor och pinnar. Två röda kulor blir syrgas, O₂, som vi behöver när vi andas. Två vita kulor blir vätgas, H₂, som är mycket lätt och brinner lätt.',
 'Med en svart kula och två röda bygger man koldioxid, CO₂. Den gasen andas vi ut, och den kommer också från bilar och fabriker.'],
 [ch('q1', 'detail', 'Vad består vanligt salt av?', ['Joner av natrium och klor', 'Molekyler av vätgas', 'Syrgas och koldioxid', 'Bara kolatomer'],
     'Vanligt salt består av joner av natrium och klor.', 'ふつうの{塩|しお}は、ナトリウムと{塩素|えんそ}のイオンでできています。'),
  ch('q2', 'usage', 'Vad visar tvåan i H₂O?', ['Att det finns två väteatomer', 'Att det finns två syreatomer', 'Att molekylen är tung', 'Att vatten är en gas'],
     'Den lilla tvåan kallas index och visar att det finns två väteatomer.', 'H₂Oの2は{添|そ}え{字|じ}で、{水素原子|すいそげんし}が2つあることを{示|しめ}します。'),
  tf('q3', 'detail', 'En vanlig formel visar hur atomerna sitter ihop.', False,
     'En formel säger inte hur atomerna sitter ihop.', '{化学式|かがくしき}は{原子|げんし}のつながり{方|かた}を{示|しめ}しません。それを{示|しめ}すのは{構造式|こうぞうしき}です。'),
  ch('q4', 'detail', 'Vilken gas bygger man med två vita kulor?', ['Vätgas', 'Syrgas', 'Koldioxid', 'Vatten'],
     'Två vita kulor blir vätgas, H₂, som är mycket lätt och brinner lätt.', '{白|しろ}い{玉|たま}2つで{水素|すいそ}ガス（H₂）になります。'),
  tf('q5', 'inference', 'En molekyl koldioxid har tre atomer.', True,
     'Med en svart kula och två röda bygger man koldioxid, CO₂.', '{二酸化炭素|にさんかたんそ}は{炭素|たんそ}1つと{酸素|さんそ}2つで、{原子|げんし}は3つです。')])
conv = ('Ni pratar om kemi i skolan och i vardagen.',
 ['Har du byggt en molekylmodell någon gång? Hur såg den ut?', 'Vilka kemiska formler kommer du ihåg från skolan?',
  'Vad tycker du om bilar som går på vätgas?', 'Hur kan man minska hur mycket koldioxid man släpper ut i vardagen?'])
fo(147, 'molekyler-och-kemiska-formler', 'Molekyler och kemiska formler', '{分子|ぶんし}と{化学式|かがくしき}',
   'Lär dig läsa och skriva enkla kemiska formler, förklara skillnaden mellan formel och strukturformel och beskriva några vanliga gaser.',
   '{簡単|かんたん}な{化学式|かがくしき}を{読|よ}み{書|か}きし、{化学式|かがくしき}と{構造式|こうぞうしき}の{違|ちが}いを{説明|せつめい}し、よく{知|し}られたいくつかの{気体|きたい}について{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'molekyler'])
