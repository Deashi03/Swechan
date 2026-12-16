import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.lämna-in-på-lagning.1', examples=[{'sv': 'Klockan som jag lämnade in på lagning är klar nu.', 'ja': '{修理|しゅうり}に{出|だ}した{時計|とけい}が、もう{直|なお}りました。'}])
reading = ('Olika tider i samma hem', [
 'Aiko är en riktig morgonmänniska. Hon vaknar klockan sex, även på helgen. Hennes morgonrutin är alltid densamma: en kort promenad, dusch och te vid fönstret.',
 'Erik är tvärtom en kvällsmänniska. Han läser gärna till sent på kvällen och vill helst sova länge på lördagar.',
 'Mia har blivit en nattuggla. Hon tittar på mobilen i sängen och somnar sent. Därför sover hon på oregelbundna tider, och på morgonen är hon trött i skolan.',
 'Leo har en fast kvällsrutin: han badar, borstar tänderna, får en saga och sedan sover han. Han vill göra allt i samma ordning varje kväll. Det är nästan en ritual.',
 'En morgon går Aikos gamla klocka sönder. Hon tar den till en liten affär i centrum. Klockan som hon lämnar in på lagning är en present från hennes mamma. – Reparationen tar en vecka, säger mannen i affären.',
 'Samma dag letar Erik efter sina nycklar. Han hittar dem ingenstans. Till slut ligger de i hans egen jacka.'],
 [ch('q1', 'detail', 'Vad gör Aiko varje morgon?', ['Går en kort promenad, duschar och dricker te', 'Sover länge', 'Läser till sent', 'Tittar på mobilen i sängen'],
     'Hennes morgonrutin är alltid densamma: en kort promenad, dusch och te vid fönstret.', 'アイコの{朝|あさ}の{習慣|しゅうかん}は、{短|みじか}い{散歩|さんぽ}、シャワー、{窓|まど}のそばでお{茶|ちゃ}を{飲|の}むことです。'),
  tf('q2', 'inference', 'Mia sover för lite på grund av mobilen.', True,
     'Hon tittar på mobilen i sängen och somnar sent.', 'ミアはベッドで{携帯|けいたい}を{見|み}て{遅|おそ}く{寝|ね}るので、{朝|あさ}は{疲|つか}れています。'),
  ch('q3', 'usage', 'Varför kan man säga att Leos kvällsrutin är nästan en ritual?', ['Han gör allt i samma ordning varje kväll.', 'Han somnar alltid sent.', 'Han gör olika saker varje kväll.', 'Han har ingen kvällsrutin.'],
     'Han vill göra allt i samma ordning varje kväll.', '{毎晩|まいばん}まったく{同|おな}じ{順番|じゅんばん}ですることは、{儀式|ぎしき}のようだからです。'),
  ch('q4', 'detail', 'Hur länge tar reparationen av klockan?', ['En vecka', 'En dag', 'En månad', 'Två timmar'],
     '– Reparationen tar en vecka, säger mannen i affären.', '{店|みせ}の{男性|だんせい}は、{修理|しゅうり}に{一週間|いっしゅうかん}かかると{言|い}います。'),
  tf('q5', 'detail', 'Erik hittar nycklarna på bordet i köket.', False,
     'Till slut ligger de i hans egen jacka.', 'かぎは{結局|けっきょく}、エリック{自身|じしん}の{上着|うわぎ}の{中|なか}にありました。')])
conv = ('Ni pratar om era vanor på morgonen och kvällen.',
 ['Är du en morgonmänniska eller en kvällsmänniska?', 'Hur ser din morgonrutin ut?', 'Har du någon ritual som du gör varje vecka?',
  'Vad gör du när något hemma går sönder? Lagar du det själv?'])
v3(1, 'rutiner-och-saker-som-gar-sonder', 'Rutiner och saker som går sönder', '{習慣|しゅうかん}と{壊|こわ}れる{物|もの}',
   'Lär dig berätta om dina vanor på morgonen och kvällen och vad du gör när något går sönder eller inte går att hitta.',
   '{朝|あさ}と{夜|よる}の{習慣|しゅうかん}や、{物|もの}が{壊|こわ}れたり{見|み}つからなかったりしたときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'rutiner'])
