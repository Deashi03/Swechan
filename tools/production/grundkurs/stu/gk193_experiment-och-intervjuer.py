import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.förutsägelse.1', explanation={
 'sv': 'En förutsägelse är ett påstående om vad som kommer att hända. Inom forskning gör man förutsägelser utifrån en hypotes: om hypotesen stämmer, borde vi se det här. Sedan tar man reda på om förutsägelsen stämmer.',
 'ja': '「förutsägelse」は、これから{起|お}こることについての{主張|しゅちょう}です。{研究|けんきゅう}では、{仮説|かせつ}から「もし{仮説|かせつ}が{正|ただ}しければ、こうなるはずだ」と{予測|よそく}します。そして、その{予測|よそく}が{当|あ}たるかどうかを{調|しら}べます。'})
fix('s.pröva.2', explanation={
 'sv': 'Att pröva betyder här att man tar reda på om något är sant. Inom forskning prövar man en hypotes eller en teori. Man kan också pröva ett nytt sätt att arbeta. Ordet används också i betydelsen försöka: Pröva att göra så här!',
 'ja': 'ここでの「pröva」は、{何|なに}かが{正|ただ}しいかどうかを{調|しら}べることです。{研究|けんきゅう}では{仮説|かせつ}や{理論|りろん}を{検証|けんしょう}します。{新|あたら}しい{仕事|しごと}のやり{方|かた}を{試|ため}すときにも{使|つか}います。「{試|ため}してみる」という{意味|いみ}でも{使|つか}われます：「Pröva att göra så här!（こうやってみて！）」。'})
fix('s.försöksperson.1', explanation={
 'sv': 'Försökspersoner är människor som är med i ett experiment, till exempel för att pröva en ny medicin. De är med frivilligt och får veta vad experimentet handlar om. Ibland får de lite pengar för att vara med.',
 'ja': '「försöksperson」は、{新|あたら}しい{薬|くすり}を{試|ため}すような{実験|じっけん}に{参加|さんか}する{人|ひと}です。{自分|じぶん}の{意思|いし}で{参加|さんか}し、{実験|じっけん}の{内容|ないよう}を{知|し}らされます。{参加|さんか}するとお{金|かね}が{少|すこ}しもらえることもあります。'})
fix('s.kontrollgrupp.1', defSv='En grupp i ett experiment som inte får det som man vill testa, så att man kan jämföra.',
 defJa='{実験|じっけん}で、{試|ため}したいものを{受|う}けず、{比|くら}べるために{使|つか}われるグループ。',
 examples=[{'sv': 'Kontrollgruppen fick ingen medicin.', 'ja': '{対照群|たいしょうぐん}には{薬|くすり}が{与|あた}えられませんでした。'},
           {'sv': 'Forskarna jämförde resultaten med kontrollgruppens.', 'ja': '{研究者|けんきゅうしゃ}たちは{結果|けっか}を{対照群|たいしょうぐん}の{結果|けっか}と{比|くら}べました。'}],
 explanation={
 'sv': 'I många experiment delar man försökspersonerna i två grupper. Den ena gruppen får till exempel en ny medicin. Kontrollgruppen får inget, eller en tablett utan verkan. Om bara den första gruppen blir bättre, kan det bero på medicinen.',
 'ja': '{多|おお}くの{実験|じっけん}では、{被験者|ひけんしゃ}を{二|ふた}つのグループに{分|わ}けます。{一方|いっぽう}はたとえば{新|あたら}しい{薬|くすり}をもらいます。{対照群|たいしょうぐん}は{何|なに}ももらわないか、{効果|こうか}のない{錠剤|じょうざい}をもらいます。{最初|さいしょ}のグループだけがよくなれば、それは{薬|くすり}のおかげかもしれません。'})
fix('s.orsakssamband.1', explanation={
 'sv': 'Ett orsakssamband betyder att en sak händer därför att en annan sak har hänt. Om två saker bara händer samtidigt är det inte säkert att det finns ett orsakssamband. När någon ska betala för en skada måste det också finnas ett orsakssamband: skadan måste bero på det som personen gjorde. Ordet är vanligt i vetenskap och statistik.',
 'ja': '「orsakssamband（{因果関係|いんがかんけい}）」は、あることが{別|べつ}のことが{起|お}きたために{起|お}こるという{関係|かんけい}です。{二|ふた}つのことが{同|おな}じ{時|とき}に{起|お}きただけなら、{因果関係|いんがかんけい}があるとは{限|かぎ}りません。{誰|だれ}かが{損害|そんがい}を{賠償|ばいしょう}するときにも{因果関係|いんがかんけい}が{必要|ひつよう}です。つまり、{損害|そんがい}がその{人|ひと}のしたことによって{生|しょう}じたものでなければなりません。この{言葉|ことば}は{科学|かがく}や{統計|とうけい}でよく{使|つか}います。'})
fix('s.transkribera.1',
 defSv='Skriva ner exakt vad som sägs i en inspelning, till exempel när man har intervjuat någon.',
 defJa='{誰|だれ}かにインタビューしたときなどの{録音|ろくおん}で{話|はな}されていることを、そのまま{書|か}き{出|だ}す。',
 examples=[{'sv': 'Det tar lång tid att transkribera ett samtal.', 'ja': '{会話|かいわ}を{文字|もじ}に{起|お}こすのは{時間|じかん}がかかります。'},
           {'sv': 'Allt som de intervjuade sa transkriberades ord för ord.', 'ja': 'インタビューを{受|う}けた{人|ひと}たちが{言|い}ったことは、すべて{一語一語|いちごいちご}{文字|もじ}に{起|お}こされました。'}],
 frame={'subject': 'Hon', 'complement': 'inspelningen'},
 explanation={
 'sv': 'När forskaren har intervjuat någon brukar hen transkribera inspelningen. Det betyder att man skriver ner varje ord, ibland också pauser och skratt. Ett samtal på en timme kan ta fem timmar att transkribera. I dag kan datorer hjälpa till.',
 'ja': '{誰|だれ}かにインタビューしたあと、{研究者|けんきゅうしゃ}はふつう{録音|ろくおん}を{文字|もじ}に{起|お}こします。すべての{言葉|ことば}を、ときには{間|ま}や{笑|わら}い{声|ごえ}も{書|か}き{出|だ}します。1{時間|じかん}の{会話|かいわ}を{文字|もじ}に{起|お}こすのに5{時間|じかん}かかることもあります。{今|いま}はコンピューターも{手伝|てつだ}ってくれます。'})
reading = ('Musik och minne', [
 'Anders är forskare och intresserad av minnet. Han har ett antagande: lugn musik hjälper oss att komma ihåg. Men ett antagande räcker inte. Han måste pröva det.',
 'Först gör han en förutsägelse: Om antagandet stämmer, kommer de som lyssnar på musik att minnas fler ord. Sedan planerar han ett experiment med sextio försökspersoner. Hälften lyssnar på lugn musik medan de lär sig tjugo ord. De andra är kontrollgrupp och lär sig samma ord utan musik.',
 'Allt annat ska vara lika: tiden, rummet och orden. Musiken ska vara den enda variabel som är olika i de två grupperna. Annars kan Anders inte veta vad som påverkade resultatet.',
 'Resultatet blir inte som Anders trodde. De två grupperna kommer ihåg ungefär lika många ord. Han kan alltså inte visa något orsakssamband mellan musik och minne. – Det är också ett resultat, säger han.',
 'Nu vill Anders förstå mer. Han intervjuar tio av försökspersonerna om hur de brukar plugga. Efteråt transkriberar han intervjuerna och läser dem noga. Kanske hittar han en ny idé att pröva.'],
 [ch('q1', 'detail', 'Vad gör kontrollgruppen i experimentet?', ['Lär sig orden utan musik', 'Lyssnar på musik', 'Intervjuar forskaren', 'Gör ingenting'],
     'De andra är kontrollgrupp och lär sig samma ord utan musik.', '{対照群|たいしょうぐん}は、{音楽|おんがく}なしで{同|おな}じ{単語|たんご}を{覚|おぼ}えます。'),
  ch('q2', 'usage', 'Vilken förutsägelse gör Anders?', ['Att de som lyssnar på musik minns fler ord', 'Att musik är dåligt för minnet', 'Att alla minns lika mycket', 'Att ingen minns orden'],
     'Först gör han en förutsägelse: Om antagandet stämmer, kommer de som lyssnar på musik att minnas fler ord.', '{仮定|かてい}が{正|ただ}しければ、{音楽|おんがく}を{聞|き}く{人|ひと}のほうが{多|おお}くの{単語|たんご}を{覚|おぼ}えているはずだ、と{予測|よそく}します。'),
  tf('q3', 'inference', 'Om grupperna hade fått olika rum, hade Anders inte vetat vad som påverkade resultatet.', True,
     'Annars kan Anders inte veta vad som påverkade resultatet.', '{音楽|おんがく}{以外|いがい}の{条件|じょうけん}も{違|ちが}うと、{何|なに}が{結果|けっか}に{影響|えいきょう}したのかわからなくなります。'),
  tf('q4', 'detail', 'Experimentet visade att musik hjälper minnet.', False,
     'Han kan alltså inte visa något orsakssamband mellan musik och minne.', '{音楽|おんがく}と{記憶|きおく}の{因果関係|いんがかんけい}は{示|しめ}せませんでした。'),
  ch('q5', 'usage', 'Vad gör Anders när han transkriberar intervjuerna?', ['Han skriver ner vad försökspersonerna sa', 'Han ställer nya frågor', 'Han tar bort intervjuerna', 'Han lyssnar på musik'],
     'Efteråt transkriberar han intervjuerna och läser dem noga.', 'インタビューを{文字|もじ}に{起|お}こして、よく{読|よ}みます。')])
conv = ('Ni pratar om hur forskare prövar sina idéer.',
 ['Vilket antagande om att lära sig språk skulle du vilja pröva i ett experiment?', 'Skulle du vilja vara försöksperson? I vilket experiment?',
  'Varför behöver man en kontrollgrupp?', 'Ge ett exempel på två saker som händer samtidigt utan att det finns ett orsakssamband.'])
gk(193, 'experiment-och-intervjuer', 'Experiment och intervjuer', '{実験|じっけん}とインタビュー',
   'Lär dig hur forskare prövar en idé med ett experiment och med intervjuer, och varför ett resultat som inte blir som man trodde också är viktigt.',
   '{研究者|けんきゅうしゃ}が{実験|じっけん}やインタビューでアイデアをどう{確|たし}かめるのか、そして{予想|よそう}と{違|ちが}う{結果|けっか}もなぜ{大切|たいせつ}なのかを{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'forskning', 'metod'])
