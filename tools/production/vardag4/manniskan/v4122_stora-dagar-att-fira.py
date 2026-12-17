import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En helg med många fester', [
 'Karins mamma Eva fyller jämnt i maj. Hon blir sextio, men hon vill inte ha någon fest. – Jag har inte tid, säger hon. Det är också årsdagen av hennes och pappas bröllop, och de har silverbröllop samma helg.',
 'Karin och hennes bror Johan planerar därför en överraskningsfest. De bjuder in släkt och vänner och ber alla att inte säga något. Pappa vet om det och lovar att ta med mamma på en promenad på eftermiddagen.',
 'På lördagen kommer femtio gäster till föreningshuset. Alla är festklädda, och bordet är fullt av blommor. När mamma kommer in ropar alla ”Grattis!”. Hon blir så förvånad att hon börjar gråta.',
 'Kollegorna från skolan där hon arbetar uppvaktar henne med en sång. Skolan har för övrigt sitt eget jubileum i höst, för den fyller hundra år. Sedan håller jubilaren ett kort tal och tackar alla.',
 'Sist reser sig mormor och morfar. De har firat guldbröllop för länge sedan. – Det här är den bästa bemärkelsedag vi har varit på, säger morfar, och alla skålar.'],
 [ch('q1', 'detail', 'Hur gammal blir Karins mamma?', ['Sextio år', 'Femtio år', 'Tjugofem år', 'Hundra år'],
     'Hon blir sextio, men hon vill inte ha någon fest.', 'お{母|かあ}さんのエーヴァは60{歳|さい}になります。'),
  tf('q2', 'detail', 'Mamma vet om festen innan.', False,
     'Karin och hennes bror Johan planerar därför en överraskningsfest.', 'カリンとヨハンはサプライズパーティーを{計画|けいかく}しているので、お{母|かあ}さんは{何|なに}も{知|し}りません。'),
  ch('q3', 'usage', 'Hur länge har mamma och pappa varit gifta?', ['I tjugofem år', 'I femtio år', 'I sextio år', 'I hundra år'],
     'Det är också årsdagen av hennes och pappas bröllop, och de har silverbröllop samma helg.', '「silverbröllop」は{結婚|けっこん}25{年|ねん}の{銀婚式|ぎんこんしき}です。'),
  ch('q4', 'usage', 'Vem är jubilaren på festen?', ['Mamma Eva', 'Karin', 'Morfar', 'Pappa'],
     'Sedan håller jubilaren ett kort tal och tackar alla.', 'お{祝|いわ}いされている{主役|しゅやく}は、60{歳|さい}になるお{母|かあ}さんのエーヴァです。'),
  tf('q5', 'inference', 'Mormor och morfar har varit gifta i mer än femtio år.', True,
     'De har firat guldbröllop för länge sedan.', '{金婚式|きんこんしき}（{結婚|けっこん}50{年|ねん}）はずっと{前|まえ}に{祝|いわ}ったので、50{年|ねん}{以上|いじょう}{結婚|けっこん}しています。')])
conv = ('Ni pratar om fester och viktiga dagar i livet.',
 ['Hur firar man när någon fyller jämnt i ditt land?', 'Har du varit på en överraskningsfest? Hur var det?',
  'Vilka årsdagar firar du?', 'Hur firar man silverbröllop eller guldbröllop i Japan?'])
v4(122, 'stora-dagar-att-fira', 'Stora dagar att fira', '{大切|たいせつ}なお{祝|いわ}いの{日|ひ}',
   'Lär dig prata om stora födelsedagar, bröllopsdagar och andra fester och om hur man gratulerar någon i Sverige.',
   '{節目|ふしめ}の{誕生日|たんじょうび}や{結婚記念日|けっこんきねんび}などのお{祝|いわ}いについて{話|はな}し、スウェーデンでどうやってお{祝|いわ}いを{言|い}うかが{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'fest', 'familj'])
