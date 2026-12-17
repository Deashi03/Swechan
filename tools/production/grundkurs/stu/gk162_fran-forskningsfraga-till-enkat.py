import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.respondent.1', explanation={
 'sv': 'Respondent är ett fackord för den som svarar på en enkät eller på frågor från en forskare. I vardagen säger man hellre de som svarade.',
 'ja': '「respondent」は、アンケートや{研究者|けんきゅうしゃ}の{質問|しつもん}に{答|こた}える{人|ひと}を{指|さ}す{専門用語|せんもんようご}です。ふだんは「de som svarade（{答|こた}えた{人|ひと}たち）」と{言|い}うほうが{多|おお}いです。'})
reading = ('Karins enkät', [
 'Karin ska skriva en uppsats. Hennes första frågeställning var: Hur har studenter det? Hennes handledare tyckte att den var för bred. – Du måste precisera vad du vill veta, sa hon.',
 'Karin skrev en problemformulering. Många studenter arbetar vid sidan av studierna, och det kan göra att de ligger efter. Men ingen vet hur vanligt det är på hennes universitet. Ur problemformuleringen kom en tydlig forskningsfråga: Hur många timmar i veckan arbetar studenterna, och hur påverkar det studierna?',
 'I avgränsningen bestämde hon att hon bara skulle fråga studenter på första året. Hon kunde inte fråga alla, så hon gjorde ett urval på trehundra studenter. Urvalet skulle vara representativt, med lika många från varje utbildning.',
 'Sedan skrev hon enkäten. De flesta frågorna hade fyra svarsalternativ, till exempel ”inte alls”, ”lite”, ”ganska mycket” och ”mycket”. Det gör det lätt att räkna svaren.',
 'Men bara hundrafemtio av de trehundra svarade. Bortfallet var alltså hälften. Karin såg också att nästan alla respondenter kom från två utbildningar. Därför skrev hon i uppsatsen att resultaten inte säger något säkert om alla studenter.'],
 [ch('q1', 'detail', 'Vad tyckte handledaren om Karins första frågeställning?', ['Att den var för bred', 'Att den var för kort', 'Att den var mycket bra', 'Att den redan hade ett svar'],
     'Hennes handledare tyckte att den var för bred.', '{指導教員|しどうきょういん}は、その{問|と}いが{広|ひろ}すぎると{思|おも}いました。'),
  ch('q2', 'usage', 'Vad bestämde Karin i avgränsningen?', ['Att bara fråga studenter på första året', 'Att fråga alla studenter', 'Att inte göra någon enkät', 'Att bara använda fyra frågor'],
     'I avgränsningen bestämde hon att hon bara skulle fråga studenter på första året.', '{範囲|はんい}を{一年生|いちねんせい}だけに{限定|げんてい}しました。'),
  tf('q3', 'detail', 'De flesta frågorna i enkäten hade fyra svarsalternativ.', True,
     'De flesta frågorna hade fyra svarsalternativ, till exempel ”inte alls”, ”lite”, ”ganska mycket” och ”mycket”.', 'ほとんどの{質問|しつもん}には{選択肢|せんたくし}が{四|よっ}つありました。'),
  tf('q4', 'inference', 'Karins resultat säger något säkert om alla studenter.', False,
     'Därför skrev hon i uppsatsen att resultaten inte säger något säkert om alla studenter.', '{無回答|むかいとう}が{多|おお}く、{回答者|かいとうしゃ}も{偏|かたよ}っていたので、{結果|けっか}はすべての{学生|がくせい}について{確|たし}かなことを{言|い}えません。'),
  ch('q5', 'usage', 'Hur stort var bortfallet i Karins undersökning?', ['Hälften', 'Ingenting', 'Bara tio personer', 'Nästan alla'],
     'Bortfallet var alltså hälften.', '{答|こた}えなかった{人|ひと}は{半分|はんぶん}でした。')])
conv = ('Ni pratar om hur man gör en undersökning med en enkät.',
 ['Vilken forskningsfråga skulle du vilja undersöka med en enkät?', 'Hur gör man ett urval som är representativt?',
  'Varför svarar många människor inte på enkäter? Hur kan man få ett mindre bortfall?', 'Vilka svarsalternativ tycker du är bra eller dåliga i en enkät?'])
gk(162, 'fran-forskningsfraga-till-enkat', 'Från forskningsfråga till enkät', '{研究課題|けんきゅうかだい}からアンケートへ',
   'Lär dig hur man går från ett brett ämne till en tydlig fråga, och hur man planerar en enkät så att svaren går att lita på.',
   '{広|ひろ}いテーマからはっきりした{問|と}いを{立|た}てる{方法|ほうほう}と、{信頼|しんらい}できる{答|こた}えが{得|え}られるようにアンケートを{計画|けいかく}する{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'forskning', 'metod'])
