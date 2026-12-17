import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.ge-vika.1', explanation={
 'sv': 'Att ge vika betyder att man slutar stå emot och ger upp sitt eget krav. Man kan ge vika för tryck eller för någons vilja. Uttrycket kan också användas om saker: isen gav vika, alltså gick sönder under någon.',
 'ja': '「ge vika」は、{抵抗|ていこう}するのをやめて{自分|じぶん}の{要求|ようきゅう}をあきらめることです。「ge vika för tryck（{圧力|あつりょく}に{屈|くっ}する）」のように{使|つか}います。「isen gav vika（{氷|こおり}が{割|わ}れた）」のように、{物|もの}が{重|おも}さに{耐|た}えきれなくなることにも{使|つか}います。'})

reading = ('Vännen eller sanningen?', [
 'Johan arbetar på ett litet företag. En dag upptäcker han att hans bästa vän och kollega Erik har tagit pengar från kassan. Erik lovar att betala tillbaka och ber Johan att inte säga något till chefen.',
 'Johan hamnar i en lojalitetskonflikt. Han vill inte svika sin vän, men han vill inte heller ljuga för sin arbetsplats. Två saker som båda är viktiga för honom går inte att få på samma gång. Det är en typisk värdekonflikt. På natten har han samvetskval och kan inte sova.',
 'Det blir inte lättare när Johan tänker på chefen. Hon talar ofta om ärlighet, men själv tar hon hem saker från kontoret. Är det inte dubbelmoral? Johan vill inte delta i något hyckleri, men han vet att också han har gjort fel ibland. Ändå känns det som en orättvisa om bara Erik ska straffas.',
 'Johan tänker på det han har läst om Aristoteles. Feghet vore att inte säga något alls. Men att gå direkt till chefen, utan att prata med Erik först, känns för hårt. Kanske finns den gyllene medelvägen någonstans mittemellan?',
 'Till slut bestämmer sig Johan. Han vill inte ge vika, men han går till Erik först. – Antingen berättar du själv, eller så gör jag det, säger han. – Jag förstår, säger Erik. Jag berättar i morgon. För Johan handlar rättvisa om att alla följer samma regler, även hans bästa vän.',
 ], [
 ch('q1', 'detail', 'Vad har Erik gjort?', ['Tagit pengar från kassan', 'Kommit för sent till jobbet', 'Ljugit för sin fru', 'Slutat på företaget'],
    'En dag upptäcker han att hans bästa vän och kollega Erik har tagit pengar från kassan.',
    'エリックは{会社|かいしゃ}のレジからお{金|かね}を{取|と}りました。'),
 ch('q2', 'inference', 'Varför kan man säga att chefen visar dubbelmoral?', ['Hon talar om ärlighet men tar själv hem saker från kontoret', 'Hon arbetar för mycket', 'Hon ger alla högre lön', 'Hon är för sträng mot Erik'],
    'Hon talar ofta om ärlighet, men själv tar hon hem saker från kontoret.',
    '{上司|じょうし}は{正直|しょうじき}さを{語|かた}りながら、{自分|じぶん}は{会社|かいしゃ}の{物|もの}を{持|も}ち{帰|かえ}っています。'),
 tf('q3', 'detail', 'Johan sover gott på natten.', False,
    'På natten har han samvetskval och kan inte sova.',
    'ヨーハンは{良心|りょうしん}の{呵責|かしゃく}で{夜|よる}{眠|ねむ}れません。'),
 ch('q4', 'usage', 'Vad skulle vara feghet för Johan enligt texten?', ['Att inte säga något alls', 'Att prata med Erik', 'Att läsa om Aristoteles', 'Att gå hem från jobbet'],
    'Feghet vore att inte säga något alls.',
    '{何|なに}も{言|い}わないことは{臆病|おくびょう}さだ、とヨーハンは{考|かんが}えます。'),
 tf('q5', 'detail', 'Johan pratar med Erik innan han gör något annat.', True,
    'Han vill inte ge vika, men han går till Erik först.',
    'ヨーハンは、まずエリックのところへ{行|い}きます。'),
 ])
conv = ('Ni pratar om moraliska konflikter i vardagen och på jobbet.',
 ['Har du någon gång hamnat i en lojalitetskonflikt?', 'Vad skulle du göra i Johans situation?',
  'När är det rätt att ge vika, och när ska man stå emot?', 'Kan du ge ett exempel på dubbelmoral i samhället?'])
fo(237, 'moralisk-konflikt', 'Moralisk konflikt', '{道徳的|どうとくてき}な{葛藤|かっとう}',
   'Lär dig tala om svåra val, där två viktiga saker står mot varandra.',
   '{大切|たいせつ}な{二|ふた}つのことがぶつかり{合|あ}う、{難|むずか}しい{選択|せんたく}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['filosofi', 'etik'],
   factSources=[('Texten är en påhittad vardagsscen. Aristoteles beskriver modet som en mitt mellan feghet och dumdristighet.', 'påhittad scen; Nationalencyklopedin, uppslagsordet Aristoteles', 'aldrig')])
