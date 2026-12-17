import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.stresspåslag.1', explanation={
    'sv': 'Ett stresspåslag är när kroppen snabbt blir redo för något viktigt, till exempel före ett prov eller i en farlig situation. Kroppen gör mer adrenalin, och man blir pigg och fokuserad. Ett kort stresspåslag är bra, men många stresspåslag efter varandra utan vila är dåligt för hälsan.',
    'ja': '「stresspåslag」は、{試験|しけん}の{前|まえ}や{危険|きけん}な{場面|ばめん}などで、{体|からだ}が{急|きゅう}に{大事|だいじ}なことに{備|そな}える{状態|じょうたい}になることです。{体|からだ}はアドレナリンを{多|おお}く{出|だ}し、{頭|あたま}がさえて{集中|しゅうちゅう}できます。{短|みじか}い{高|たか}ぶりはよいものですが、{休|やす}みなしに{何度|なんど}も{続|つづ}くと{健康|けんこう}によくありません。'})
reading = ('Emmas år', [
 'Emma är 34 och jobbar på en reklambyrå i Malmö. För två år sedan bestämde hon sig för att satsa på karriären. Hon ville bli chef och strävade efter att vara bäst på allt. Hon jobbade sent varje kväll och även på helgerna.',
 'Emma visste att hon var stresskänslig, men hon brydde sig inte om det. Före varje möte fick hon ett stresspåslag, och hjärtat slog fort. Till slut fick hon tunnelseende. Hon tänkte bara på jobbet och glömde både vänner och träning.',
 '– Du tänker för kortsiktigt, sa hennes pappa. Om du fortsätter så här blir du sjuk. Han hade rätt. I mars orkade Emma inte gå till jobbet längre, och hon blev sjukskriven i två månader.',
 'Det var en svår tid, men långsamt kunde hon komma igen. Hon promenerade varje dag, träffade sina vänner och började måla igen. Hon lyckades hitta tillbaka till glädjen i livet.',
 'Nu jobbar Emma kvar på byrån, men hon går hem klockan fem. – Jag har blivit mer motståndskraftig, säger hon. Jag vet var mina gränser går.',
 ], [
  ch('q1', 'detail', 'Vad ville Emma nå på jobbet?', ['Att bli chef och vara bäst på allt', 'Att flytta till Malmö', 'Att börja måla', 'Att träna mer'],
     'Hon ville bli chef och strävade efter att vara bäst på allt.', '{上司|じょうし}になって、すべてで{一番|いちばん}になることを{目指|めざ}していました。'),
  ch('q2', 'usage', 'Vad betyder det att Emma fick tunnelseende?', ['Hon tänkte bara på jobbet.', 'Hon fick problem med ögonen.', 'Hon var rädd för tunnlar.', 'Hon såg dåligt på natten.'],
     'Hon tänkte bara på jobbet och glömde både vänner och träning.', '「tunnelseende」は、{一|ひと}つのことしか{考|かんが}えられなくなる{状態|じょうたい}です。'),
  tf('q3', 'detail', 'Emmas pappa tyckte att hon tänkte långsiktigt.', False,
     '– Du tänker för kortsiktigt, sa hennes pappa.', 'お{父|とう}さんは、エマが{目先|めさき}のことばかり{考|かんが}えていると{言|い}いました。'),
  tf('q4', 'detail', 'Emma var sjukskriven i två månader.', True,
     'I mars orkade Emma inte gå till jobbet längre, och hon blev sjukskriven i två månader.', 'エマは2か{月|げつ}{病気休暇|びょうききゅうか}を{取|と}りました。'),
  ch('q5', 'inference', 'Vad har Emma lärt sig?', ['Att hon måste ta hänsyn till sina gränser', 'Att hon ska byta jobb', 'Att karriären inte är viktig alls', 'Att hon ska jobba mer på helgerna'],
     'Jag vet var mina gränser går.', '{自分|じぶん}の{限界|げんかい}を{知|し}り、それを{守|まも}ることを{学|まな}びました。'),
 ])
conv = ('Ni pratar om mål, karriär och om att klara stress.',
 ['Vad strävar du efter i livet?', 'Har du någon gång satsat mycket på något? Hur gick det?', 'Hur märker du att du är stressad?', 'Hur ser man på att jobba sent i Japan och i Sverige?'])
v3(215, 'karriar-stress-och-att-komma-igen', 'Karriär, stress och att komma igen', 'キャリア、ストレス、{立|た}ち{直|なお}り',
   'Lär dig prata om mål och karriär, beskriva hur stress påverkar kroppen och tankarna och berätta hur man blir stark igen efter en svår tid.',
   '{目標|もくひょう}やキャリアについて{話|はな}し、ストレスが{体|からだ}や{考|かんが}えにどう{影響|えいきょう}するかを{説明|せつめい}し、つらい{時期|じき}のあとにどう{立|た}ち{直|なお}るかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['stress', 'arbete', 'människan'])
