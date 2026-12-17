import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.rådvill.1', explanation={
    'sv': 'Rådvill betyder att man inte vet vad man ska göra och att man skulle behöva ett råd. Man kan bli rådvill när något händer som man inte hade väntat sig, eller när man ska hjälpa någon och inte vet hur. Ordet är lite formellt; i vardagen säger man ofta att man inte vet vad man ska ta sig till.',
    'ja': '「rådvill」は、どうすればいいかわからず、アドバイスがほしい{状態|じょうたい}のことです。{思|おも}いがけないことが{起|お}きたときや、{誰|だれ}かを{助|たす}けたいのにどうすればいいかわからないときに、そうなることがあります。{少|すこ}しあらたまった{言葉|ことば}で、{日常会話|にちじょうかいわ}では「jag vet inte vad jag ska ta mig till（どうしていいかわからない）」とよく{言|い}います。'})
fix('s.pekpinne.1', defSv='Råd eller ord om vad man ska göra, som får den andra att känna sig som ett litet barn.',
    defJa='{何|なに}をすべきかについての、{相手|あいて}を{小|ちい}さな{子|こ}どものような{気持|きも}ちにさせるアドバイスや{言葉|ことば}。',
    explanation={
    'sv': 'En pekpinne var förr en lång pinne som läraren pekade med på tavlan. I dag betyder ordet råd som låter som när en vuxen säger till ett barn vad det ska göra, och där den ena tror att hen vet bättre. Man säger ofta att något ska vara utan pekpinnar, alltså vänligt och på samma nivå som den andra.',
    'ja': '「pekpinne」は{昔|むかし}、{先生|せんせい}が{黒板|こくばん}を{指|さ}すのに{使|つか}った{長|なが}い{棒|ぼう}のことでした。{今|いま}では、{大人|おとな}が{子|こ}どもに{何|なに}をすべきか{言|い}うように{聞|き}こえ、{片方|かたほう}が{自分|じぶん}のほうがよく{知|し}っていると{思|おも}っているアドバイスのことを{言|い}います。「utan pekpinnar（お{説教|せっきょう}ぬきで）」、つまり{相手|あいて}と{対等|たいとう}にやさしく、とよく{言|い}います。'})
fix('s.ursäkta.1', defSv='Förlåta något litet. Man säger ”Ursäkta!” när man vill fråga en okänd person något eller när man har gjort ett litet fel.',
    defJa='ちょっとしたことを{許|ゆる}す。{知|し}らない{人|ひと}に{何|なに}かを{聞|き}きたいときや、{小|ちい}さな{間違|まちが}いをしたときに「すみません」という{意味|いみ}で{言|い}う。')
reading = ('När Nils hade det svårt', [
 'Karins bror Nils förlorade sitt jobb i våras. Han går igenom en svår tid och sover dåligt. Karin vill hjälpa honom, men hon står rådvill. Ska hon ge råd, eller ska hon bara lyssna?',
 'Hon rådfrågar sin mamma. – Ge inte för många tips på en gång, säger mamma. Han har redan fått många välmenande råd från släkten. Och ge råd utan pekpinnar. Ibland behöver man bara ett lyssnande öra.',
 'Karin ringer Nils och är förstående. – Jag känner med dig, säger hon. Hon lovar att finnas där när han behöver henne, och hon kör honom till möten.',
 'En kväll ringer Nils sent. – Ursäkta att jag ringer så här sent, säger han. Vad tycker du att jag ska göra? – Om jag var du skulle jag prata med någon som hjälper folk att hitta jobb, säger Karin. Nils tar till sig rådet och bokar en tid.',
 'Nils ska skriva ett brev till ett företag där han vill jobba. Karin skriver inte brevet åt honom, men hon visar hur man gör. – Tack för att du stöttar mig, säger Nils. Nu ser han fram emot framtiden igen.'],
 [ch('q1', 'detail', 'Varför har Nils det svårt?', ['Han har förlorat sitt jobb', 'Han är sjuk', 'Han har flyttat', 'Han har bråkat med Karin'],
     'Karins bror Nils förlorade sitt jobb i våras.', 'ニルスは{春|はる}に{仕事|しごと}を{失|うしな}いました。'),
  ch('q2', 'usage', 'Vad betyder det att Karin ”står rådvill”?', ['Hon vet inte vad hon ska göra', 'Hon står och väntar på bussen', 'Hon är arg på Nils', 'Hon har många idéer'],
     'Karin vill hjälpa honom, men hon står rådvill.', '「rådvill」は、どうすればいいかわからないという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vilket råd ger mamma?', ['Ge inte för många tips på en gång', 'Ring inte Nils', 'Skriv hans brev åt honom', 'Ge honom pengar'],
     '– Ge inte för många tips på en gång, säger mamma.', 'お{母|かあ}さんは、{一度|いちど}にたくさんのヒントを{与|あた}えないように、と{言|い}いました。'),
  tf('q4', 'inference', 'Karin vill att Nils ska klara brevet själv.', True,
     'Karin skriver inte brevet åt honom, men hon visar hur man gör.', 'カリンは{代|か}わりに{書|か}かず、{書|か}き{方|かた}を{見|み}せます。ニルスが{自分|じぶん}でできるようにしたいのです。'),
  tf('q5', 'inference', 'Nils mår sämre i slutet av texten.', False,
     'Nu ser han fram emot framtiden igen.', 'ニルスはまた{将来|しょうらい}を{楽|たの}しみにしているので、{元気|げんき}になってきています。')])
conv = ('Ni pratar om att ge råd och stöd till någon som har det svårt.',
 ['Vill du helst ha råd eller ett lyssnande öra när du har det svårt?', 'Vem brukar du rådfråga när du ska bestämma något viktigt?', 'Har du fått välmenande råd som inte hjälpte?', 'Hur kan man stötta en vän utan att ta över?'])
vd(113, 'stotta-nagon-som-har-det-svart', 'Stötta någon som har det svårt', 'つらい{人|ひと}を{支|ささ}える',
   'Lär dig ge råd och stöd till någon som har det svårt: när man ska ge tips, när man ska lyssna och hur man visar att man förstår.',
   'つらい{思|おも}いをしている{人|ひと}に{助言|じょげん}や{支|ささ}えを{与|あた}えることを{学|まな}びます。いつアドバイスをし、いつ{話|はなし}を{聞|き}くか、そして{理解|りかい}していることをどう{示|しめ}すかがわかるようになります。',
   'B1', reading, conv, tags=['relationer', 'råd', 'stöd'])
