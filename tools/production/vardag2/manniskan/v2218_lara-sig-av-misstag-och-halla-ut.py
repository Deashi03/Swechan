import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.dra-lärdom-av.1', synonyms=[{'senseId': 's.lärorik.1', 'relation': 'near'}], explanation={'sv': 'Att dra lärdom av något betyder att man tänker på vad som hände och lär sig något så att man gör bättre nästa gång. Man drar lärdom av misstag, olyckor eller saker som inte gick bra. Uttrycket är lite formellt och används ofta på jobbet och i nyheter.',
 'ja': '「dra lärdom av」は、{起|お}きたことについて{考|かんが}え、{次|つぎ}はもっとうまくできるよう{何|なに}かを{学|まな}ぶことです。{失敗|しっぱい}・{事故|じこ}・うまくいかなかったことから{教訓|きょうくん}を{得|え}ます。{少|すこ}しかたい{表現|ひょうげん}で、{職場|しょくば}やニュースでよく{使|つか}われます。'},
 usageNote={'sv': 'Dra lärdom av är det man gör. En lärdom är resultatet, och en erfarenhet är det man har varit med om.',
 'ja': 'dra lärdom av は{自分|じぶん}がすることです。lärdom はその{結果|けっか}、erfarenhet は{経験|けいけん}したことです。'})
LARDOM_SYN = [{'senseId': 's.visdom.1', 'relation': 'related', 'noteSv': 'Visdom är bredare: kunskap om livet som man får under många år.', 'noteJa': 'visdom はもっと{広|ひろ}く、{長|なが}い{年月|ねんげつ}をかけて{得|え}る{人生|じんせい}についての{知恵|ちえ}です。'},
 {'senseId': 's.livsklok.1', 'relation': 'related', 'noteSv': 'Den som har dragit många lärdomar av livet kan kallas livsklok.', 'noteJa': '{人生|じんせい}から{多|おお}くの{教訓|きょうくん}を{得|え}た{人|ひと}は livsklok と{呼|よ}ばれることがあります。'},
 {'senseId': 's.föra-vidare.1', 'relation': 'related', 'noteSv': 'Föra vidare är det man gör när man ger sina lärdomar till andra, till exempel till sina barn.', 'noteJa': 'föra vidare は、{自分|じぶん}の{教訓|きょうくん}を{子|こ}どもなどほかの{人|ひと}に{伝|つた}えることです。'},
 {'senseId': 's.lärorik.1', 'relation': 'near'}]
fix('s.lärdom.1', synonyms=LARDOM_SYN, explanation={'sv': 'En lärdom är det man har lärt sig av en erfarenhet, särskilt en svår eller en som inte gick bra. Man kan fråga sig: ”Vilka lärdomar kan vi dra av det här?” Förr kunde ordet också betyda att man visste mycket, men så används det sällan i dag.',
 'ja': '「lärdom」は、{経験|けいけん}、とくにつらい{経験|けいけん}やうまくいかなかった{経験|けいけん}から{学|まな}んだことです。「このことからどんな{教訓|きょうくん}が{得|え}られるか」と{自問|じもん}することができます。{昔|むかし}は「{学識|がくしき}」という{意味|いみ}もありましたが、{今|いま}はあまり{使|つか}いません。'},
 usageNote={'sv': 'En lärdom är det man har lärt sig, ofta av en erfarenhet som har varit svår. Verbet är dra lärdom av.',
 'ja': 'lärdom は、たいていつらかった erfarenhet（{経験|けいけん}）から{学|まな}んだことです。{動詞|どうし}{表現|ひょうげん}は dra lärdom av です。'})

reading = ('Matchen som gick fel', [
 'Nils är femton år och brinner för fotboll. Han tränar fyra gånger i veckan och är alltid motiverad. Tränaren Anna säger att hans engagemang gör hela laget bättre.',
 'Men i en viktig match gör Nils ett stort misstag. Han ger bollen till fel spelare, och det andra laget gör mål. Laget förlorar. Nils känner sig skyldig, och på vägen hem känner han skam. Han vill inte prata med någon.',
 'Nästa dag ringer Anna. – Alla gör misstag, säger hon. Det viktiga är att man drar lärdom av dem. Vad har du lärt dig? Nils tänker efter. – Att jag ska titta upp innan jag passar, säger han.',
 '– Bra, det är en viktig lärdom, säger Anna. Hon säger också några uppmuntrande ord om hur mycket han har utvecklats i år.',
 'Resten av säsongen är jobbig, men Nils håller ut. Hans mamma tycker att han har fått växa som människa. – Förut blev du arg när något gick fel, säger hon. Nu lär du dig av det.'],
 [ch('q1', 'detail', 'Hur ofta tränar Nils?', ['Fyra gånger i veckan', 'En gång i veckan', 'Varje dag', 'Två gånger i månaden'],
     'Han tränar fyra gånger i veckan och är alltid motiverad.', 'ニルスは{週|しゅう}に4{回|かい}トレーニングをしています。'),
  tf('q2', 'inference', 'Nils tycker att förlusten är hans fel.', True,
     'Nils känner sig skyldig, och på vägen hem känner han skam.', 'ニルスは{負|ま}けたのは{自分|じぶん}のせいだと{感|かん}じ、{恥|は}ずかしく{思|おも}っています。'),
  ch('q3', 'usage', 'Vad menar Anna med att man ska dra lärdom av sina misstag?', ['Man ska lära sig något av dem', 'Man ska glömma dem snabbt', 'Man ska skriva ner dem', 'Man ska skämmas länge'],
     'Det viktiga är att man drar lärdom av dem.', '「dra lärdom av」は、{失敗|しっぱい}から{何|なに}かを{学|まな}ぶという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vilken lärdom drar Nils av matchen?', ['Att han ska titta upp innan han passar', 'Att han ska träna mindre', 'Att han ska byta lag', 'Att han ska sluta spela'],
     '– Att jag ska titta upp innan jag passar, säger han.', 'パスをする{前|まえ}に{顔|かお}を{上|あ}げて{見|み}ることを{学|まな}びました。'),
  tf('q5', 'usage', 'Att Nils håller ut betyder att han slutar spela fotboll.', False,
     'Resten av säsongen är jobbig, men Nils håller ut.', '「hålla ut」は、つらくてもがんばって{続|つづ}けるという{意味|いみ}です。'),
 ])
conv = ('Ni pratar om motivation, misstag och att lära sig av det som går fel.',
 ['Vad brinner du för?', 'Berätta om ett misstag som du drog lärdom av.',
  'Vad säger du till en vän som vill ge upp?', 'När har du vuxit som människa?'])
v2(218, 'lara-sig-av-misstag-och-halla-ut', 'Lära sig av misstag och hålla ut', '{失敗|しっぱい}から{学|まな}び、がんばり{抜|ぬ}く',
   'Lär dig prata om vad som motiverar dig, hur man lär sig av ett misstag och hur man uppmuntrar någon att fortsätta.',
   '{何|なに}がやる{気|き}につながるか、{失敗|しっぱい}からどう{学|まな}ぶか、{続|つづ}けるように{人|ひと}をどう{励|はげ}ますかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['motivation', 'känslor', 'idrott'])
