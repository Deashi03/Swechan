import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När vädret blir farligt', [
 'En kväll i januari går SMHI ut med en vädervarning för hela kusten. Ett snöoväder är på väg från havet, med mycket snö och hård vind. Varningen är gul, men redan nästa morgon höjs varningsnivån till orange.',
 'Sedan 2021 har SMHI tre färger för sina varningar: gul, orange och röd. Färgen säger inte bara hur mycket snö det kommer, utan hur stora problem vädret kan ge för människor och samhälle. En förvarning några dagar innan gör att kommuner och företag hinner förbereda sig.',
 'Ändå blir det snökaos. Bussar står still, tåg blir inställda och många bilar kör fast i backarna. På landet är en del familjer insnöade i sina hus i flera dagar, tills plogbilen kommer. I radion säger man att var och en bör hålla sig uppdaterad om vädret och inte köra bil i onödan.',
 'Farligt väder kan också komma på sommaren. Om det inte regnar på flera veckor blir skogen och gräset torra, och det är lätt att det börjar brinna. Då kan kommunen besluta om grillförbud, och man får inte grilla i skogen eller på stranden.',
 'Förr var bränder ett ännu större problem, eftersom många städer var byggda av trä. När en stad hade brunnit ner, byggde man ofta breda gator och brandgator, så att elden inte skulle kunna sprida sig lika lätt nästa gång.'],
 [ch('q1', 'detail', 'Vilken varningsnivå hade SMHI nästa morgon?', ['Orange', 'Gul', 'Röd', 'Grön'],
     'Varningen är gul, men redan nästa morgon höjs varningsnivån till orange.', '{翌朝|よくあさ}、{警報|けいほう}レベルはオレンジに{引|ひ}き{上|あ}げられました。'),
  tf('q2', 'detail', 'Färgen på en varning säger bara hur mycket snö som kommer.', False,
     'Färgen säger inte bara hur mycket snö det kommer, utan hur stora problem vädret kan ge för människor och samhälle.', '{色|いろ}は、{雪|ゆき}の{量|りょう}だけでなく、{人|ひと}や{社会|しゃかい}にどのくらい{大|おお}きな{問題|もんだい}が{出|で}るかを{示|しめ}します。'),
  ch('q3', 'usage', 'Varför är en förvarning några dagar innan bra?', ['Kommuner och företag hinner förbereda sig.', 'Snön kommer inte alls.', 'Bussarna går snabbare.', 'Man får grilla i skogen.'],
     'En förvarning några dagar innan gör att kommuner och företag hinner förbereda sig.', '{数日前|すうじつまえ}に{予告|よこく}があれば、{自治体|じちたい}や{会社|かいしゃ}は{準備|じゅんび}する{時間|じかん}があります。'),
  tf('q4', 'inference', 'Familjerna på landet kunde inte åka någonstans förrän plogbilen hade kommit.', True,
     'På landet är en del familjer insnöade i sina hus i flera dagar, tills plogbilen kommer.', '{除雪車|じょせつしゃ}が{来|く}るまで、{家族|かぞく}は{雪|ゆき}で{家|いえ}に{閉|と}じ{込|こ}められていました。'),
  ch('q5', 'detail', 'Varför byggde man brandgator i gamla städer?', ['Så att elden inte skulle sprida sig lika lätt', 'Så att snön skulle smälta', 'Så att bussarna skulle få plats', 'Så att man kunde grilla där'],
     'När en stad hade brunnit ner, byggde man ofta breda gator och brandgator, så att elden inte skulle kunna sprida sig lika lätt nästa gång.', '{火|ひ}が{燃|も}え{広|ひろ}がりにくくするために、{防火帯|ぼうかたい}が{作|つく}られました。')])
conv = ('Ni pratar om farligt väder och varningar.',
 ['Har du varit med om ett snöoväder eller snökaos? Vad hände?', 'Hur håller du dig uppdaterad om vädret?',
  'Vilka vädervarningar är vanliga i Japan?', 'Tycker du att grillförbud är bra? Varför?'])
F = [('SMHI införde i oktober 2021 ett nytt varningssystem med gula, orange och röda varningar som bygger på vilka konsekvenser vädret väntas få.', 'SMHI, ”Varningar och meddelanden”', 'aldrig'),
     ('Kommuner (räddningstjänsten) och länsstyrelser kan besluta om eldningsförbud, som ofta även gäller grillning, när brandrisken är hög.', 'MSB, ”Eldningsförbud”', 'aldrig')]
fd(463, 'snoovader-och-halka', 'Snöoväder och halka', '{吹雪|ふぶき}と{凍結|とうけつ}',
   'Lär dig ord för farligt väder, vädervarningar och vad som händer när ett snöoväder eller en torka slår till.',
   '{危険|きけん}な{天気|てんき}や{気象警報|きしょうけいほう}、{吹雪|ふぶき}や{干|かん}ばつのときに{起|お}こることを{表|あらわ}す{言葉|ことば}を{学|まな}びます。',
   'B1', reading, conv, tags=['väder', 'samhälle'], factSources=F)
