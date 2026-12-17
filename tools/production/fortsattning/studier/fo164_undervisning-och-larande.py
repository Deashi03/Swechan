import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.pedagogisk.1', examples=[{'sv': 'Han förklarade på ett pedagogiskt sätt.', 'ja': '{彼|かれ}は{分|わ}かりやすく{説明|せつめい}しました。'},
    {'sv': 'Museet har pedagogiska visningar för skolklasser.', 'ja': 'その{博物館|はくぶつかん}には、{学校|がっこう}のクラス{向|む}けの{教育的|きょういくてき}な{見学|けんがく}ツアーがあります。'}])

reading = ('Två lärare, två sätt', [
 'Jonas och Karin undervisar på samma skola. Jonas är ny som lärare, och Karin har undervisat i tjugo år. De har ofta långa samtal om pedagogik när de dricker kaffe.',
 'När Karin började jobba var undervisningen mest katederundervisning. Hon stod längst fram och pratade, och eleverna skrev av tavlan. Inlärning betydde att man lärde sig saker utantill. – Jag trodde att jag skulle förmedla kunskap, och att eleverna bara skulle ta till sig den, säger hon.',
 'I dag tänker hon annorlunda. Hon vill att eleverna ska vara engagerade och fråga mycket. Därför blandar hon olika undervisningsmetoder: hon pratar en kort stund vid tavlan, och sedan diskuterar eleverna, testar saker själva eller spelar spel.',
 'Jonas tycker att det svåraste är att motivera alla elever. Karin säger att man ska börja med elevernas förkunskaper och deras nyfikenhet. – Lärandet blir bättre när eleverna känner att ämnet har med deras liv att göra. Det är inte så svårt att vara pedagogisk, säger hon.',
 'Karin låter också eleverna vara med och planera. Varje termin frågar hon klassen vad de vill arbeta med och hur. – Elevinflytande står i skollagen, och det gör eleverna mer engagerade, säger hon. Skolans elevråd har dessutom bett alla lärare att fråga eleverna oftare.',
 'Jonas tycker att Karin är en fantastisk pedagog. Själv lär han sig något nytt varje dag. – Att lära ut är också att lära sig, säger han. Livslångt lärande gäller lärare också.',
 ], [
 ch('q1', 'detail', 'Hur länge har Karin undervisat?', ['I tjugo år', 'I två år', 'I tio år', 'I ett år'],
    'Karin har undervisat i tjugo år.',
    'カリンは{二十年|にじゅうねん}{教|おし}えています。', correct=2),
 ch('q2', 'usage', 'Vad betyder katederundervisning i texten?', ['Läraren pratar och eleverna lyssnar', 'Eleverna arbetar i grupp', 'Eleverna testar saker själva', 'Läraren spelar spel med eleverna'],
    'Hon stod längst fram och pratade, och eleverna skrev av tavlan.',
    '{先生|せんせい}が{前|まえ}で{話|はな}し、{生徒|せいと}は{聞|き}いて{書|か}き{写|うつ}す{授業|じゅぎょう}です。', correct=3),
 ch('q3', 'inference', 'Varför blandar Karin olika undervisningsmetoder?', ['Hon vill att eleverna ska vara engagerade', 'Skolan har för lite pengar', 'Jonas har sagt att hon ska göra det', 'Eleverna vill bara skriva av tavlan'],
    'Därför blandar hon olika undervisningsmetoder: hon pratar en kort stund vid tavlan, och sedan diskuterar eleverna, testar saker själva eller spelar spel.',
    '{生徒|せいと}に{熱心|ねっしん}に{参加|さんか}してほしいからです。', correct=1),
 tf('q4', 'detail', 'Jonas tycker att det är lätt att motivera alla elever.', False,
    'Jonas tycker att det svåraste är att motivera alla elever.',
    'ヨナスは、すべての{生徒|せいと}のやる{気|き}を{引|ひ}き{出|だ}すのがいちばん{難|むずか}しいと{思|おも}っています。'),
 tf('q5', 'detail', 'Elevrådet vill att lärarna ska fråga eleverna mer sällan.', False,
    'Skolans elevråd har dessutom bett alla lärare att fråga eleverna oftare.',
    '{生徒会|せいとかい}は、{先生|せんせい}たちに{生徒|せいと}の{意見|いけん}をもっとよく{聞|き}くよう{頼|たの}んでいます。'),
 ])
conv = ('Ni pratar om bra och dålig undervisning.', ['Vilken lärare har du lärt dig mest av? Varför?', 'Vilka undervisningsmetoder tycker du om?', 'Hur var undervisningen i skolan i ditt land?', 'Hur kan elever få mer inflytande i skolan?'])
fo(164, 'undervisning-och-larande', 'Undervisning och lärande', '{教|おし}えることと{学|まな}ぶこと',
   'Lär dig prata om undervisning och lärande: hur en lärare kan undervisa, vilka metoder som finns och vad som hjälper elever att lära sig.',
   '{先生|せんせい}の{教|おし}え{方|かた}、いろいろな{教授法|きょうじゅほう}、{生徒|せいと}の{学|まな}びを{助|たす}けるものなど、{教育|きょういく}と{学|まな}びについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['utbildning', 'pedagogik'])
