import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.bilaga.1', defSv='Ett papper eller ett dokument som man skickar med ett brev, ett mejl eller en ansökan.')
fix('s.redaktion.1', defSv='De journalister och andra som tillsammans gör en tidning eller nyheter i radio och tv, och rummet där de arbetar.',
    defJa='{一緒|いっしょ}に{新聞|しんぶん}やラジオ・テレビのニュースを{作|つく}る{記者|きしゃ}などの{人|ひと}たち。また、その{人|ひと}たちが{働|はたら}く{部屋|へや}。')
fix('s.brödtext.1', examples=[
 {'sv': 'Allt om olyckan står i brödtexten.', 'ja': '{事故|じこ}について{詳|くわ}しいことはすべて{本文|ほんぶん}に{書|か}いてあります。'},
 {'sv': 'Läs inte bara rubriken – svaret står längre ner i brödtexten.', 'ja': '{見出|みだ}しだけを{読|よ}まないでください。{答|こた}えは{本文|ほんぶん}のもっと{下|した}のほうにあります。'}],
 explanation={
 'sv': 'Brödtext är den vanliga texten i en artikel eller en bok. Den har mindre bokstäver än rubriken och ingressen, och det är där man får veta allt mer noga. Man brukar säga att namnet kommer från att det var den texten som tryckarna fick betalt för, alltså sitt bröd.',
 'ja': '「brödtext」は、{記事|きじ}や{本|ほん}のふつうの{文章|ぶんしょう}、つまり{本文|ほんぶん}のことです。{見出|みだ}しやリード{文|ぶん}より{文字|もじ}が{小|ちい}さく、すべてのことがここでもっと{詳|くわ}しくわかります。{昔|むかし}、{印刷|いんさつ}する{人|ひと}がこの{部分|ぶぶん}で{給料|きゅうりょう}、つまり「パン（bröd）」を{得|え}ていたことから、この{名前|なまえ}がついたと{言|い}われています。'})
fix('s.betalvägg.1', explanation={
 'sv': 'En betalvägg är något som stänger en del av en nyhetssajt för den som inte betalar. Man kan läsa rubriken och början av artikeln, men för att läsa resten måste man ha en prenumeration eller betala. Man säger att en text ligger bakom en betalvägg. Tidningarna behöver pengarna för att kunna betala sina journalister.',
 'ja': '「betalvägg」は、お{金|かね}を{払|はら}わない{人|ひと}にはニュースサイトの{一部|いちぶ}を{閉|と}じてしまうしくみです。{見出|みだ}しと{記事|きじ}の{最初|さいしょ}は{読|よ}めますが、{続|つづ}きを{読|よ}むには{定期購読|ていきこうどく}するか、お{金|かね}を{払|はら}う{必要|ひつよう}があります。「ligga bakom en betalvägg（ペイウォールの{向|む}こうにある）」と{言|い}います。{新聞社|しんぶんしゃ}は、{記者|きしゃ}に{給料|きゅうりょう}を{払|はら}うためにそのお{金|かね}が{必要|ひつよう}です。'})
fix('s.mediehus.1', examples=[
 {'sv': 'Ett stort mediehus har köpt lokaltidningen.', 'ja': '{大手|おおて}のメディア{企業|きぎょう}がその{地元紙|じもとし}を{買収|ばいしゅう}しました。'},
 {'sv': 'Mediehuset äger både tidningar och radio.', 'ja': 'そのメディア{企業|きぎょう}は{新聞|しんぶん}もラジオも{持|も}っています。'}])
reading = ('Från redaktionen till läsaren', [
 'En tidning görs av en redaktion: journalister och andra som arbetar tillsammans. Förr läste de flesta nyheterna på papper. I dag läser många dem på en nyhetssajt i mobilen. Ofta äger ett stort mediehus både tidningen och nyhetssajten, och ibland också radio och tv.',
 'Att göra nyheter kostar pengar. Därför har många nyhetssajter en betalvägg. Man kan läsa rubriken och början av texten gratis, men för resten måste man betala. Papperstidningen kostar också pengar, men där får man ofta en bilaga på helgen, till exempel om mat eller resor.',
 'De viktigaste nyheterna hamnar på förstasidan. En liten nyhet blir bara en notis på några rader längre in i tidningen.',
 'En vanlig artikel har flera delar. Överst står rubriken med stora bokstäver. Direkt under den kommer en underrubrik som berättar lite mer. Sedan kommer brödtexten, där man får veta allt mer noga. I en lång artikel finns det också mellanrubriker. De delar upp brödtexten, så att läsaren lätt kan hitta det som hen söker.',
 'På nätet ser en artikel nästan likadan ut. Men där kan redaktionen ändra texten när det kommer nya uppgifter, och läsarna kan dela den med sina vänner.'],
 [ch('q1', 'detail', 'Vad kan man läsa gratis på en nyhetssajt med betalvägg?', ['Rubriken och början av texten', 'Hela texten', 'Bara bilagan', 'Ingenting'],
     'Man kan läsa rubriken och början av texten gratis, men för resten måste man betala.', '{見出|みだ}しと{記事|きじ}の{最初|さいしょ}は{無料|むりょう}で{読|よ}めますが、{続|つづ}きはお{金|かね}を{払|はら}わなければなりません。'),
  ch('q2', 'usage', 'Var hamnar en liten nyhet på några rader?', ['Som en notis längre in i tidningen', 'På förstasidan', 'I en bilaga om mat', 'Under en mellanrubrik'],
     'En liten nyhet blir bara en notis på några rader längre in i tidningen.', '{小|ちい}さなニュースは、{新聞|しんぶん}の{中|なか}のほうに{数行|すうぎょう}の{短|みじか}い{記事|きじ}として{載|の}るだけです。'),
  tf('q3', 'detail', 'Underrubriken står direkt under rubriken.', True,
     'Direkt under den kommer en underrubrik som berättar lite mer.', '{見出|みだ}しのすぐ{下|した}に、もう{少|すこ}し{詳|くわ}しい{副見出|ふくみだ}しがあります。'),
  tf('q4', 'inference', 'En kort notis behöver många mellanrubriker.', False,
     'I en lång artikel finns det också mellanrubriker.', '{小見出|こみだ}しがあるのは{長|なが}い{記事|きじ}です。{短|みじか}い{記事|きじ}には{必要|ひつよう}ありません。'),
  ch('q5', 'usage', 'Vad är ett mediehus?', ['Ett företag som äger flera medier', 'Ett rum där journalister arbetar', 'Ett hus där man trycker tidningar', 'En sida på nätet'],
     'Ofta äger ett stort mediehus både tidningen och nyhetssajten, och ibland också radio och tv.', 'メディア{企業|きぎょう}は、{新聞|しんぶん}とサイト、ときにはラジオやテレビも{持|も}つ{会社|かいしゃ}です。')])
conv = ('Ni pratar om hur ni läser nyheter.',
 ['Läser du nyheter på papper eller på en nyhetssajt?', 'Vad tycker du om betalväggar? Betalar du för nyheter?',
  'Vad brukar stå på förstasidan i en japansk tidning?', 'Läser du hela brödtexten eller mest rubrikerna?'])
gk(143, 'tidningen-pa-papper-och-pa-natet', 'Tidningen på papper och på nätet', '{紙|かみ}の{新聞|しんぶん}とネットの{新聞|しんぶん}',
   'Lär dig hur en tidning görs och vem som äger den, och vad de olika delarna av en tidning och en artikel heter.',
   '{新聞|しんぶん}がどのように{作|つく}られ、{誰|だれ}が{持|も}っているのかを{学|まな}び、{新聞|しんぶん}や{記事|きじ}のそれぞれの{部分|ぶぶん}の{名前|なまえ}がわかるようになります。',
   'B1', reading, conv, tags=['medier', 'nyheter'])
