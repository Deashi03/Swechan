import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.träning.2', explanation={
 'sv': 'Träning är det som händer medan en modell lär sig. Det är en lång process: modellen gör en gissning, ser facit, och parametrarna ändras lite. Det händer miljontals gånger. Man säger att något händer under träningen eller efter träningen. Efter träningen kommer validering och test.',
 'ja': '「träning」は、モデルが{学|まな}んでいる{間|あいだ}に{起|お}こることです。モデルが{予想|よそう}し、{正解|せいかい}を{見|み}て、パラメーターが{少|すこ}し{変|か}わるという{長|なが}いプロセスで、それが{何百万回|なんびゃくまんかい}も{起|お}こります。「under träningen（{訓練中|くんれんちゅう}に）」「efter träningen（{訓練|くんれん}の{後|あと}に）」と{言|い}います。{訓練|くんれん}の{後|あと}には{検証|けんしょう}とテストがあります。'})
fix('s.överanpassning.1', defSv='När en modell lär sig sina träningsdata för noga, också små fel och sådant som bara råkar gälla där, så att den blir sämre på nya data.',
 defJa='モデルが{訓練|くんれん}データを、{小|ちい}さな{誤|あやま}りやそこでたまたま{当|あ}てはまるだけのことまで{細|こま}かく{学|まな}びすぎて、{新|あたら}しいデータでは{性能|せいのう}が{悪|わる}くなること。')
reading = ('Hur man vet att en modell fungerar', [
 'Att träna en modell betyder att man låter den lära sig av många exempel. Under träningen gör modellen en gissning, ser det rätta svaret och ändrar sina parametrar lite. Det händer miljontals gånger. Att träna stora modeller kräver mycket datorkraft, och det kostar både pengar och el.',
 'Men det räcker inte att modellen klarar de exempel som den har sett. Målet är att den ska kunna generalisera, alltså använda det den har lärt sig på nya fall. Därför delar man upp datan i tre delar redan från början.',
 'Den största delen används för träning. En mindre del sparas för validering. Med den kan man validera modellen under arbetet: man ser om den klarar exempel som den inte har lärt sig av. Den sista delen är testdata. Den används bara en gång, allra sist, som ett slutprov.',
 'Ibland presterar modellen mycket bra på träningsdata men dåligt på nya data. Det kallas överanpassning. Modellen har lärt sig sina exempel utantill, ungefär som en elev som har läst svaren till ett gammalt prov.',
 'Överanpassning är vanligast när modellen är mycket komplex och datan är liten. Då kan det hjälpa att göra modellen enklare eller att samla in mer data.'],
 [ch('q1', 'detail', 'Hur många gånger används testdata?', ['En gång, allra sist', 'Varje dag', 'Under hela träningen', 'Aldrig'],
     'Den används bara en gång, allra sist, som ett slutprov.', 'テストデータは{最後|さいご}に{一度|いちど}だけ{使|つか}います。'),
  tf('q2', 'detail', 'Det är billigt att träna stora modeller.', False,
     'Att träna stora modeller kräver mycket datorkraft, och det kostar både pengar och el.', '{大|おお}きなモデルの{訓練|くんれん}には{多|おお}くの{計算能力|けいさんのうりょく}が{必要|ひつよう}で、お{金|かね}も{電気|でんき}もかかります。'),
  ch('q3', 'usage', 'Vad kallas det när modellen kan använda det den har lärt sig på nya fall?', ['Att generalisera', 'Att träna', 'Att prestera', 'Att validera'],
     'Målet är att den ska kunna generalisera, alltså använda det den har lärt sig på nya fall.', '{学|まな}んだことを{新|あたら}しい{場合|ばあい}に{使|つか}えることを「generalisera（{汎化|はんか}する）」と{言|い}います。'),
  tf('q4', 'inference', 'En modell med överanpassning är bra på exempel som den aldrig har sett.', False,
     'Ibland presterar modellen mycket bra på träningsdata men dåligt på nya data.', '{過学習|かがくしゅう}のモデルは、{新|あたら}しいデータでは{成績|せいせき}が{悪|わる}くなります。'),
  ch('q5', 'inference', 'Vad kan man göra mot överanpassning?', ['Göra modellen enklare', 'Använda testdata oftare', 'Ta bort valideringen', 'Göra modellen mer komplex'],
     'Då kan det hjälpa att göra modellen enklare eller att samla in mer data.', 'モデルを{簡単|かんたん}にしたり、データを{増|ふ}やしたりすると{効果|こうか}があります。')])
conv = ('Ni jämför hur datorer lär sig med hur människor lär sig.',
 ['Har du någon gång lärt dig något utantill utan att förstå det? Hur gick det?', 'Hur vet du själv att du verkligen har lärt dig något?',
  'Presterar du bättre på prov eller i vanliga situationer?', 'Tycker du att det är rimligt att AI använder så mycket el?'])
fo(203, 'traning-och-validering', 'Träning och validering', '{訓練|くんれん}と{検証|けんしょう}',
   'Lär dig förklara hur en modell tränas och kontrolleras, och varför en modell som är bra på sina exempel ändå kan vara dålig på nya.',
   'モデルをどう{訓練|くんれん}し{検証|けんしょう}するのか、そしてなぜ{学習|がくしゅう}した{例|れい}には{強|つよ}いモデルが{新|あたら}しい{例|れい}には{弱|よわ}いことがあるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'ai'])
