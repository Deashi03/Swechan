import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

reading = ('Skolor i siffror', [
 'När man jämför skolor i olika länder behöver man siffror. Den mest kända kunskapsmätningen testar elever som är 15 år i läsförståelse, matematik och naturvetenskap. Alla elever gör samma prov, så att skolresultaten går att jämföra mellan länderna.',
 'Efter varje mätning gör tidningarna en rankning, och man läser om vilket land som ligger först. Men forskare vill också veta varför resultaten skiljer sig. Därför tittar de på klasstorlek, alltså hur många elever det går i en klass, och på lärartäthet, alltså hur många lärare det finns per hundra elever.',
 'En annan fråga är nivågruppering. I vissa länder delas eleverna tidigt in i grupper eller skolor efter hur mycket de kan. I Sverige och Finland går alla i samma skola länge. Forskarna är inte helt överens om vilket system som ger bäst resultat.',
 'Siffrorna säger också något om ett helt land. Utbildningsnivån i Sverige har stigit mycket sedan mitten av 1900-talet, och i dag läser många unga vidare efter gymnasiet. Det är också vanligt att en del av utbildningen görs i ett annat land.',
 'Den som vill bli utlandsstudent tittar ofta på universitetens rankning. Men det finns annat att tänka på. I många länder är studieavgiften hög, och den måste man kunna betala. Jonas, som läste två år i USA, säger: – Rankningen var inte det viktigaste. Under min utlandsvistelse lärde jag mig mest av människorna jag träffade.',
 ], [
 ch('q1', 'detail', 'Vilka elever testas i den mest kända kunskapsmätningen?', ['Elever som är 15 år', 'Elever som är 10 år', 'Studenter på universitetet', 'Alla vuxna'],
    'Den mest kända kunskapsmätningen testar elever som är 15 år i läsförståelse, matematik och naturvetenskap.',
    '15{歳|さい}の{生徒|せいと}が{対象|たいしょう}です。'),
 ch('q2', 'usage', 'Vad betyder hög lärartäthet?', ['Att det finns många lärare per elev', 'Att klasserna är stora', 'Att lärarna är mycket duktiga', 'Att skolan ligger i en stor stad'],
    'Därför tittar de på klasstorlek, alltså hur många elever det går i en klass, och på lärartäthet, alltså hur många lärare det finns per hundra elever.',
    '{生徒|せいと}の{数|かず}に{対|たい}して{教員|きょういん}が{多|おお}いという{意味|いみ}です。'),
 tf('q3', 'detail', 'Forskarna är överens om att nivågruppering ger bäst resultat.', False,
    'Forskarna är inte helt överens om vilket system som ger bäst resultat.',
    'どの{制度|せいど}がいちばんよいか、{研究者|けんきゅうしゃ}の{意見|いけん}は{一致|いっち}していません。'),
 tf('q4', 'inference', 'Fler svenskar har en lång utbildning i dag än för 70 år sedan.', True,
    'Utbildningsnivån i Sverige har stigit mycket sedan mitten av 1900-talet, och i dag läser många unga vidare efter gymnasiet.',
    '{教育水準|きょういくすいじゅん}が{大|おお}きく{上|あ}がったので、{長|なが}い{教育|きょういく}を{受|う}けた{人|ひと}が{増|ふ}えています。'),
 ch('q5', 'inference', 'Vad var viktigast för Jonas när han studerade i USA?', ['Människorna han träffade', 'Universitetets rankning', 'Den låga studieavgiften', 'Klasstorleken'],
    'Under min utlandsvistelse lärde jag mig mest av människorna jag träffade.',
    'ヨナスにとっては、{出会|であ}った{人々|ひとびと}から{学|まな}んだことがいちばん{大切|たいせつ}でした。'),
 ])
conv = ('Ni pratar om att jämföra skolor och om att studera utomlands.', ['Hur många elever gick i din klass?', 'Är det bra eller dåligt att dela in elever efter nivå?', 'Vad tycker du om rankningar av skolor och universitet?', 'Vad skulle du tänka på om du ville bli utlandsstudent?'])
fo(212, 'jamfora-skolor-och-studera-utomlands', 'Jämföra skolor och studera utomlands', '{学校|がっこう}の{比較|ひかく}と{留学|りゅうがく}',
   'Du lär dig förklara hur man mäter och jämför skolor i olika länder, vad siffrorna kan och inte kan visa, och vad man bör tänka på när man väljer att studera utomlands.',
   'さまざまな{国|くに}の{学校|がっこう}をどう{測|はか}って{比|くら}べるか、{数字|すうじ}で{何|なに}がわかり{何|なに}がわからないか、そして{留学先|りゅうがくさき}を{選|えら}ぶときに{何|なに}を{考|かんが}えるべきかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'världen'], factSources=[
   ('PISA testar 15-åringar i läsförståelse, matematik och naturvetenskap.', 'OECD, PISA', 'årligen'),
   ('Studieavgifter för studenter från länder utanför EU/EES och Schweiz infördes i Sverige hösten 2011.', 'Universitets- och högskolerådet (UHR)', 'aldrig')])
