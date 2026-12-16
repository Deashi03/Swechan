import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad marken består av', [
 'Ovanpå berggrunden ligger ett lager av löst material, som kallas jordarter. I Sverige har de flesta jordarter bildats under och efter istiden. Morän, sand, grus och lera är några exempel.',
 'Det viktigaste sättet att skilja jordarterna åt är kornstorleken. Grus har korn som är större än två millimeter. Ett sandkorn är mindre, men man kan fortfarande se det med blotta ögat. Silt har ännu mindre korn, och lerkornen är så små att man bara kan se dem i mikroskop.',
 'Kornstorleken bestämmer hur jorden beter sig. En sandig jord släpper snabbt igenom vatten och torkar fort efter regn. Den är lätt att gräva i men håller inte så mycket näring. En lerjord håller kvar både vatten och näring, men den kan bli hård och spricka när den torkar. Silt ligger mittemellan och kan bli mycket instabil när den blir blöt.',
 'Bra jord för odling innehåller också organiskt material, det vill säga rester av växter och djur som har levt. Maskar och små djur blandar ner det i jorden. Då blir jorden lucker, med många små hål där luft och vatten kan komma in och där rötterna kan växa.',
 'Med tiden förändras de översta lagren av klimatet, växterna och djuren. Den förändrade delen kallas jordmån. Om man gräver en grop rakt ner, kan man se markprofilen, alltså jordens olika lager. Överst ligger ofta ett mörkt lager med mycket organiskt material. Längre ner blir jorden ljusare, och till sist kommer man ner till den jordart som allt har bildats ur.'],
 [ch('q1', 'detail', 'Hur stora är kornen i grus?', ['Större än två millimeter', 'Mindre än ett sandkorn', 'Så små att man behöver mikroskop', 'Lika stora som silt'],
     'Grus har korn som är större än två millimeter.', '{砂利|じゃり}の{粒|つぶ}は2ミリメートルより{大|おお}きいです。'),
  tf('q2', 'detail', 'En sandig jord torkar fort efter regn.', True,
     'En sandig jord släpper snabbt igenom vatten och torkar fort efter regn.', '{砂|すな}の{多|おお}い{土|つち}は{水|みず}をすぐに{通|とお}し、{雨|あめ}の{後|あと}すぐに{乾|かわ}きます。'),
  ch('q3', 'usage', 'Vad betyder det att jorden är lucker?', ['Den har många små hål för luft och vatten', 'Den är hård och spricker', 'Den består bara av sand', 'Den saknar organiskt material'],
     'Då blir jorden lucker, med många små hål där luft och vatten kan komma in och där rötterna kan växa.', 'ふかふかの{土|つち}には、{空気|くうき}や{水|みず}が{入|はい}り、{根|ね}が{伸|の}びられる{小|ちい}さな{穴|あな}がたくさんあります。'),
  tf('q4', 'inference', 'En lerjord är bättre än en sandig jord på att hålla kvar näring.', True,
     'En lerjord håller kvar både vatten och näring, men den kan bli hård och spricka när den torkar.', '{粘土質|ねんどしつ}の{土|つち}は{水|みず}も{養分|ようぶん}も{保|たも}ちます。'),
  ch('q5', 'inference', 'Varför är det översta lagret i markprofilen ofta mörkt?', ['Det har mycket organiskt material', 'Det består av lera', 'Det är blött', 'Det ligger närmast berget'],
     'Överst ligger ofta ett mörkt lager med mycket organiskt material.', 'いちばん{上|うえ}には、{有機物|ゆうきぶつ}の{多|おお}い{黒|くろ}っぽい{層|そう}があることが{多|おお}いです。')])
conv = ('Ni pratar om jord, odling och vad man ser när man gräver.',
 ['Har du odlat något? Hur var jorden?', 'Vilken sorts jord tror du finns där du bor?',
  'Varför är maskar viktiga i en trädgård?', 'Vad skulle du vilja odla om du hade en egen bit mark?'])
fd(532, 'jordarter-och-jordman', 'Jordarter och jordmån', '{土|つち}の{種類|しゅるい}と{土壌|どじょう}',
   'Lär dig skilja mellan olika jordarter efter kornstorlek, förklara hur de påverkar odling och beskriva vad man ser i en markprofil.',
   '{粒|つぶ}の{大|おお}きさで{土|つち}の{種類|しゅるい}を{見分|みわ}け、それが{栽培|さいばい}にどう{影響|えいきょう}するかを{説明|せつめい}し、{土壌断面|どじょうだんめん}に{何|なに}が{見|み}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'jord'])
