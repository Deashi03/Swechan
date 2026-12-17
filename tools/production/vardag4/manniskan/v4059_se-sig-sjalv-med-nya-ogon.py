import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.gråsprängd.1', examples=[{'sv': 'Eriks hår har blivit gråsprängt.', 'ja': 'エリックの{髪|かみ}は{白髪交|しらがま}じりになりました。'},
    {'sv': 'Han var redan gråsprängd vid fyrtio.', 'ja': '{彼|かれ}は40{歳|さい}ですでに{白髪|しらが}{交|ま}じりでした。'}],
    explanation={'sv': 'Gråsprängd används om hår som börjar bli grått, men inte helt. Det är vanligt att man blir gråsprängd när man är 40 eller 50. Ordet låter ganska positivt och används ofta om män, till exempel en gråsprängd man.',
                 'ja': '「gråsprängd」は、{髪|かみ}が{白|しろ}くなり{始|はじ}めているが、まだ{全部|ぜんぶ}ではない{状態|じょうたい}に{使|つか}います。40{代|だい}や50{代|だい}でそうなるのはよくあることです。わりと{肯定的|こうていてき}な{響|ひび}きがあり、「en gråsprängd man（{白髪交|しらがま}じりの{男性|だんせい}）」のように、{男性|だんせい}についてよく{使|つか}います。'})
reading = ('Emma och spegeln', [
 'Emma fyllde 48 i våras. En morgon tittade hon i spegeln och såg en gråsprängd kvinna som hade gått upp i vikt. ”Du ser trött och gammal ut”, sa hennes inre röst. Den rösten hade hon hört i många år.',
 'Hela livet hade Emma behövt bekräftelse från andra. Hon ville att chefen, vännerna och familjen skulle säga att hon var duktig. När ingen sa något kände hon sig värdelös.',
 'På hösten började hon gå i en samtalsgrupp. Ledaren Maria pratade mycket om självmedkänsla. – Tänk på vad du skulle säga till en vän som mår dåligt, sa Maria. Skulle du säga att hon är gammal och trött? Nej. Det gäller att vara snäll mot sig själv på samma sätt.',
 'Det var svårt i början. Men långsamt började Emma omvärdera vad som var viktigt. Hon slutade svara på mejl på kvällarna och sa nej när någon behandlade henne illa. Det handlade om självrespekt, tänkte hon.',
 'Efter ett år ser Emma sig själv med nya ögon. Håret är fortfarande grått här och där, och vikten är densamma. Men förvandlingen har skett på insidan. – Jag är inte ny, säger hon. Jag har bara slutat vara så hård mot mig själv.'],
 [ch('q1', 'detail', 'Vad sa Emmas inre röst när hon tittade i spegeln?', ['Att hon såg trött och gammal ut', 'Att hon var vacker', 'Att hon borde ringa en vän', 'Att hon skulle köpa nya kläder'],
     '”Du ser trött och gammal ut”, sa hennes inre röst.', '{心|こころ}の{声|こえ}は「{疲|つか}れて{年|とし}をとって{見|み}える」と{言|い}いました。'),
  ch('q2', 'usage', 'Vad betyder det att Emma behövde bekräftelse från andra?', ['Hon ville att andra skulle säga att hon var bra.', 'Hon ville att andra skulle boka tider åt henne.', 'Hon ville vara ensam.', 'Hon ville att andra skulle betala.'],
     'Hon ville att chefen, vännerna och familjen skulle säga att hon var duktig.', '{他|ほか}の{人|ひと}に「よくやっている」と{認|みと}めてもらいたかったということです。'),
  tf('q3', 'detail', 'Maria säger att Emma ska vara hårdare mot sig själv.', False,
     'Det gäller att vara snäll mot sig själv på samma sätt.', 'マリアは{自分|じぶん}にやさしくするように{言|い}いました。'),
  tf('q4', 'inference', 'Emma ser inte annorlunda ut efter ett år.', True,
     'Håret är fortfarande grått här och där, och vikten är densamma.', '{髪|かみ}も{体重|たいじゅう}も{変|か}わっていません。{変|か}わったのは{内面|ないめん}です。'),
  ch('q5', 'inference', 'Vilken förvandling har Emma gått igenom?', ['Hon har ändrat hur hon ser på sig själv.', 'Hon har gått ner mycket i vikt.', 'Hon har färgat håret.', 'Hon har fått ett nytt jobb.'],
     'Men förvandlingen har skett på insidan.', '{変化|へんか}は{外見|がいけん}ではなく、{自分|じぶん}の{見方|みかた}という{内面|ないめん}で{起|お}こりました。')],
)
conv = ('Ni pratar om hur man ser på sig själv och om att bli äldre.',
 ['Vad säger din inre röst när något går fel?', 'Hur kan man vara snäll mot sig själv i vardagen?',
  'Har du någon gång sett något i ditt liv med nya ögon? Vad hände?', 'Hur pratar man om att bli äldre i Sverige och i Japan?'])
v4(59, 'se-sig-sjalv-med-nya-ogon', 'Förändra sin självbild', '{自己像|じこぞう}を{変|か}える',
   'Lär dig prata om hur man ser på sig själv, om att bli äldre och om att vara vänligare mot sig själv.',
   '{自分|じぶん}をどう{見|み}ているか、{年|とし}をとること、{自分|じぶん}にもっとやさしくすることについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'självbild', 'livet'])
