import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.prenumeration.1',
 synonyms=[{'senseId': 's.prenumerera.1', 'relation': 'related'}, {'senseId': 's.teckna.1', 'relation': 'related'}],
 defSv='När man betalar varje månad eller varje år för att få en tidning eller en tjänst.',
 defJa='{新聞|しんぶん}やサービスを{受|う}けるために、{毎月|まいつき}や{毎年|まいとし}お{金|かね}を{払|はら}うこと。',
 explanation={'sv': 'En prenumeration är när man betalar, ofta varje månad, för att få något, till exempel en tidning eller en tjänst på nätet. Den fortsätter tills man säger upp den.',
              'ja': '「prenumeration」は、{新聞|しんぶん}やネットのサービスなどを{受|う}けるために、よく{毎月|まいつき}お{金|かね}を{払|はら}うことです。{解約|かいやく}するまで{続|つづ}きます。'},
 usageNote={'sv': 'Man säger prenumeration på något: Jag har en prenumeration på tidningen. Man beställer en prenumeration när man börjar, säger upp den när man inte vill ha den längre och förnyar den när en ny period börjar.',
            'ja': '「prenumeration på 〜（〜の{定期購読|ていきこうどく}）」と{言|い}います：Jag har en prenumeration på tidningen.（{新聞|しんぶん}を{定期購読|ていきこうどく}しています）{始|はじ}めるときは「beställa（{申|もう}し{込|こ}む）」、やめるときは「säga upp（{解約|かいやく}する）」、{新|あたら}しい{期間|きかん}が{始|はじ}まるときは「förnya（{更新|こうしん}する）」と{言|い}います。'})
fix('s.kvällstidning.1', explanation={
 'sv': 'I Sverige finns två sorters dagstidningar. Morgontidningar kommer på morgonen, och många får dem hem varje dag och betalar för dem varje månad. Kvällstidningar har stora rubriker och skriver mycket om brott, sport och kändisar. Förr kom de ut på eftermiddagen, därför heter de kvällstidningar. I dag läser de flesta dem på nätet.',
 'ja': 'スウェーデンの{日刊紙|にっかんし}には{二|ふた}{種類|しゅるい}あります。{朝刊紙|ちょうかんし}は{朝|あさ}に{出|で}て、{多|おお}くの{人|ひと}が{毎日|まいにち}{家|いえ}に{届|とど}けてもらい、{毎月|まいつき}お{金|かね}を{払|はら}っています。「kvällstidning」は{大|おお}きな{見出|みだ}しで、{事件|じけん}、スポーツ、{有名人|ゆうめいじん}のことをよく{書|か}きます。{昔|むかし}は{午後|ごご}に{出|で}ていたので「{夕方|ゆうがた}の{新聞|しんぶん}」と{呼|よ}ばれますが、{今|いま}はほとんどの{人|ひと}がネットで{読|よ}んでいます。'})
fix('s.komma-ut.3', examples=[
 {'sv': 'Till slut kom det ut att han inte hade sagt sanningen.', 'ja': 'ついに、{彼|かれ}が{本当|ほんとう}のことを{言|い}っていなかったことが{明|あ}るみに{出|で}ました。'}])
fix('s.upplaga.1', explanation={
 'sv': 'Upplaga betyder hur många av en tidning eller en bok som trycks. En stor upplaga betyder att många köper den. Många papperstidningar har en mindre upplaga i dag än förr, eftersom fler läser nyheter på nätet. Om böcker säger man också första upplagan, det vill säga den första gången boken trycktes.',
 'ja': '「upplaga」は、{新聞|しんぶん}や{本|ほん}が{何部|なんぶ}{印刷|いんさつ}されるかということです。「en stor upplaga（{発行部数|はっこうぶすう}が{多|おお}い）」は、たくさんの{人|ひと}が{買|か}っているという{意味|いみ}です。ネットでニュースを{読|よ}む{人|ひと}が{増|ふ}えたので、{今|いま}は{多|おお}くの{紙|かみ}の{新聞|しんぶん}の{部数|ぶすう}が{昔|むかし}より{少|すく}なくなっています。{本|ほん}については「första upplagan（{初版|しょはん}）」とも{言|い}います。'})
reading = ('Tidningar på papper och på nätet', [
 'I Sverige läser många människor en dagstidning, alltså en tidning som kommer ut nästan varje dag. Det finns två sorter. En morgontidning kommer tidigt på morgonen, och många får den hem till dörren. En kvällstidning har stora rubriker och många bilder och skriver mycket om sport och kända personer.',
 'Den som vill ha morgontidningen hemma har ofta en prenumeration. Man betalar varje månad, och tidningen kommer tills man säger upp den. Ett tidningsbud lämnar tidningen i brevlådan tidigt på morgonen, medan de flesta fortfarande sover.',
 'Tidningen trycks på natten på ett tryckeri. Upplagan visar hur många tidningar som trycks varje gång. En stor upplaga betyder att många köper tidningen.',
 'Det finns också gratistidningar, som man får utan att betala, till exempel på bussen eller tåget. De får sina pengar från företag som vill synas i tidningen.',
 'I dag läser fler och fler nyheterna på nätet. Därför har många papperstidningar en mindre upplaga än förr. Men en del människor vill fortfarande hålla en papperstidning i handen när de dricker sitt kaffe.'],
 [ch('q1', 'detail', 'Vem lämnar tidningen i brevlådan?', ['Ett tidningsbud', 'Ett tryckeri', 'En kvällstidning', 'En läsare'],
     'Ett tidningsbud lämnar tidningen i brevlådan tidigt på morgonen, medan de flesta fortfarande sover.', '{新聞配達員|しんぶんはいたついん}が{朝早|あさはや}く{郵便受|ゆうびんう}けに{新聞|しんぶん}を{入|い}れます。'),
  tf('q2', 'detail', 'En gratistidning kostar lite pengar.', False,
     'Det finns också gratistidningar, som man får utan att betala, till exempel på bussen eller tåget.', 'フリーペーパーはお{金|かね}を{払|はら}わずにもらえます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag betalar varje månad, för jag har en … på tidningen.”', ['prenumeration', 'upplaga', 'tryckeri', 'morgontidning'],
     'Den som vill ha morgontidningen hemma har ofta en prenumeration.', '{毎月|まいつき}{払|はら}って{新聞|しんぶん}を{受|う}け{取|と}るのは「prenumeration（{定期購読|ていきこうどく}）」です。'),
  tf('q4', 'inference', 'Färre människor köper papperstidningar i dag än förr.', True,
     'Därför har många papperstidningar en mindre upplaga än förr.', '{発行部数|はっこうぶすう}が{減|へ}っているので、{紙|かみ}の{新聞|しんぶん}を{買|か}う{人|ひと}は{減|へ}っています。'),
  ch('q5', 'usage', 'Vad betyder det att en tidning ”kommer ut” varje dag?', ['Att den blir klar och finns att läsa varje dag', 'Att den går ut ur huset', 'Att den trycks på natten', 'Att den är gratis'],
     'I Sverige läser många människor en dagstidning, alltså en tidning som kommer ut nästan varje dag.', '「komma ut」は、{新聞|しんぶん}ができあがって{読|よ}めるようになる、という{意味|いみ}です。')])
conv = ('Ni pratar om hur ni läser nyheter.',
 ['Läser du nyheter på papper eller på nätet? Varför?', 'Har du en prenumeration på en tidning eller en tjänst?',
  'Vilka skillnader finns mellan japanska och svenska tidningar?', 'Tror du att papperstidningar finns kvar om tjugo år?'])
gk(87, 'dagstidningar-i-sverige', 'Dagstidningar i Sverige', 'スウェーデンの{日刊紙|にっかんし}',
   'Lär dig vilka sorters tidningar som finns i Sverige, hur en tidning kommer till läsaren och varför papperstidningarna har färre läsare i dag.',
   'スウェーデンにどんな{種類|しゅるい}の{新聞|しんぶん}があるか、{新聞|しんぶん}がどのように{読者|どくしゃ}に{届|とど}くか、そしてなぜ{今|いま}{紙|かみ}の{新聞|しんぶん}の{読者|どくしゃ}が{減|へ}っているのかを{学|まな}びます。',
   'B1', reading, conv, tags=['medier', 'tidningar'])
