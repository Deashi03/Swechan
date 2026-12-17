import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.stämskruv.1', explanation={
    'sv': 'Varje sträng sitter fast i en stämskruv. Om man vrider skruven åt ena hållet drar man åt strängen, och tonen blir högre. Åt andra hållet blir tonen lägre. Man vrider på stämskruvarna när man stämmer gitarren.',
    'ja': '{弦|げん}は{一本|いっぽん}ずつペグに{固定|こてい}されています。ペグを{一方|いっぽう}に{回|まわ}すと{弦|げん}が{強|つよ}く{張|は}られて、{音|おと}が{高|たか}くなります。{反対|はんたい}に{回|まわ}すと{音|おと}は{低|ひく}くなります。ギターの{音|おと}を{合|あ}わせるときにペグを{回|まわ}します。'})
reading = ('Kenjis första gitarr', [
 'Kenji har alltid velat spela gitarr. I höstas började han på en kvällskurs på ett studieförbund i Uppsala. Gruppen har sex deltagare och en lärare, Daniel, som är gitarrist i ett dansband.',
 'Kenji köper en billig akustisk gitarr och en stämapparat. På den första lektionen visar Daniel hur man stämmer: man vrider på stämskruvarna tills stämapparaten visar grönt.',
 'Sedan lär de sig tre enkla grepp. Fingrarna gör ont när Kenji håller ner strängarna mot greppbrädan. Han slår på strängarna med ett plektrum, men det ramlar ofta ner på golvet.',
 'En kväll tar Daniel med sig en elgitarr, en förstärkare och en elbas. En annan deltagare, Elin, provar elbasen. – Basisten och den som spelar trummor håller ihop gruppen, säger Daniel.',
 'Den sista kvällen övar alla in en visa. Elin sjunger, och Kenji spelar till. Låten ligger lite för lågt för hennes röst, så Daniel visar Kenji hur han kan spela den med andra grepp. Nu låter det mycket bättre. Efter kursen bestämmer sig Kenji för att fortsätta, och han vill ta med gitarren när han åker hem till Japan.'],
 [ch('q1', 'detail', 'Hur stämmer man gitarren enligt Daniel?', ['Man vrider på stämskruvarna tills stämapparaten visar grönt.', 'Man byter alla strängar.', 'Man spelar med andra grepp.', 'Man slår hårt på strängarna.'],
     'På den första lektionen visar Daniel hur man stämmer: man vrider på stämskruvarna tills stämapparaten visar grönt.', 'チューナーが{緑|みどり}になるまでペグを{回|まわ}します。'),
  ch('q2', 'usage', 'Vad betyder det att Kenjis gitarr är akustisk?', ['Den låter utan el och förstärkare.', 'Den har fyra tjocka strängar.', 'Den är mycket dyr.', 'Den måste ha en förstärkare.'],
     'Kenji köper en billig akustisk gitarr och en stämapparat.', 'アコースティックギターは、{電気|でんき}やアンプを{使|つか}わずにそれ{自体|じたい}で{鳴|な}るギターです。'),
  tf('q3', 'inference', 'Kenji är ännu inte van att spela med plektrum.', True,
     'Han slår på strängarna med ett plektrum, men det ramlar ofta ner på golvet.', 'ピックがよく{床|ゆか}に{落|お}ちるので、まだピックに{慣|な}れていないことがわかります。'),
  tf('q4', 'detail', 'Daniel är gitarrist i ett dansband.', True,
     'Gruppen har sex deltagare och en lärare, Daniel, som är gitarrist i ett dansband.', 'ダニエルはダンスバンドのギタリストです。'),
  ch('q5', 'inference', 'Varför spelar Kenji visan med andra grepp?', ['Så att låten passar bättre för Elins röst.', 'Gitarren är trasig.', 'Han har tappat plektrumet.', 'Elin vill spela elbas.'],
     'Låten ligger lite för lågt för hennes röst, så Daniel visar Kenji hur han kan spela den med andra grepp.', '{曲|きょく}がエリンの{声|こえ}には{少|すこ}し{低|ひく}すぎるので、{別|べつ}のコードで{弾|ひ}いて{合|あ}わせます。')])
conv = ('Ni pratar om gitarr, bas och att spela i grupp.',
 ['Kan du spela något på gitarr?', 'Lyssnar du helst på akustisk gitarr eller elgitarr?', 'Varför är basisten viktig i ett band?', 'Vilket instrument skulle du ta med på en resa?'])
v4(25, 'gitarr-och-bas', 'Gitarr och bas', 'ギターとベース',
   'Lär dig prata om gitarr och elbas: vad delarna heter, hur man stämmer och vad gitarristen och basisten gör när de spelar tillsammans.',
   'ギターとエレキベースについて{話|はな}せるようになります。{各部|かくぶ}の{名前|なまえ}、{音|おと}の{合|あ}わせ{方|かた}、ほかの{人|ひと}と{一緒|いっしょ}に{演奏|えんそう}するときのギタリストとベーシストの{役割|やくわり}を{学|まな}びます。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'musik'])
