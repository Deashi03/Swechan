import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','argumentation','forskning']

# Strict vocabulary: existing senses rewritten with core words + earlier modules.
set_sense('s.slutsats.1',explanation={'sv':'Man kommer fram till en slutsats efter att ha tänkt, läst eller räknat. I en längre text står slutsatsen ofta sist.',
  'ja':'{考|かんが}えたり、{読|よ}んだり、{計算|けいさん}したりしたあとで{結論|けつろん}にたどり{着|つ}きます。{長|なが}い{文章|ぶんしょう}では、{結論|けつろん}は{最後|さいご}に{書|か}かれることが{多|おお}いです。'})
set_sense('s.tyda-på.1',frame={'subject':'Siffrorna','complement':'att det stämmer'})
set_sense('s.påvisa.1',examples=[
  {'sv':'Läkaren kunde påvisa sjukdomen med ett enkelt test.','ja':'{医者|いしゃ}は{簡単|かんたん}な{検査|けんさ}でその{病気|びょうき}を{確|たし}かめることができました。'},
  {'sv':'Forskarna kunde påvisa ett samband mellan kost och sjukdom.','ja':'{研究者|けんきゅうしゃ}たちは、{食生活|しょくせいかつ}と{病気|びょうき}の{関係|かんけい}を{示|しめ}すことができました。'}],
  explanation={'sv':'Påvisa är ett formellt ord som är vanligt i vetenskapliga texter. Det betyder att man har visat något med hjälp av belägg, till exempel en analys. Man påvisar till exempel ett samband eller en sjukdom. Det är starkare än tyda på.',
    'ja':'「påvisa」は{科学的|かがくてき}な{文章|ぶんしょう}によく{出|で}てくるかたい{言葉|ことば}です。{分析|ぶんせき}などの{根拠|こんきょ}によって{何|なに}かを{示|しめ}したことを{表|あらわ}します。たとえば{関連|かんれん}や{病気|びょうき}を「påvisa」します。「tyda på（{示唆|しさ}する）」より{強|つよ}い{言葉|ことば}です。'})
set_sense('s.resonemang.1',explanation={'sv':'Ett resonemang är en rad tankar som hänger ihop. Man kan föra ett resonemang, följa någons resonemang eller tycka att ett resonemang håller eller inte håller. I skolan och på universitetet vill lärarna ofta se ditt resonemang, inte bara svaret.',
  'ja':'「resonemang」は、つながった{考|かんが}えの{連|つら}なりです。「föra ett resonemang（{論|ろん}を{進|すす}める）」「följa någons resonemang（{人|ひと}の{論|ろん}についていく）」「resonemanget håller（その{論|ろん}は{成|な}り{立|た}つ）」のように{言|い}います。{学校|がっこう}や{大学|だいがく}では、{先生|せんせい}は{答|こた}えだけでなく、{考|かんが}えの{筋道|すじみち}を{見|み}たがることがよくあります。'})
set_sense('s.bekräfta.1',examples=[
  {'sv':'Kan du bekräfta tiden?','ja':'{時間|じかん}を{確認|かくにん}してもらえますか。'},
  {'sv':'Kan du bekräfta att du kommer i morgon?','ja':'{明日|あした}{来|く}ることを{確認|かくにん}してもらえますか。'}],
  explanation={'sv':'Att bekräfta betyder att man säger eller visar att något stämmer eller är klart, till exempel en tid hos läkaren. Man kan få ett mejl där man ska bekräfta att man kommer.',
    'ja':'「bekräfta」は、{医者|いしゃ}の{予約|よやく}の{時間|じかん}など、{何|なに}かが{正|ただ}しい、または{確定|かくてい}していると{言|い}ったり{示|しめ}したりすることです。{来|く}ることを{確認|かくにん}するためのメールが{来|く}ることがあります。'},
  frame={'subject':'Hon','complement':'tiden'})

E=[
x('sannolikt','adverb','B1',
  s('おそらく、たぶん','Används när man tror att något är sant eller kommer att hända, men inte vet säkert.','{確|たし}かではないが、あることが{正|ただ}しい、または{起|お}こるだろうと{思|おも}うときに{使|つか}う。',
    'Det blir sannolikt regn i morgon.','{明日|あした}はおそらく{雨|あめ}になるでしょう。',
    ex2=('Resultatet beror sannolikt på att gruppen var liten.','その{結果|けっか}は、おそらくグループが{小|ちい}さかったことによるものです。'),
    coll=['mycket sannolikt','sannolikt inte'],
    expl=('Sannolikt säger att något nog är så, men att man inte vet säkert. Det betyder nästan samma sak som troligen men låter mer formellt och är vanligt i texter om forskning: Skillnaden beror sannolikt på åldern. Kanske är svagare; sannolikt säger att det nog är så.',
          '「sannolikt」は、あることがたぶんそうだが、{確|たし}かではないことを{表|あらわ}します。「troligen」とほとんど{同|おな}じ{意味|いみ}ですが、よりかたく{聞|き}こえ、{研究|けんきゅう}の{文章|ぶんしょう}でよく{使|つか}われます：「Skillnaden beror sannolikt på åldern（その{違|ちが}いはおそらく{年齢|ねんれい}によるものだ）」。「kanske（もしかすると）」はもっと{弱|よわ}く、「sannolikt」はそうでない{可能性|かのうせい}より、そうである{可能性|かのうせい}のほうが{高|たか}いことを{表|あらわ}します。')),
  inv='SO'),
x('således','adverb','B2',
  s('したがって、つまり','Används för att visa att något följer av det man just har sagt.','{今|いま}{言|い}ったことから{導|みちび}かれることを{示|しめ}すときに{使|つか}う。',
    'Alla svarade ja. Förslaget är således antaget.','{全員|ぜんいん}が{賛成|さんせい}しました。したがって、その{案|あん}は{可決|かけつ}されました。',
    ex2=('Gruppen var liten, och resultatet gäller således inte alla.','グループは{小|ちい}さかったので、その{結果|けっか}はしたがってすべての{人|ひと}に{当|あ}てはまるわけではありません。'),
    reg='formal',coll=['det är således …','och således'],
    expl=('Således betyder ungefär alltså eller därför: det som kommer nu följer av det man nyss har sagt. Kursen är full. Du kan således inte börja i år. Ordet är formellt och vanligt i skriven text. Alltså används mer i tal, och följaktligen är ännu mer formellt.',
          '「således」は「alltså」や「därför」とだいたい{同|おな}じで、{今|いま}{言|い}ったことから{次|つぎ}のことが{導|みちび}かれることを{表|あらわ}します：「Kursen är full. Du kan således inte börja i år（{講座|こうざ}は{満員|まんいん}だ。したがって、{今年|ことし}は{始|はじ}められない）」。かたい{言葉|ことば}で、{書|か}き{言葉|ことば}によく{出|で}てきます。{話|はな}し{言葉|ことば}では「alltså」をよく{使|つか}い、「följaktligen」はさらにかたい{言葉|ことば}です。')),
  inv='SO'),
v('framstå','4 framstår framstod framstått framstå','B2',
  s('（〜のように）{見|み}える、{思|おも}われる','Verka vara på ett visst sätt för andra, så att de ser det eller den så.','ほかの{人|ひと}にとってあるように{見|み}え、そのように{受|う}け{取|と}られる。',
    'Efter den nya studien framstår frågan som viktigare än förut.','{新|あたら}しい{研究|けんきゅう}の{後|あと}、その{問題|もんだい}は{以前|いぜん}より{重要|じゅうよう}に{見|み}えます。',
    frame='Hon|som ett gott exempel',coll=['framstå som …','framstå tydligt','framstå i en annan dager'],
    ex2=('Han ville inte framstå som dum.','{彼|かれ}はばかだと{思|おも}われたくありませんでした。'),
    expl=('Den som framstår som något verkar vara så för andra: Hon framstår som säker. Det säger hur något ser ut för andra, inte om det verkligen är så. Nästan alltid används framstå som. Verka betyder ungefär samma sak, men framstå är mer formellt.',
          '「framstå som …」は、ほかの{人|ひと}にそう{見|み}えることです：「Hon framstår som säker（{彼女|かのじょ}は{自信|じしん}があるように{見|み}える）」。ほかの{人|ひと}にどう{見|み}えるかを{言|い}うもので、{本当|ほんとう}にそうかどうかは{言|い}っていません。ほとんどいつも「framstå som」の{形|かたち}で{使|つか}います。「verka」もほぼ{同|おな}じ{意味|いみ}ですが、「framstå」のほうがかたい{言葉|ことば}です。')),
  inv='SO'),
]
order=['s.slutsats.1','s.anta.1','s.tyda-på.1','sannolikt','s.påvisa.1','s.resonemang.1','s.bekräfta.1','s.följaktligen.1','således','framstå']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Vad kan vi säga?',[
 'Nu ska Kenji och Sara skriva slutsatsen. Sara föreslår: ”Vår studie påvisar att svenska vänner är nyckeln till språket.” Karin skakar på huvudet. – Påvisa är ett starkt ord, säger hon. Ni har bara 112 svar.',
 '– Era data tyder på att vänner hjälper, fortsätter Karin. Det är sannolikt så, men det är inte säkert. Kanske är det tvärtom: de som redan kan mycket svenska får lättare svenska vänner.',
 'Kenji förstår. De har antagit att vännerna kom först och språket sedan. Nu skriver de om sitt resonemang steg för steg: ”De som har svenska vänner pratar mer svenska. Vänner är således viktiga för många. Vi vet dock inte vad som kom först.”',
 'Sedan läser de två andra studier om samma fråga. Båda bekräftar att vänner och språk hänger ihop. Följaktligen framstår deras slutsats nu som starkare, även om den inte påstår för mycket.',
 '– Bra, säger Karin. En god slutsats säger inte mer än vad ni kan visa. Kenji skriver upp det i sin mobil.'],
 [ch('q1','cause','Varför skakar Karin på huvudet åt Saras mening?',['Påvisa är för starkt när man bara har 112 svar','Meningen är för lång','Sara har glömt att skriva om vänner','Studien gäller inte språk'],'Påvisa är ett starkt ord, säger hon. Ni har bara 112 svar.','112{件|けん}の{回答|かいとう}しかないのに「påvisa（{証明|しょうめい}する）」は{強|つよ}すぎるからです。'),
  ch('q2','usage','Vad menar Karin med att det kanske är tvärtom?',['Att de som redan kan svenska får lättare svenska vänner','Att vänner gör det svårare att lära sig','Att svenskar inte vill ha nya vänner','Att studien har för många svar'],'Kanske är det tvärtom: de som redan kan mycket svenska får lättare svenska vänner.','スウェーデン{語|ご}がすでによくできる{人|ひと}のほうが、スウェーデン{人|じん}の{友人|ゆうじん}を{作|つく}りやすいのかもしれない、ということです。'),
  ch('q3','detail','Vad hade Kenji och Sara antagit?',['Att vännerna kom först och språket sedan','Att alla hade svenska vänner','Att språket kom först','Att studien var för liten'],'De har antagit att vännerna kom först och språket sedan.','{友人|ゆうじん}が{先|さき}で、{言葉|ことば}が{後|あと}だと{思|おも}い{込|こ}んでいました。'),
  tf('q4','detail','De andra studierna säger något annat än Kenji och Saras studie.',False,'Båda bekräftar att vänner och språk hänger ihop.','ほかの{二|ふた}つの{研究|けんきゅう}も、{同|おな}じことを{確認|かくにん}しています。'),
  tf('q5','inference','Karin tycker att en slutsats inte ska påstå för mycket.',True,'En god slutsats säger inte mer än vad ni kan visa.','{示|しめ}せること{以上|いじょう}を{言|い}わないのがよい{結論|けつろん}だと{言|い}っています。')])
conv=('Ni pratar om hur säker man kan vara när man drar en slutsats.',
 ['Har du dragit en slutsats som visade sig vara fel?','Vad är skillnaden mellan att något tyder på något och att det påvisar något?','Vad antar du om en person som du träffar för första gången?','Hur kan man bekräfta att en slutsats stämmer?'])
module('dra-slutsatser','SWC-KUL-07-03-06','{結論|けつろん}を{導|みちび}く',
 'Hur man drar en slutsats som håller: att skilja mellan det som är säkert och det som bara är troligt, att visa sitt resonemang steg för steg och att inte säga mer än man kan visa.',
 'しっかりした{結論|けつろん}の{導|みちび}き{方|かた}を{学|まな}びます。{確|たし}かなことと、たぶんそうだというだけのことを{区別|くべつ}すること、{考|かんが}えの{筋道|すじみち}を{一歩|いっぽ}ずつ{示|しめ}すこと、そして{示|しめ}せること{以上|いじょう}を{言|い}わないことがわかります。',
 'B2',[prev('m.resultat-och-analys')],words,reading,conv,E,4867+20)
