import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.spärra-upp-ögonen.1', usageNote={'sv': 'Spärra upp ögonen handlar om hur stora ögonen blir, ofta bara en kort stund. Att titta länge på samma sak är något annat, och det kan man göra med vanliga ögon.',
    'ja': 'spärra upp ögonen は、{目|め}がどれだけ{大|おお}きくなるかを{表|あらわ}し、たいていはほんの{一瞬|いっしゅん}のことです。{同|おな}じものを{長|なが}く{見|み}つめるのは{別|べつ}のことで、ふつうの{目|め}のままでもできます。'},
    synonyms=[{'senseId': 's.stirra.1', 'relation': 'related'}])
fix('s.läsa-av.1', explanation={'sv': 'Att läsa av en person eller en situation betyder att man förstår saker som inte sägs, till exempel av ansiktsuttryck, tonfall och hur någon står eller sitter. Det liknar det japanska uttrycket att läsa luften. Den som är bra på att läsa av andra märker snabbt om någon är ledsen eller vill gå hem.',
    'ja': '「läsa av」は、{表情|ひょうじょう}・{口調|くちょう}・{立|た}ち{方|かた}や{座|すわ}り{方|かた}などから、{言葉|ことば}にされないことを{理解|りかい}することです。{日本語|にほんご}の「{空気|くうき}を{読|よ}む」に{似|に}ています。{人|ひと}を「läsa av」するのが{上手|じょうず}な{人|ひと}は、{誰|だれ}かが{悲|かな}しんでいたり{帰|かえ}りたがっていたりするのにすぐ{気|き}づきます。'})
reading = ('Grillen på gården', [
 'I Aikos hus har två grannar varit på kant med varandra hela sommaren. Anders vill grilla på gården varje helg, men Ingrid tycker att röken kommer in genom hennes fönster. Nu har det blivit ett låst läge: ingen av dem vill ge med sig.',
 'Föreningen ber Aiko att vara medlare, eftersom hon är opartisk och känner båda. Aiko är bra på att läsa av människor, och hon ser att båda är trötta på bråket. De träffas på ett möte. Det första de gör är att komma överens om några spelregler: man låter varandra prata klart, och man höjer inte rösten.',
 'Under mötet säger Anders att han bara vill grilla på lördagar. Ingrid lägger fram ett motförslag: en gång i månaden. Anders spärrar upp ögonen. – Det är ju nästan aldrig! Ingrid plutar med munnen och säger ingenting. Aiko påminner dem om att det är ge och ta, och att båda måste göra någon eftergift.',
 'Efter en stund blir båda mer tillmötesgående. De möts på halvvägen och hittar en medelväg: Anders får grilla varannan lördag, och grillen ska stå långt från Ingrids fönster. Ingrid går med på det.',
 'Det blir en kompromiss som båda kan leva med. De enas om att prova lösningen under två månader. Efter mötet bjuder Anders Ingrid på korv, och Aiko tänker att ett gott samspel mellan grannar är värt mycket.'],
 [ch('q1', 'detail', 'Varför är Ingrid inte nöjd?', ['Röken kommer in genom hennes fönster.', 'Anders spelar hög musik.', 'Anders parkerar fel.', 'Hon vill också grilla.'],
     'Anders vill grilla på gården varje helg, men Ingrid tycker att röken kommer in genom hennes fönster.', '{煙|けむり}が{窓|まど}から{入|はい}ってくるからです。'),
  ch('q2', 'inference', 'Varför blir Aiko medlare?', ['Hon är opartisk och känner båda.', 'Hon är chef för föreningen.', 'Hon tycker om att grilla.', 'Ingrid bad henne.'],
     'Föreningen ber Aiko att vara medlare, eftersom hon är opartisk och känner båda.', 'アイコは{中立|ちゅうりつ}で、{二人|ふたり}とも{知|し}っているからです。'),
  ch('q3', 'detail', 'Vilket motförslag lägger Ingrid fram?', ['En gång i månaden', 'Varje lördag', 'Aldrig', 'Varannan dag'],
     'Ingrid lägger fram ett motförslag: en gång i månaden.', 'イングリッドの{対案|たいあん}は{月|つき}に{一回|いっかい}です。'),
  ch('q4', 'usage', 'Vad betyder det att de möts på halvvägen?', ['Båda ger upp lika mycket.', 'Anders får som han vill.', 'De träffas mitt på gatan.', 'Ingrid flyttar.'],
     'De möts på halvvägen och hittar en medelväg: Anders får grilla varannan lördag, och grillen ska stå långt från Ingrids fönster.', '{両方|りょうほう}が{同|おな}じくらい{譲|ゆず}るという{意味|いみ}です。'),
  tf('q5', 'inference', 'Lösningen är inte bestämd för alltid.', True,
     'De enas om att prova lösningen under två månader.', '2か{月|げつ}{試|ため}してみることにしました。')])
conv = ('Ni pratar om hur man förhandlar fram en lösning när två personer vill olika saker.',
 ['Har du någon gång förhandlat om något? Hur gick det?', 'Vad är en bra kompromiss?',
  'När behöver man en medlare?', 'Hur läser du av om någon är arg utan att hen säger det?'])
v3(216, 'forhandla-om-losningar', 'Förhandla om lösningar', '{解決策|かいけつさく}を{話|はな}し{合|あ}う',
   'Lär dig förhandla när två personer vill olika saker: lägga fram förslag, mötas i mitten och märka hur den andra reagerar.',
   '{二人|ふたり}の{望|のぞ}みが{違|ちが}うときに{交渉|こうしょう}し、{提案|ていあん}を{出|だ}して{歩|あゆ}み{寄|よ}り、{相手|あいて}の{反応|はんのう}に{気|き}づけるようになります。',
   'B2', reading, conv, tags=['vardag', 'konflikt', 'kommunikation'])
