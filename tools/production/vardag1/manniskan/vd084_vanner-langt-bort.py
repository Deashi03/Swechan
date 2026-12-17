import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.gruppchatt.1', examples=[{'sv': 'Vi har en gruppchatt där vi skriver varje dag.', 'ja': '{私|わたし}たちにはグループチャットがあって、{毎日|まいにち}メッセージを{送|おく}り{合|あ}っています。'}])
reading = ('Aiko och Yuki', [
 'Aikos bästa vän Yuki bor i Osaka, och Aiko bor i Sverige. De är vänner på distans. En långdistansvänskap är inte alltid lätt.',
 'När Aiko flyttade lovade de att hålla kontakten. – Vi ses! sa Yuki på flygplatsen. – Jag tänker på dig, sa Aiko. Först skrev de långa brev till varandra, nästan som brevvänner. Nu skriver de i en gruppchatt med andra gamla vänner.',
 'Yuki skickar ofta röstmeddelanden, och varje månad videochattar de. I våras köpte Yuki en flygbiljett och gjorde ett överraskningsbesök i Stockholm.',
 'Aiko har också gamla vänner som hon har tappat kontakten med. De gled isär med åren. Ibland får hon ett livstecken från någon av dem.',
 'Förra året fick hon kontakt igen med en vän från skolan. De träffades i Tokyo och pratade hela natten. Aiko tycker att det är värt att hålla vänskapen vid liv.'],
 [ch('q1', 'detail', 'Var bor Yuki?', ['I Osaka', 'I Stockholm', 'I Tokyo', 'I Göteborg'],
     'Aikos bästa vän Yuki bor i Osaka, och Aiko bor i Sverige.', 'ユキは{大阪|おおさか}に{住|す}んでいます。'),
  ch('q2', 'detail', 'Hur ofta videochattar de?', ['Varje månad', 'Varje dag', 'Varje år', 'Aldrig'],
     'Yuki skickar ofta röstmeddelanden, och varje månad videochattar de.', 'ふたりは{毎月|まいつき}ビデオ{通話|つうわ}をしています。'),
  tf('q3', 'usage', 'Aiko visste att Yuki skulle komma till Stockholm.', False,
     'I våras köpte Yuki en flygbiljett och gjorde ett överraskningsbesök i Stockholm.', '「överraskningsbesök」は{相手|あいて}が{知|し}らない{訪問|ほうもん}なので、アイコは{知|し}りませんでした。'),
  ch('q4', 'detail', 'Var träffade Aiko vännen från skolan?', ['I Tokyo', 'I Osaka', 'I Sverige', 'I en gruppchatt'],
     'De träffades i Tokyo och pratade hela natten.', 'ふたりは{東京|とうきょう}で{会|あ}って、{一晩中|ひとばんじゅう}{話|はな}しました。'),
  tf('q5', 'inference', 'Aiko tycker att gamla vänner är viktiga.', True,
     'Aiko tycker att det är värt att hålla vänskapen vid liv.', 'アイコは{友情|ゆうじょう}を{続|つづ}ける{価値|かち}があると{思|おも}っています。')])
conv = ('Ni pratar om vänner som bor långt bort.',
 ['Har du vänner som bor i ett annat land?', 'Hur håller du kontakten med dem?', 'Har du glidit isär från någon som du saknar?', 'Har du gjort ett överraskningsbesök någon gång?'])
vd(84, 'vanner-langt-bort', 'Vänner långt bort', '{遠|とお}くに{住|す}む{友達|ともだち}',
   'Lär dig prata om hur du håller en vänskap vid liv när ni bor långt ifrån varandra.',
   '{遠|とお}く{離|はな}れて{住|す}んでいても{友情|ゆうじょう}を{続|つづ}ける{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vänner', 'kontakt'])
