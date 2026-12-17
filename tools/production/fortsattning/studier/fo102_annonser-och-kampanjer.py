import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.reklambyrå.1', examples=[
    {'sv': 'Hon jobbar med bilder och text på en reklambyrå.', 'ja': '{彼女|かのじょ}は{広告代理店|こうこくだいりてん}で{画像|がぞう}や{文章|ぶんしょう}の{仕事|しごと}をしています。'},
    {'sv': 'Kommunen anlitade en reklambyrå för att göra kampanjen.', 'ja': '{市|し}はキャンペーンを{作|つく}るために{広告代理店|こうこくだいりてん}に{依頼|いらい}しました。'}])
fix('s.reklampaus.1', defSv='En kort paus när man tittar på tv eller lyssnar på radio, när det kommer reklam.',
    defJa='テレビやラジオの{途中|とちゅう}で、{広告|こうこく}が{流|なが}れる{短|みじか}い{休|やす}み。')
fix('s.jingel.1', explanation={
    'sv': 'En jingel är lite kort musik, ofta med några få ord, som ett företag använder i sin reklam på radio, tv eller nätet. Den ska vara så enkel att man inte kan glömma den, och när man hör den ska man tänka på företaget. Radiokanaler har också egna jinglar.',
    'ja': '「jingel」は、{会社|かいしゃ}がラジオ、テレビ、ネットの{広告|こうこく}で{使|つか}う、{短|みじか}い{音楽|おんがく}です。{言葉|ことば}が{少|すこ}し{入|はい}っていることもよくあります。{忘|わす}れられないほど{簡単|かんたん}で、{聞|き}くとその{会社|かいしゃ}を{思|おも}い{出|だ}すように{作|つく}られています。ラジオ{局|きょく}にも{自分|じぶん}たちのジングルがあります。'})
reading = ('Reklam runt omkring oss', [
 'Reklam finns nästan överallt: på tv, på nätet, på bussar och i brevlådan. Bakom den står en annonsör, ett företag eller en organisation som betalar för att synas. Ofta anlitar annonsören en reklambyrå, där människor skriver texter, gör bilder och planerar var reklamen ska synas.',
 'På tv kommer reklamen i en reklampaus. En reklamfilm är ofta bara trettio sekunder lång, så den måste fånga tittarna direkt. Många företag använder en jingel, en kort sång som är lätt att komma ihåg. När man hör den, ska man tänka på företaget.',
 'Ute i staden ser man reklamskyltar på väggar och vid vägar. Hemma kommer direktreklam i brevlådan. I Sverige kan man sätta en lapp på brevlådan med texten ”Ingen reklam, tack”. Då får man ingen reklam utan namn.',
 'Medierna behöver reklam. Tidningar och sidor på nätet får mycket av sina pengar från annonsörer. Därför är det viktigt att annonsörerna inte bestämmer vad journalisterna skriver. Den som vill slippa reklam kan ofta betala för en reklamfri tjänst, till exempel en app eller en kanal.',
 'Reklam vill alltid sälja något. Den visar fördelarna, men sällan nackdelarna. För att få en helhetsbild av en vara bör man därför också läsa tester och andra köpares åsikter.'],
 [ch('q1', 'detail', 'Vem betalar för reklamen?', ['Annonsören', 'Reklambyrån', 'Journalisten', 'Den som tittar'],
     'Bakom den står en annonsör, ett företag eller en organisation som betalar för att synas.', '{広告|こうこく}の{背後|はいご}には、お{金|かね}を{払|はら}う{広告主|こうこくぬし}がいます。'),
  tf('q2', 'detail', 'Med en lapp på brevlådan kan man slippa reklam utan namn.', True,
     'Då får man ingen reklam utan namn.', '{郵便受|ゆうびんう}けに{張|は}り{紙|がみ}をすれば、{宛名|あてな}のない{広告|こうこく}は{来|こ}なくなります。'),
  ch('q3', 'usage', 'Vilket ord passar? En kort sång i reklam som är lätt att komma ihåg är en …', ['jingel', 'reklamskylt', 'reklampaus', 'annonsör'],
     'Många företag använder en jingel, en kort sång som är lätt att komma ihåg.', '{覚|おぼ}えやすい{短|みじか}いCMの{音楽|おんがく}は「jingel（ジングル）」です。'),
  tf('q4', 'inference', 'Reklam ger alltid en helhetsbild av en vara.', False,
     'Den visar fördelarna, men sällan nackdelarna.', '{広告|こうこく}はよい{点|てん}を{見|み}せますが、{悪|わる}い{点|てん}はほとんど{見|み}せないので、{全体像|ぜんたいぞう}はわかりません。'),
  ch('q5', 'inference', 'Vad kunde hända om annonsörerna fick bestämma vad journalisterna skriver?', ['Tidningen skulle skriva det som annonsörerna vill', 'Reklamen skulle bli kortare', 'Tidningen skulle bli reklamfri', 'Annonsörerna skulle sluta betala'],
     'Därför är det viktigt att annonsörerna inte bestämmer vad journalisterna skriver.', '{広告主|こうこくぬし}が{記事|きじ}の{内容|ないよう}を{決|き}めると、{新聞|しんぶん}は{広告主|こうこくぬし}に{都合|つごう}のいいことを{書|か}くようになってしまいます。')])
conv = ('Ni pratar om reklam i vardagen.',
 ['Vilken jingel från en reklamfilm kommer du ihåg?', 'Har du en lapp mot reklam på din brevlåda? Varför eller varför inte?',
  'Skulle du betala för att se film reklamfritt?', 'Är reklam i Japan annorlunda än reklam i Sverige?'])
fo(102, 'annonser-och-kampanjer', 'Annonser och kampanjer', '{広告|こうこく}とキャンペーン',
   'Lär dig tala om var reklam finns, vem som står bakom den och hur man kan läsa den med kritiska ögon.',
   '{広告|こうこく}がどこにあるか、{誰|だれ}がその{背後|はいご}にいるか、そして{広告|こうこく}を{批判的|ひはんてき}に{見|み}る{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['medier', 'reklam'])
