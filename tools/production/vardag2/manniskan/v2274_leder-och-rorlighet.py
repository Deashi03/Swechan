import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.led-kropp.3', examples=[{'sv': 'Barnen gick på led till bussen.', 'ja': '{子|こ}どもたちは{一列|いちれつ}に{並|なら}んでバスまで{歩|ある}きました。'}])
fix('s.stel.2', defSv='Om en person eller en stämning: inte lugn och naturlig, så att det känns svårt att prata.')

reading = ('Övningar med mormor', [
 'Elsas mormor Ingrid är 78 år. I våras fick hon en ny höftled, och nu gör hon enkla övningar varje morgon för rörligheten.',
 '– På morgonen är jag stel, säger hon till Elsa. Det knakar i knäleden och i fingerlederna. Men stelheten går över när jag har rört på mig en stund.',
 'Elsa gör övningarna tillsammans med henne. Först vrider de på huvudet åt höger och åt vänster. Sedan rullar de med axlarna och lyfter armarna långsamt.',
 '– Var försiktig med axelleden, säger mormor. Min axel gick ur led en gång när jag ramlade på isen. Till sist sitter de på varsin stol och böjer och sträcker fötterna.',
 '– Varje led i kroppen mår bra av att röra på sig, säger mormor. Även dina, Elsa! Elsa skrattar. Hon sitter vid datorn hela dagarna, så hon vet att mormor har rätt.'],
 [ch('q1', 'detail', 'Varför gör mormor övningar varje morgon?', ['För rörligheten', 'För att gå ner i vikt', 'För att hon är trött', 'För att hon har ont i huvudet'],
     'I våras fick hon en ny höftled, och nu gör hon enkla övningar varje morgon för rörligheten.', '{股関節|こかんせつ}を{新|あたら}しくしたので、{体|からだ}がよく{動|うご}くように{毎朝|まいあさ}{運動|うんどう}しています。'),
  ch('q2', 'usage', 'Var knakar det för mormor?', ['I knäleden och fingerlederna', 'I axeln', 'I ryggen', 'I nacken'],
     'Det knakar i knäleden och i fingerlederna.', 'ひざと{指|ゆび}の{関節|かんせつ}がポキッと{鳴|な}ります。'),
  tf('q3', 'detail', 'Mormors stelhet går över när hon har rört på sig.', True,
     'Men stelheten går över när jag har rört på mig en stund.', 'しばらく{体|からだ}を{動|うご}かすと、こわばりは{治|おさ}まります。'),
  ch('q4', 'detail', 'Vad hände med mormors axel en gång?', ['Den gick ur led', 'Den bröts', 'Hon fick en ny', 'Den blev stel'],
     'Min axel gick ur led en gång när jag ramlade på isen.', '{氷|こおり}の{上|うえ}で{転|ころ}んで、{肩|かた}が{脱臼|だっきゅう}しました。'),
  tf('q5', 'inference', 'Elsa behöver också röra på sig mer.', True,
     'Hon sitter vid datorn hela dagarna, så hon vet att mormor har rätt.', 'エルサは{一日中|いちにちじゅう}パソコンの{前|まえ}に{座|すわ}っているので、{体|からだ}を{動|うご}かす{必要|ひつよう}があります。'),
 ])
conv = ('Ni pratar om leder, stelhet och hur man håller kroppen rörlig.',
 ['Brukar du vara stel på morgonen?', 'Hur rör du på dig under en vanlig dag?',
  'Vad kan man göra för att få bättre rörlighet?', 'Knakar det i dina leder ibland?'])
v2(274, 'leder-och-rorlighet', 'Leder och rörlighet', '{関節|かんせつ}と{体|からだ}の{動|うご}き',
   'Lär dig prata om kroppens leder, om att vara stel och om enkla övningar som gör kroppen rörligare.',
   '{体|からだ}の{関節|かんせつ}や{体|からだ}のこわばり、{体|からだ}を{動|うご}きやすくする{簡単|かんたん}な{運動|うんどう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kropp', 'hälsa', 'rörelse'])
