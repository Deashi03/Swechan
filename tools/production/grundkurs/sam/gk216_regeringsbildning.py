import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Orden hade inga okända ordformer längs vägen; bara texten skrivs om.

fix('s.förhandla.1', examples=[
 {'sv': 'De som arbetar på fabriken förhandlar om högre löner.', 'ja': '{工場|こうじょう}で{働|はたら}く{人|ひと}たちは{賃上|ちんあ}げについて{交渉|こうしょう}しています。'}])
fix('s.stödparti.1', explanation={
 'sv': 'Ett stödparti har inga ministrar, men det röstar för regeringens viktigaste förslag, till exempel statsbudgeten. Som tack för det får stödpartiet ofta igenom några av sina egna frågor. Stödpartier är vanliga när det finns en minoritetsregering.',
 'ja': '「stödparti」には{大臣|だいじん}がいませんが、{予算|よさん}など{政府|せいふ}の{重要|じゅうよう}な{案|あん}に{賛成|さんせい}{票|ひょう}を{入|い}れます。その{代|か}わりに、{自分|じぶん}たちの{政策|せいさく}の{一部|いちぶ}を{実現|じつげん}させてもらうことがよくあります。{少数与党政権|しょうすうよとうせいけん}のときによく{見|み}られます。'})
reading = ('Vem ska styra landet?', [
 'Det har varit val i september, och resultatet är jämnt. Inget av de två blocken har fått mer än hälften av platserna i riksdagen. Ett litet parti i mitten kan nu bestämma vilket block som får makten. Därför börjar en svår regeringsbildning.',
 'Den gamla regeringen har avgått, men den fortsätter att styra tills en ny regering är klar. Talmannen gör en talmansrunda och träffar alla partiledare, en i taget, för att ta reda på vem som kan bilda regering.',
 'Partierna förhandlar i flera veckor. Två partier vill bilda en koalition, men tillsammans har de inte tillräckligt många platser. En koalitionsregering med de två partierna skulle bli en minoritetsregering. De behöver ett stödparti, som röstar för regeringens viktigaste förslag utan att själv ha några ministrar.',
 'Till slut skriver tre partier ett avtal. Alla har fått ge upp något. Det lilla partiet i mitten vill inte vara med i regeringen, men lovar att inte rösta emot den nya statsministern.',
 'Dagen då riksdagen röstar om statsministern är läktaren full av åhörare. Tv och riksdagens webbplats direktsänder från kammaren. Mindre än hälften av riksdagsledamöterna röstar nej, och därför har riksdagen sagt ja till talmannens förslag. I Sverige räcker det alltså att en majoritet inte röstar emot.'],
 [ch('q1', 'inference', 'Varför blir regeringsbildningen svår?', ['Inget block har mer än hälften av platserna', 'Talmannen är sjuk', 'Riksdagen har inget hus', 'Alla partier vill bli stödpartier'],
     'Inget av de två blocken har fått mer än hälften av platserna i riksdagen.', 'どちらの{陣営|じんえい}も{国会|こっかい}の{議席|ぎせき}の{半数|はんすう}を{超|こ}えていないからです。'),
  ch('q2', 'detail', 'Vem styr landet medan partierna förhandlar?', ['Den gamla regeringen', 'Talmannen', 'Det lilla partiet i mitten', 'Åhörarna'],
     'Den gamla regeringen har avgått, men den fortsätter att styra tills en ny regering är klar.', '{古|ふる}い{政府|せいふ}は{辞任|じにん}しましたが、{新|あたら}しい{政府|せいふ}ができるまで{国|くに}を{治|おさ}め{続|つづ}けます。'),
  ch('q3', 'usage', 'Vad gör ett stödparti?', ['Röstar för regeringens viktigaste förslag utan att ha ministrar', 'Får flest ministrar i regeringen', 'Gör en talmansrunda', 'Direktsänder debatterna'],
     'De behöver ett stödparti, som röstar för regeringens viktigaste förslag utan att själv ha några ministrar.', '{閣外協力|かくがいきょうりょく}する{政党|せいとう}は、{自分|じぶん}たちの{大臣|だいじん}を{持|も}たずに、{政府|せいふ}の{重要|じゅうよう}な{案|あん}に{賛成|さんせい}します。'),
  tf('q4', 'detail', 'Den nya regeringen har mer än hälften av platserna i riksdagen.', False,
     'En koalitionsregering med de två partierna skulle bli en minoritetsregering.', '{二|ふた}つの{政党|せいとう}の{連立政権|れんりつせいけん}は、{少数与党政権|しょうすうよとうせいけん}になります。'),
  tf('q5', 'inference', 'För att godkänna statsministern behövde inte mer än hälften av riksdagsledamöterna rösta ja.', True,
     'I Sverige räcker det alltså att en majoritet inte röstar emot.', 'スウェーデンでは、{過半数|かはんすう}が{反対|はんたい}しなければそれで{十分|じゅうぶん}です。')])
conv = ('Ni pratar om hur en ny regering bildas.',
 ['Hur bildas en ny regering i Japan? Vad är likt och olikt Sverige?', 'Vad är bra och dåligt med en koalitionsregering?',
  'Skulle du vilja sitta som åhörare i riksdagen? Varför?', 'Varför ger partier upp något när de förhandlar, tror du?'])
gk(216, 'regeringsbildning', 'Regeringsbildning', '{組閣|そかく}',
   'Lär dig förklara hur en ny regering bildas efter ett val i Sverige, och varför partierna ofta måste förhandla och samarbeta.',
   'スウェーデンで{選挙|せんきょ}の{後|あと}に{新|あたら}しい{政府|せいふ}がどのようにつくられるのか、そしてなぜ{政党|せいとう}どうしが{交渉|こうしょう}し{協力|きょうりょく}しなければならないことが{多|おお}いのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'regering', 'riksdag'],
   factSources=[('Talmannen samråder med partiledarna och föreslår en statsminister; förslaget godkänns om inte mer än hälften av riksdagens ledamöter röstar nej.', 'Regeringsformen 6 kap. 4–5 §§ (riksdagen.se)', 'årligen'),
                ('En regering som har avgått fortsätter som övergångsregering tills en ny regering har tillträtt.', 'Regeringsformen 6 kap. (riksdagen.se)', 'årligen'),
                ('Debatter och voteringar i riksdagens kammare sänds direkt på riksdagens webbplats.', 'Riksdagen: Webb-tv (riksdagen.se)', 'årligen')])
