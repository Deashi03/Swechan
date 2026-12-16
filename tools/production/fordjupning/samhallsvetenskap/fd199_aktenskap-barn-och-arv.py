import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.gemensam-vårdnad.1', defSv='När båda föräldrarna tillsammans har ansvar för ett barn och bestämmer i viktiga frågor om det.',
    defJa='{両親|りょうしん}が{二人|ふたり}で{子|こ}どもに{責任|せきにん}を{持|も}ち、{大切|たいせつ}なことを{一緒|いっしょ}に{決|き}めること。')
fix('s.faderskap.1', examples=[
 {'sv': 'Om föräldrarna inte är gifta måste pappan bekräfta faderskapet.', 'ja': '{両親|りょうしん}が{結婚|けっこん}していない{場合|ばあい}、{父親|ちちおや}は{父子関係|ふしかんけい}を{認|みと}めなければなりません。'},
 {'sv': 'Domstolen bestämde faderskapet efter ett dna-test.', 'ja': 'DNA{検査|けんさ}のあと、{裁判所|さいばんしょ}は{父子関係|ふしかんけい}を{確定|かくてい}しました。'}])
reading = ('När familjen förändras', [
 'Karin och Lars har varit gifta i tolv år och har två barn. Nu ska de skilja sig. Familjerätten i Sverige har regler för vad som händer med pengarna, sakerna och barnen.',
 'När man gifter sig får man giftorätt i det som den andra äger. Det betyder inte att man äger den andras saker under äktenskapet. Men när äktenskapet tar slut gör paret en bodelning. Då räknar man ihop värdet av allt som omfattas av giftorätten och delar det lika. Karin har dock en sommarstuga som hon fick av sina föräldrar. Innan hon gifte sig skrev paret ett äktenskapsförord och skickade det till Skatteverket. Därför är stugan enskild egendom som bara tillhör henne, och den ingår inte i bodelningen.',
 'Karin och Lars har fortsatt gemensam vårdnad. De bestämmer alltså tillsammans om till exempel barnens skola. Barnen bor mest hos Karin och har umgänge med Lars varannan helg. Umgänget är barnens rätt, inte förälderns. Eftersom barnen inte bor hos Lars, betalar han underhållsbidrag till dem varje månad.',
 'Senare flyttar Karin ihop med Per, och de får ett barn. Eftersom de inte är gifta gäller sambolagen. Den ger ett svagare skydd än äktenskapet. Om de separerar delar de bara på bostaden och sakerna i hemmet. Per måste också bekräfta faderskapet, eftersom han inte är gift med Karin. Om de hade varit gifta hade han räknats som far direkt.',
 'Sambor är inte heller arvingar till varandra. Om Karin dör ärver hennes barn henne, men Per får inget om hon inte har skrivit ett testamente. Därför är det klokt att sambor tänker på vad som ska hända med bostaden.'],
 [ch('q1', 'detail', 'Varför ingår inte sommarstugan i bodelningen?', ['Den är enskild egendom genom ett äktenskapsförord', 'Lars vill inte ha den', 'Den är för gammal', 'Den tillhör barnen'],
     'Därför är stugan enskild egendom som bara tillhör henne, och den ingår inte i bodelningen.', '{夫婦|ふうふ}{財産|ざいさん}{契約|けいやく}によって{別荘|べっそう}はカーリンの{特有財産|とくゆうざいさん}なので、{財産分与|ざいさんぶんよ}に{含|ふく}まれません。'),
  tf('q2', 'detail', 'Lars och Karin bestämmer tillsammans om barnens skola.', True,
     'De bestämmer alltså tillsammans om till exempel barnens skola.', '{二人|ふたり}は{子|こ}どもの{学校|がっこう}などを{一緒|いっしょ}に{決|き}めます。'),
  ch('q3', 'usage', 'Lars betalar varje månad pengar till barnen, som bor hos Karin. Vad heter pengarna?', ['Underhållsbidrag', 'Giftorätt', 'Bodelning', 'Umgänge'],
     'Eftersom barnen inte bor hos Lars, betalar han underhållsbidrag till dem varje månad.', '{子|こ}どもと{一緒|いっしょ}に{住|す}んでいない{親|おや}が{毎月|まいつき}{払|はら}うお{金|かね}は、{養育費|よういくひ}（underhållsbidrag）です。'),
  tf('q4', 'inference', 'Om Per och Karin separerar delar de på pengarna på hennes bankkonto.', False,
     'Om de separerar delar de bara på bostaden och sakerna i hemmet.', '{別|わか}れる{場合|ばあい}、{分|わ}けるのは{住|す}まいと{家財|かざい}だけです。'),
  ch('q5', 'inference', 'Varför bör Karin skriva ett testamente om hon vill att Per ska få något?', ['Sambor är inte arvingar till varandra', 'Per har giftorätt', 'Sambolagen ger Per allt', 'Barnen får inget arv'],
     'Sambor är inte heller arvingar till varandra.', '{同棲|どうせい}しているカップルは、{互|たが}いの{相続人|そうぞくにん}ではありません。')])
conv = ('Ni pratar om äktenskap, sambo och arv.',
 ['Är det bättre att gifta sig eller att vara sambo? Varför?', 'Vad tycker du om äktenskapsförord?',
  'Hur ordnar föräldrar i Japan vården om barnen efter en skilsmässa?', 'Varför är det bra att skriva ett testamente?'])
fd(199, 'aktenskap-barn-och-arv', 'Äktenskap, barn och arv', '{結婚|けっこん}、{子|こ}ども、{相続|そうぞく}',
   'Lär dig förstå vad som händer med egendom och barn när ett par skiljer sig eller separerar, och vilka skillnader det finns mellan gifta par och sambor.',
   'カップルが{離婚|りこん}したり{別|わか}れたりするときに{財産|ざいさん}や{子|こ}どもがどうなるか、そして{夫婦|ふうふ}と{同棲|どうせい}カップルの{違|ちが}いを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
