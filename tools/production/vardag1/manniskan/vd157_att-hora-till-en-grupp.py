import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Elsa byter skola', [
 'Elsa är tolv år. På sin gamla skola var hon utstött i två år. Ingen ville sitta bredvid henne, och ingen pratade med henne i skolan. Därför bestämde hennes föräldrar att hon skulle byta skola.',
 'Första dagen i den nya klassen var hon rädd. Hon kände sig utanför när de andra skrattade åt saker som hon inte förstod. Som utomstående var det svårt att veta vad de pratade om.',
 'Men klassen var mer välkomnande än hon trodde. Läraren Lena bad en flicka som heter Ida att visa Elsa runt. Ida såg till att inkludera henne i allt, både i klassrummet och på skolgården.',
 'Efter en månad började Elsa spela handboll i samma lag som Ida. Laget har en stark vi-känsla, och alla hejar på varandra. Snart var Elsa en i gänget. – Nu känner jag att jag hör till här, sa hon till sin mamma.',
 'Elsas mamma är glad men tänker ofta på dem som inte har samma tur. Hon vet att utanförskap kan börja redan i skolan. Det är viktigt att alla barn får chansen att passa in, tänker hon, men också att de får vara sig själva.'],
 [ch('q1', 'detail', 'Varför bytte Elsa skola?', ['Hon var utstött på sin gamla skola', 'Familjen flyttade', 'Hon ville spela handboll', 'Den gamla skolan stängde'],
     'På sin gamla skola var hon utstött i två år.', '{前|まえ}の{学校|がっこう}で、2{年間|ねんかん}{仲間|なかま}はずれにされていたからです。'),
  tf('q2', 'detail', 'Elsa kände sig utanför första dagen.', True,
     'Hon kände sig utanför när de andra skrattade åt saker som hon inte förstod.', 'ほかの{子|こ}たちがわからないことで{笑|わら}っているとき、エルサは{疎外感|そがいかん}を{覚|おぼ}えました。'),
  ch('q3', 'usage', 'Ida ”inkluderar” Elsa. Vad gör hon?', ['Hon låter Elsa vara med i allt', 'Hon hjälper Elsa med läxorna', 'Hon pratar illa om Elsa', 'Hon säger nej till Elsa'],
     'Ida såg till att inkludera henne i allt, både i klassrummet och på skolgården.', 'イーダは、{教室|きょうしつ}でも{校庭|こうてい}でも、エルサを{仲間|なかま}に{入|い}れるようにしました。'),
  ch('q4', 'inference', 'Hur mår Elsa efter en månad?', ['Hon känner att hon hör till', 'Hon vill byta skola igen', 'Hon känner sig utstött', 'Hon är rädd för laget'],
     '– Nu känner jag att jag hör till här, sa hon till sin mamma.', 'エルサは、{自分|じぶん}にもここに{居場所|いばしょ}があると{感|かん}じています。'),
  tf('q5', 'inference', 'Elsas mamma tror att alla barn har samma tur som Elsa.', False,
     'Elsas mamma är glad men tänker ofta på dem som inte har samma tur.', 'お{母|かあ}さんは、エルサのように{運|うん}がよくない{子|こ}どもたちのことをよく{考|かんが}えます。')])
conv = ('Ni pratar om att höra till en grupp.',
 ['Har du känt dig utanför någon gång? Vad hände?', 'Hur kan man inkludera en ny person i en klass eller på ett jobb?',
  'Är det viktigare att passa in i Japan än i Sverige, tror du?', 'I vilken grupp känner du en stark vi-känsla?'])
vd(157, 'att-hora-till-en-grupp', 'Att höra till en grupp', 'グループの{一員|いちいん}になる',
   'Lär dig prata om hur det känns att stå utanför eller höra till, och om hur man kan ta emot en ny person i en grupp.',
   '{仲間|なかま}に{入|はい}れないときや、グループの{一員|いちいん}だと{感|かん}じるときの{気持|きも}ち、{新|あたら}しい{人|ひと}をグループに{迎|むか}え{入|い}れる{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['gemenskap', 'skola', 'tillhörighet'])
