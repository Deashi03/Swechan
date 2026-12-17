import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.brottmål.1', defSv='Ett mål i domstol där någon är misstänkt för ett brott.')
reading = ('Tre nivåer av domstolar', [
 'I Sverige finns det två sorters domstolar för de flesta mål. De allmänna domstolarna prövar brottmål och tvister mellan människor eller företag, till exempel om pengar. Förvaltningsdomstolarna prövar i stället beslut från myndigheter.',
 'De allmänna domstolarna har tre nivåer. Nästan alla mål börjar i en tingsrätt, som alltså är första instans. Det finns tingsrätter i alla delar av landet. I ett brottmål består rätten oftast av en domare som är jurist och tre vanliga medborgare som inte är jurister.',
 'När rätten har prövat ett mål kommer den fram till en dom. Den som inte är nöjd med tingsrättens dom kan oftast överklaga till hovrätten, som är andra instans. Det finns sex hovrätter i Sverige. Hovrätten kan låta domen stå kvar eller ändra den.',
 'Den högsta nivån är Högsta domstolen i Stockholm. Den tar bara upp ett fåtal mål varje år, nämligen sådana som är viktiga för hur lagen ska förstås i framtiden. Domarna från Högsta domstolen visar därför alla andra domstolar hur de ska döma i liknande mål.',
 'Att ett mål kan prövas i flera instanser är viktigt för att alla ska kunna lita på domstolarna. Även domare kan göra fel, och då ska det finnas en möjlighet att rätta felet.'],
 [ch('q1', 'detail', 'Var börjar nästan alla mål?', ['I en tingsrätt', 'I hovrätten', 'I Högsta domstolen', 'Hos polisen'],
     'Nästan alla mål börjar i en tingsrätt, som alltså är första instans.', 'ほとんどの{事件|じけん}は{地方裁判所|ちほうさいばんしょ}から{始|はじ}まります。'),
  ch('q2', 'usage', 'Vilket ord passar? Hovrätten är andra … bland de allmänna domstolarna.', ['instans', 'dom', 'mål', 'rätt'],
     'Den som inte är nöjd med tingsrättens dom kan oftast överklaga till hovrätten, som är andra instans.', '{高等裁判所|こうとうさいばんしょ}は{第二審|だいにしん}、つまり2{番目|ばんめ}の「instans（{審級|しんきゅう}）」です。'),
  tf('q3', 'detail', 'Det finns sex hovrätter i Sverige.', True,
     'Det finns sex hovrätter i Sverige.', 'スウェーデンには{高等裁判所|こうとうさいばんしょ}が6つあります。'),
  ch('q4', 'inference', 'Varför tar Högsta domstolen bara upp ett fåtal mål?', ['Den tar bara mål som är viktiga för hur lagen ska förstås', 'Den har bara en domare', 'Den prövar bara beslut från myndigheter', 'Den ligger långt bort från de flesta'],
     'Den tar bara upp ett fåtal mål varje år, nämligen sådana som är viktiga för hur lagen ska förstås i framtiden.', '{将来|しょうらい}の{法律|ほうりつ}の{解釈|かいしゃく}にとって{大切|たいせつ}な{事件|じけん}だけを{取|と}り{上|あ}げるからです。'),
  tf('q5', 'inference', 'Det är bra att ett mål kan prövas i flera instanser, eftersom domare kan göra fel.', True,
     'Även domare kan göra fel, och då ska det finnas en möjlighet att rätta felet.', '{裁判官|さいばんかん}もまちがえることがあるので、それを{正|ただ}す{機会|きかい}が{必要|ひつよう}です。')])
conv = ('Ni pratar om hur domstolarna är ordnade i Sverige och i Japan.',
 ['Varför tror du att vanliga medborgare är med och dömer i tingsrätten?', 'Hur många nivåer av domstolar finns det i Japan?',
  'Vad tycker du om att man kan överklaga en dom?', 'Varför är det viktigt att alla kan lita på domstolarna?'])
fd(87, 'domstolarnas-tre-nivaer', 'Domstolarnas tre nivåer', '{裁判所|さいばんしょ}の{三|みっ}つの{段階|だんかい}',
   'Lär dig förklara hur de svenska domstolarna är ordnade, vad som händer när någon överklagar en dom och varför Högsta domstolen är viktig för alla andra domstolar.',
   'スウェーデンの{裁判所|さいばんしょ}がどのように{組織|そしき}されているか、{判決|はんけつ}に{不服|ふふく}を{申|もう}し{立|た}てると{何|なに}が{起|お}きるか、そしてなぜ{最高裁判所|さいこうさいばんしょ}がほかのすべての{裁判所|さいばんしょ}にとって{重要|じゅうよう}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'domstol'])
