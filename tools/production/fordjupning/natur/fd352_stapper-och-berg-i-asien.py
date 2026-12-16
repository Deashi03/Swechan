import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.stäpp.1', explanation={
 'sv': 'En stäpp är en stor slätt med gräs, där det regnar för lite för att skog ska kunna växa. Det är ofta varmt på sommaren och kallt på vintern. Stäpper finns till exempel i Mongoliet och Kazakstan. Även i Nordamerika finns stora slätter med gräs av samma slag.',
 'ja': '「stäpp（ステップ）」は、{雨|あめ}が{少|すく}なすぎて{森|もり}が{育|そだ}たない、{草|くさ}の{生|は}えた{広|ひろ}い{平原|へいげん}です。{夏|なつ}は{暑|あつ}く、{冬|ふゆ}は{寒|さむ}いことが{多|おお}いです。モンゴルやカザフスタンなどにあります。{北|きた}アメリカにも、{同|おな}じような{広|ひろ}い{草原|そうげん}があります。'})
fix('s.ryttarfolk.1', examples=[
 {'sv': 'Mongolerna var ett ryttarfolk från stäppen.', 'ja': 'モンゴル{人|じん}はステップの{騎馬民族|きばみんぞく}でした。'},
 {'sv': 'Ryttarfolken flyttade långa sträckor med sina hästar och andra djur.', 'ja': '{騎馬民族|きばみんぞく}は、{馬|うま}やほかの{動物|どうぶつ}とともに{長|なが}い{距離|きょり}を{移動|いどう}しました。'}])
fix('s.hjord.1', defSv='En grupp av djur som betar, till exempel kor eller får.',
 defJa='ウシやヒツジなど、{草|くさ}を{食|た}べる{動物|どうぶつ}の{群|む}れ。',
 examples=[{'sv': 'En stor hjord kor betar på ängen.', 'ja': '{牛|うし}の{大|おお}きな{群|む}れが{草地|くさち}で{草|くさ}を{食|た}べています。'}])
reading = ('Från stäppen till havet', [
 'Asien är världens största världsdel, och naturen skiftar mycket. I mitten av kontinenten, i länder som Mongoliet och Kazakstan, ligger stora stäpper. En stäpp är en torr slätt med gräs, där det regnar för lite för att skog ska kunna växa. Sommaren är varm och vintern mycket kall.',
 'På stäppen har det i tusentals år levt ryttarfolk, alltså folk som lever med hästar. De flyttar med sina hjordar av får, getter och hästar mellan olika betesmarker, så att gräset hinner växa upp igen. Många familjer i Mongoliet bor fortfarande i jurtor, runda tält av tjockt tyg på en ram av trä. En jurta kan man ta ner och sätta upp på några timmar.',
 'På stäppen lever också murmeldjur. De bor i hål i marken och sover hela vintern. När ett murmeldjur ser en fara, står det på bakbenen och gör ett högt ljud för att varna de andra.',
 'Längre söderut reser sig Himalaya, världens högsta bergskedja. Där används jakar, stora djur med långt och tjockt hår, för att bära tunga säckar på smala vägar högt uppe i bergen. På sluttningarna längre ner ligger teplantager, och en del av världens mest kända te odlas där.',
 'Från Himalaya rinner stora floder mot havet. Ganges och Brahmaputra rinner genom Indien och Bangladesh och ut i Bengaliska viken. Längs floderna finns stora flodslätter med bördig jord, och där bor hundratals miljoner människor. Men varje år riskerar många att drabbas av översvämningar, och från havet kan det komma kraftiga stormar.'],
 [ch('q1', 'detail', 'Varför växer det ingen skog på stäppen?', ['Det regnar för lite', 'Det är för varmt', 'Djuren äter upp träden', 'Marken är för salt'],
     'En stäpp är en torr slätt med gräs, där det regnar för lite för att skog ska kunna växa.', 'ステップは{雨|あめ}が{少|すく}なすぎて{森|もり}が{育|そだ}ちません。'),
  ch('q2', 'inference', 'Varför flyttar ryttarfolken mellan olika betesmarker?', ['Så att gräset hinner växa upp igen', 'För att hitta vatten till jurtorna', 'För att undvika murmeldjuren', 'För att sälja hästar'],
     'De flyttar med sina hjordar av får, getter och hästar mellan olika betesmarker, så att gräset hinner växa upp igen.', '{草|くさ}がまた{生|は}えてくるように、{放牧地|ほうぼくち}を{移|うつ}ります。'),
  tf('q3', 'detail', 'Det tar flera veckor att sätta upp en jurta.', False,
     'En jurta kan man ta ner och sätta upp på några timmar.', 'ゲルは{数時間|すうじかん}でたたんだり{建|た}てたりできます。'),
  ch('q4', 'usage', 'Vad använder man jakar till i Himalaya?', ['Att bära tunga säckar', 'Att odla te', 'Att bygga jurtor', 'Att varna för fara'],
     'Där används jakar, stora djur med långt och tjockt hår, för att bära tunga säckar på smala vägar högt uppe i bergen.', 'ヤクは{山|やま}の{細|ほそ}い{道|みち}で{重|おも}い{袋|ふくろ}を{運|はこ}ぶのに{使|つか}われます。'),
  tf('q5', 'detail', 'Ganges och Brahmaputra rinner ut i Bengaliska viken.', True,
     'Ganges och Brahmaputra rinner genom Indien och Bangladesh och ut i Bengaliska viken.', 'ガンジス{川|がわ}とブラマプトラ{川|がわ}はベンガル{湾|わん}に{流|なが}れ{込|こ}みます。')])
conv = ('Ni pratar om naturen och livet i olika delar av Asien.',
 ['Skulle du vilja bo i en jurta en vecka? Varför eller varför inte?', 'Vilket te dricker du helst, och var kommer det ifrån?',
  'Vilka delar av Asien har du besökt eller vill du besöka?', 'Vad är det bästa och det svåraste med att bo nära en stor flod?'])
fd(352, 'stapper-och-berg-i-asien', 'Stäpper och berg i Asien', 'アジアの{草原|そうげん}と{山|やま}',
   'Lär dig beskriva naturen på Asiens stäpper, i bergen och längs de stora floderna, och berätta hur människor och djur lever där.',
   'アジアのステップ、{山|やま}、{大河|たいが}{沿|ぞ}いの{自然|しぜん}を{説明|せつめい}し、そこで{人|ひと}や{動物|どうぶつ}がどのように{暮|く}らしているかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['geografi', 'Asien'])
