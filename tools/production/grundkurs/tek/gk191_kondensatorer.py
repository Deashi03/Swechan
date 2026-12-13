import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.farad.1', explanation={
    'sv': 'En farad är ett mycket stort värde, så på vanliga kondensatorer står det mikrofarad (µF), alltså miljondelar av en farad. Enheten har fått sitt namn efter en känd fysiker. Man använder ordet nästan bara i fysik och teknik. Volt gäller spänningen, men farad visar hur mycket laddning kondensatorn kan lagra.',
    'ja': '1ファラドはとても{大|おお}きな{値|あたい}なので、{普通|ふつう}のコンデンサーにはマイクロファラド（µF）、つまり1ファラドの100{万分|まんぶん}の1という{単位|たんい}で{書|か}かれています。この{単位|たんい}は、{有名|ゆうめい}な{物理学者|ぶつりがくしゃ}の{名前|なまえ}から{来|き}ています。{物理|ぶつり}や{技術|ぎじゅつ}の{分野|ぶんや}でしか、ほとんど{使|つか}いません。ボルトは{電圧|でんあつ}を、ファラドはコンデンサーがどれだけ{電荷|でんか}をためられるかを{表|あらわ}します。'})
fix('s.glappkontakt.1', examples=[{'sv': 'Det är glappkontakt i kabeln, så lampan lyser bara ibland.', 'ja': 'ケーブルが{接触不良|せっしょくふりょう}なので、ランプがときどきしかつきません。'}])
fix('s.varmgång.1', defSv='För mycket värme i ett uttag, en stickkontakt eller en sladd, ofta på grund av ett fel.',
    defJa='コンセント、プラグ、コードなどが、{多|おお}くは{故障|こしょう}のために{異常|いじょう}に{熱|あつ}くなること。',
    explanation={
    'sv': 'Varmgång är ett varningstecken. Om ett uttag eller en stickkontakt känns varm, luktar bränt eller har bruna märken, kan det finnas en glappkontakt eller för många maskiner på samma uttag. Då ska man dra ur sladden och låta en elektriker titta, eftersom varmgång kan orsaka brand. Vanlig värmeutveckling i ett element är däremot normal.',
    'ja': '「varmgång」は{危険|きけん}のサインです。コンセントやプラグが{熱|あつ}い、{焦|こ}げたにおいがする、{茶色|ちゃいろ}い{跡|あと}がある、という{場合|ばあい}は、{接触不良|せっしょくふりょう}か、{一|ひと}つのコンセントに{機械|きかい}をつなぎすぎていることがあります。{火事|かじ}の{原因|げんいん}になるので、プラグを{抜|ぬ}いて{電気工事士|でんきこうじし}に{見|み}てもらいます。ヒーターの{普通|ふつう}の{発熱|はつねつ}（värmeutveckling）は{問題|もんだい}ありません。'})
fix('s.kondensator.1', defSv='En liten del i en elektrisk sak som kan samla laddning och sedan ge ifrån sig den snabbt.',
    examples=[{'sv': 'En kondensator kan spara laddning en kort tid.', 'ja': 'コンデンサーは、{短|みじか}い{間|あいだ}{電荷|でんか}をためておくことができます。'},
              {'sv': 'Blixten i kameran får sin energi från en kondensator som ger ifrån sig all laddning på en gång.', 'ja': 'カメラのフラッシュは、ためた{電荷|でんか}を{一気|いっき}に{放出|ほうしゅつ}するコンデンサーからエネルギーを{得|え}ています。'}],
    explanation={
    'sv': 'En enkel kondensator består av två plattor av metall nära varandra, med ett material mellan som inte leder ström. Den ena plattan får positiv laddning och den andra negativ, och mellan plattorna uppstår ett elektriskt fält. Kondensatorer finns i nästan alla elektriska saker.',
    'ja': '{簡単|かんたん}なコンデンサーは、{近|ちか}くに{並|なら}べた{二枚|にまい}の{金属|きんぞく}の{板|いた}と、その{間|あいだ}の{電気|でんき}を{通|とお}さない{物質|ぶっしつ}でできています。{一方|いっぽう}の{板|いた}はプラスに、もう{一方|いっぽう}はマイナスに{帯電|たいでん}し、{板|いた}の{間|あいだ}に{電場|でんば}ができます。コンデンサーはほとんどすべての{電気|でんき}{製品|せいひん}に{入|はい}っています。'})
fix('s.ladda-ur.1', examples=[
    {'sv': 'Elektrikern laddar ur kondensatorn innan hon börjar laga maskinen.', 'ja': '{電気工事士|でんきこうじし}は{機械|きかい}の{修理|しゅうり}を{始|はじ}める{前|まえ}に、コンデンサーを{放電|ほうでん}させます。'},
    {'sv': 'Mobilen laddades ur på bara några timmar i kylan.', 'ja': '{寒|さむ}さの{中|なか}で、スマホの{電池|でんち}は{数時間|すうじかん}でなくなりました。'}])
fix('s.superkondensator.1', explanation={
    'sv': 'En superkondensator kan inte lagra lika mycket energi som ett batteri, men den laddas och laddas ur på några sekunder och klarar att göra det väldigt många gånger. Därför används den där energin behövs snabbt, till exempel för att ta vara på energin när en spårvagn bromsar. Ordet hörs mest i nyheter om teknik och energi. En vanlig kondensator i en dator är mycket mindre.',
    'ja': 'スーパーキャパシターは{電池|でんち}ほど{多|おお}くのエネルギーをためられませんが、{数秒|すうびょう}で{充電|じゅうでん}・{放電|ほうでん}ができ、それを{何度|なんど}{繰|く}り{返|かえ}しても{平気|へいき}です。そのため、{路面電車|ろめんでんしゃ}がブレーキをかけるときのエネルギーを{回収|かいしゅう}するなど、すばやくエネルギーが{必要|ひつよう}なところで{使|つか}われます。{技術|ぎじゅつ}やエネルギーのニュースでよく{聞|き}く{言葉|ことば}です。パソコンの{中|なか}の{普通|ふつう}のコンデンサーはずっと{小|ちい}さいです。'})

reading = ('Att spara laddning en kort stund', [
 'En kondensator är en liten del som kan samla elektrisk laddning och sedan ge ifrån sig den snabbt. En enkel kondensator består av två plattor av metall nära varandra. När man laddar den får den ena plattan positiv laddning och den andra negativ. När man laddar ur den försvinner laddningen från plattorna.',
 'Ett batteri kan lagra mycket energi och ge ifrån sig den långsamt. En kondensator lagrar mindre, men den kan ge ifrån sig allt på en gång. Därför finns det en kondensator i blixten på en kamera. Batteriet laddar kondensatorn under några sekunder, och sedan kommer all energi ut på en bråkdel av en sekund som ett starkt ljus. En sådan plötslig urladdning är en liten släkting till blixten på himlen.',
 'Hur mycket laddning en kondensator kan lagra mäts i farad. En farad är mycket, så små kondensatorer har bara miljondelar av en farad. En superkondensator kan ha tusentals farad. Den kan laddas på några sekunder, och därför används den i vissa bussar och spårvagnar.',
 'En stor kondensator kan ge en stöt även när sladden inte sitter i uttaget. Därför laddar en elektriker ur den innan hon börjar laga något. Ofta är felet ändå enklare. Om ett element bara fungerar ibland kan det vara glappkontakt i sladden. Det kan ge varmgång, och då ska man dra ur sladden direkt.'],
 [ch('q1', 'detail', 'Vad består en enkel kondensator av?', ['Två plattor av metall nära varandra', 'En tunn tråd av metall', 'Ett batteri och en lampa', 'Ett reglage och ett motstånd'],
     'En enkel kondensator består av två plattor av metall nära varandra.', '{簡単|かんたん}なコンデンサーは、{近|ちか}くに{並|なら}べた{二枚|にまい}の{金属|きんぞく}の{板|いた}でできています。'),
  tf('q2', 'detail', 'En kondensator kan lagra mer energi än ett batteri.', False,
     'En kondensator lagrar mindre, men den kan ge ifrån sig allt på en gång.', 'コンデンサーがためられるエネルギーは{電池|でんち}より{少|すく}ないですが、{一気|いっき}に{放出|ほうしゅつ}できます。'),
  ch('q3', 'usage', 'Vilken enhet använder man för hur mycket laddning en kondensator kan lagra?', ['Farad', 'Volt', 'Ohm', 'Watt'],
     'Hur mycket laddning en kondensator kan lagra mäts i farad.', 'コンデンサーがためられる{電気|でんき}の{量|りょう}は、ファラドで{表|あらわ}します。'),
  tf('q4', 'inference', 'Det kan vara farligt att röra vid en stor kondensator även om sladden inte sitter i uttaget.', True,
     'En stor kondensator kan ge en stöt även när sladden inte sitter i uttaget.', '{大|おお}きなコンデンサーは、プラグを{抜|ぬ}いた{後|あと}でも{電気|でんき}がたまっていて{感電|かんでん}することがあります。'),
  ch('q5', 'inference', 'Varför har en kamera en kondensator i blixten?', ['Blixten behöver mycket energi på en gång', 'Kameran har inget batteri', 'Kondensatorn gör bilden större', 'Batteriet blir annars för varmt'],
     'En kondensator lagrar mindre, men den kan ge ifrån sig allt på en gång.', 'フラッシュは{一瞬|いっしゅん}にたくさんのエネルギーが{必要|ひつよう}なので、{一気|いっき}に{放出|ほうしゅつ}できるコンデンサーを{使|つか}います。')])
conv = ('Ni pratar om batterier, laddning och fel i elektriska saker.',
 ['Hur ofta laddar du din mobil? Laddas den ur fort när det är kallt?', 'Använder du blixten när du tar bilder med mobilen? När?',
  'Vad gör du om en stickkontakt känns varm?', 'Har du åkt med en buss eller en spårvagn som går på el? Hur var det?'])
gk(191, 'kondensatorer', 'Kondensatorer', 'コンデンサー',
   'Lär dig förklara hur en kondensator samlar laddning och ger ifrån sig den, vad den används till och hur man undviker fara med el.',
   'コンデンサーが{電気|でんき}をためて{放出|ほうしゅつ}するしくみと、その{使|つか}い{道|みち}、そして{電気|でんき}の{危険|きけん}を{避|さ}ける{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'fysik', 'elektronik'])
