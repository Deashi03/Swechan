import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.dur.1', explanation={'sv': 'Dur är en av de två vanligaste sorterna av tonarter. Musik i dur låter ofta glad och ljus, som många sånger för barn och många marscher. Det beror framför allt på den tredje tonen i skalan.',
    'ja': '「dur（{長調|ちょうちょう}）」は、もっともよく{使|つか}われる{二種類|にしゅるい}の{調|ちょう}の{一|ひと}つです。{長調|ちょうちょう}の{音楽|おんがく}は、{多|おお}くの{子|こ}ども{向|む}けの{歌|うた}やマーチのように、{楽|たの}しく{明|あか}るく{聞|き}こえることが{多|おお}いです。それは{主|おも}に{音階|おんかい}の{三番目|さんばんめ}の{音|おと}によるものです。'})
fix('s.moll.1', explanation={'sv': 'Musik i moll låter ofta sorglig eller allvarlig. Många gamla svenska sånger och mycket japansk musik går i moll. Skillnaden mot dur hör man lättast om man spelar samma melodi i båda: i moll blir den mörkare.',
    'ja': '{短調|たんちょう}の{音楽|おんがく}は、{悲|かな}しく、あるいは{重々|おもおも}しく{聞|き}こえることが{多|おお}いです。スウェーデンの{古|ふる}い{歌|うた}や{日本|にほん}の{音楽|おんがく}の{多|おお}くは{短調|たんちょう}です。「dur（{長調|ちょうちょう}）」との{違|ちが}いは、{同|おな}じメロディーを{両方|りょうほう}で{弾|ひ}くといちばんよくわかります。{短調|たんちょう}では{暗|くら}く{聞|き}こえます。'})

reading = ('Jonas börjar i kören', [
 'Jonas har alltid tyckt om att sjunga. Som barn sjöng han i en kör i skolan, och nu har han börjat i samma kör som sin kollega Yuki. Den första kvällen lyssnar körledaren Karin på varje ny sångare. Hon vill veta vilken tonhöjd rösten passar bäst för.',
 'Karin spelar en ton på pianot, och Jonas sjunger efter. Sedan sjunger han en skala uppåt och nedåt. – Du har bra gehör, säger Karin. Du sjunger rent, även de höga tonerna.',
 'Innan repetitionen börjar stämmer en man i kören sitt instrument. Han använder en stämgaffel, en liten metallgaffel som ger en exakt ton. Karin förklarar att kvällens första låt går i moll och låter lite sorglig. Den andra går i dur och låter glad och ljus.',
 'Den andra låten är för hög för de flesta. – Vi transponerar ner den en halvton, säger Karin. Då blir tonarten lite lägre och lättare att sjunga. Männen sjunger melodin en oktav lägre än kvinnorna.',
 'En gång sjunger några i kören falskt, och Karin stoppar. – Lyssna på varandra, säger hon. Efter repetitionen går Jonas hem och nynnar. Han längtar redan till nästa tisdag.',
 ], [
  ch('q1', 'detail', 'Vad vill körledaren veta den första kvällen?', ['Vilken tonhöjd Jonas röst passar för', 'Hur länge Jonas har sjungit', 'Om Jonas kan spela piano', 'Vilken låt Jonas tycker bäst om'],
     'Hon vill veta vilken tonhöjd rösten passar bäst för.', '{声|こえ}がどの{高|たか}さに{一番|いちばん}{合|あ}うかを{知|し}りたいのです。'),
  ch('q2', 'detail', 'Vad är en stämgaffel enligt texten?', ['En liten metallgaffel som ger en exakt ton', 'En sorts piano', 'En bok med sånger', 'En mikrofon'],
     'Han använder en stämgaffel, en liten metallgaffel som ger en exakt ton.', '{正確|せいかく}な{音|おと}を{出|だ}す{小|ちい}さな{金属|きんぞく}のフォークです。'),
  ch('q3', 'usage', 'Varför transponerar kören den andra låten?', ['Den är för hög för de flesta', 'Den är för kort', 'Den går i moll', 'Ingen kan texten'],
     'Den andra låten är för hög för de flesta.', 'ほとんどの{人|ひと}にとって{高|たか}すぎたからです。'),
  tf('q4', 'detail', 'Låten i moll låter glad och ljus.', False,
     'Karin förklarar att kvällens första låt går i moll och låter lite sorglig.', '{短調|たんちょう}の{曲|きょく}は{少|すこ}し{悲|かな}しく{聞|き}こえます。'),
  tf('q5', 'inference', 'Jonas tyckte om den första kvällen i kören.', True,
     'Hon längtar redan till nästa tisdag.', '{次|つぎ}の{火曜日|かようび}が{待|ま}ち{遠|どお}しいので、{楽|たの}しかったのです。'),
 ])
conv = ('Ni pratar om röster, toner och att sjunga rent.',
 ['Har du en ljus eller en mörk röst?', 'Tycker du mest om låtar i dur eller i moll?', 'Har du bra gehör? Hur märker man det?', 'Vad gör man om en låt är för hög att sjunga?'])
v3(61, 'tonhojd-och-tonart', 'Tonhöjd och tonart', '{音|おと}の{高|たか}さと{調|ちょう}',
   'Lär dig tala om röster och toner: tonhöjd och tonart, skillnaden mellan dur och moll, att sjunga rent eller falskt, att stämma ett instrument och att transponera en låt så att den passar rösten.',
   '{声|こえ}と{音|おと}について{話|はな}す{言葉|ことば}：{音|おと}の{高|たか}さと{調|ちょう}、{長調|ちょうちょう}と{短調|たんちょう}の{違|ちが}い、{正確|せいかく}な{音程|おんてい}で{歌|うた}うことと{音|おと}を{外|はず}すこと、{楽器|がっき}の{調律|ちょうりつ}、{声|こえ}に{合|あ}わせて{曲|きょく}を{移調|いちょう}することを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])
