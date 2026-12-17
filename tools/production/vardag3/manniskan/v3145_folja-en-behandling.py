import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ordination.1', explanation={
    'sv': 'En ordination är läkarens beslut om hur en patient ska behandlas, till exempel vilken medicin, hur mycket och hur länge. Ordinationen står ofta på en etikett på förpackningen. Man ska följa ordinationen och inte ändra den själv, utan prata med läkaren först om något inte fungerar.',
    'ja': '「ordination」は、どの{薬|くすり}をどれだけ、どのくらいの{期間|きかん}など、{患者|かんじゃ}の{治療|ちりょう}について{医者|いしゃ}が{決|き}めたことです。その{指示|しじ}は、よく{箱|はこ}のラベルに{書|か}かれています。{自分|じぶん}で{変|か}えずに{指示|しじ}に{従|したが}い、うまくいかないときはまず{医者|いしゃ}に{相談|そうだん}するべきです。'})
fix('s.medicinera.1', examples=[
    {'sv': 'Hon medicinerar mot högt blodtryck.', 'ja': '{彼女|かのじょ}は{高血圧|こうけつあつ}の{薬|くすり}を{飲|の}んでいます。'},
    {'sv': 'Han har medicinerat mot diabetes sedan han var liten.', 'ja': '{彼|かれ}は{小|ちい}さいころから{糖尿病|とうにょうびょう}の{薬|くすり}を{使|つか}っています。'}],
    explanation={
    'sv': 'Att medicinera betyder att man tar medicin mot något, eller att man ger medicin till någon. Man säger till exempel att någon medicinerar mot diabetes eller att en läkare medicinerar en patient. Ordet låter lite mer formellt än att bara säga att man tar medicin.',
    'ja': '「medicinera」は、{何|なに}かに{対|たい}して{薬|くすり}を{使|つか}う、または{誰|だれ}かに{薬|くすり}を{与|あた}えるという{意味|いみ}です。「{糖尿病|とうにょうびょう}の{薬|くすり}を{使|つか}っている」「{医者|いしゃ}が{患者|かんじゃ}に{薬|くすり}を{投与|とうよ}する」のように{使|つか}います。ただ「{薬|くすり}を{飲|の}む」と{言|い}うより、{少|すこ}しかたい{響|ひび}きです。'})
fix('s.trappa-upp.1', explanation={
    'sv': 'Att trappa upp betyder att öka något steg för steg, som när man går uppför en trappa. Vissa mediciner börjar man med en liten dos, som man sedan trappar upp, så att kroppen hinner vänja sig. Ordet används också om annat, till exempel när man trappar upp träningen.',
    'ja': '「trappa upp」は、{階段|かいだん}を{上|のぼ}るように、{一段|いちだん}ずつ{増|ふ}やすことです。{薬|くすり}によっては、{少|すく}ない{量|りょう}から{始|はじ}めて{少|すこ}しずつ{増|ふ}やし、{体|からだ}が{慣|な}れる{時間|じかん}を{作|つく}ります。{練習量|れんしゅうりょう}を{増|ふ}やすときなど、ほかのことにも{使|つか}います。'})
reading = ('Anders nya medicin', [
 'Anders har haft högt blodtryck länge. I våras var han på vårdcentralen, och läkaren ordinerade en ny medicin. – Behandlingsmålet är att blodtrycket ska sjunka till en normal nivå, sa hon.',
 'Läkaren förklarade ordinationen noga. Anders skulle börja med en halv tablett om dagen. Efter två veckor skulle hon trappa upp dosen till en hel. – Medicinen börjar verka efter några dagar, men det tar tid innan man ser hela effekten, sa hon.',
 'Behandlingstiden är lång. Många som medicinerar mot högt blodtryck tar sin medicin hela livet. Därför är följsamheten viktig: man måste ta tabletterna varje dag, också när man mår bra.',
 'Anders köpte en dosett och satte en påminnelse i mobilen. Han höll sig till dosen och glömde inte en enda dag. Efter tre månader var blodtrycket mycket bättre.',
 '– Ska jag sluta nu, då? frågade han. – Nej, svarade läkaren. Om du slutar kan du få ett återfall, och då blir blodtrycket högt igen.',
 ], [
  ch('q1', 'detail', 'Vad är behandlingsmålet för Anders?', ['Att blodtrycket ska sjunka', 'Att han ska gå ner i vikt', 'Att han ska sova bättre', 'Att han ska sluta med all medicin'],
     '– Behandlingsmålet är att blodtrycket ska sjunka till en normal nivå, sa hon.', '{血圧|けつあつ}を{正常|せいじょう}なレベルまで{下|さ}げることです。'),
  ch('q2', 'usage', 'Vad betyder det att läkaren ska trappa upp dosen?', ['Hon ska öka dosen lite i taget.', 'Hon ska ta bort medicinen.', 'Hon ska byta till en annan medicin.', 'Hon ska göra dosen mindre.'],
     'Efter två veckor skulle hon trappa upp dosen till en hel.', '「trappa upp」は、{量|りょう}を{少|すこ}しずつ{増|ふ}やすことです。'),
  tf('q3', 'detail', 'Anders glömde ibland att ta sin medicin.', False,
     'Han höll sig till dosen och glömde inte en enda dag.', '{一日|いちにち}も{忘|わす}れずに、{決|き}められた{量|りょう}を{守|まも}りました。'),
  tf('q4', 'inference', 'Anders följsamhet var god.', True,
     'Han höll sig till dosen och glömde inte en enda dag.', '{毎日|まいにち}きちんと{薬|くすり}を{飲|の}んだので、{治療|ちりょう}をよく{守|まも}っていたと{言|い}えます。'),
  ch('q5', 'inference', 'Varför ska Anders inte sluta med medicinen?', ['Blodtrycket kan bli högt igen.', 'Han har köpt för många tabletter.', 'Läkaren vill träffa honom oftare.', 'Medicinen har inte börjat verka.'],
     'Om du slutar kan du få ett återfall, och då blir blodtrycket högt igen.', 'やめると{再発|さいはつ}して、また{血圧|けつあつ}が{高|たか}くなるかもしれないからです。'),
 ])
conv = ('Ni pratar om att följa en behandling och ta medicin.',
 ['Hur gör du för att komma ihåg att ta en medicin?', 'Har du någon gång slutat med en medicin för tidigt? Vad hände?', 'Vad gör du om du inte förstår läkarens ordination?', 'Hur får man medicin i Japan, jämfört med i Sverige?'])
v3(145, 'folja-en-behandling', 'Följa en behandling', '{治療|ちりょう}を{続|つづ}ける',
   'Lär dig förstå vad läkaren har bestämt om en behandling, hur länge den pågår och vad den ska leda till, och berätta hur du följer den varje dag.',
   '{医者|いしゃ}が{決|き}めた{治療|ちりょう}の{内容|ないよう}、その{期間|きかん}と{目標|もくひょう}を{理解|りかい}し、{毎日|まいにち}どのように{治療|ちりょう}を{続|つづ}けているかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['hälsa', 'vård', 'medicin'])
