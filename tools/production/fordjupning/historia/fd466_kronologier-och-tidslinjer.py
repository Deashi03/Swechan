import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att ordna tiden', [
 'Det första man gör när man forskar i historia är ofta att ordna händelserna i tid. En kronologi är den ordning som saker har hänt i. Den låter enkel, men den är viktig: om vi inte vet vad som föregick en händelse, kan vi inte förklara varför den hände.',
 'För att kunna tala om långa tider delar man in historien i perioder. Det kallas periodisering. I Sverige talar man om forntiden, den tid innan människor skrev, och sedan om medeltiden, den nya tiden och till sist nutiden, den tid vi lever i nu. Men gränserna är inte naturliga. Det är människor som har bestämt dem, och ofta långt efteråt.',
 'Man kan också dela in tiden på andra sätt. Förr räknade man ofta efter en kungs regeringstid, alltså den tid som en kung eller drottning styrde landet. I Japan gör man fortfarande något liknande: varje kejsare har ett eget namn på sin tid, och man räknar åren från början av den.',
 'En del perioder kallas brytningstider. Då håller det gamla på att försvinna, och något nytt börjar. Åren runt sekelskiftet 1900 var en sådan tid i Sverige. Människor flyttade från landet till städerna, nya fabriker byggdes, och många reste till Amerika.',
 'När man frågar äldre människor om deras liv måste man tänka på tiden också. Förr spelade man in intervjuerna med en bandspelare, i dag oftast med en telefon. Men den som berättar vet redan hur det gick. Därför kan en del av berättelsen vara en efterhandskonstruktion, en förklaring som man har hittat på senare. Det betyder inte att berättaren ljuger, men forskaren måste jämföra med andra källor.'],
 [ch('q1', 'inference', 'Varför är kronologin viktig, enligt texten?', ['Man måste veta vad som hände före för att förklara en händelse', 'Den gör historien kortare', 'Den visar vem som hade rätt', 'Den behövs bara i skolan'],
     'Den låter enkel, men den är viktig: om vi inte vet vad som föregick en händelse, kan vi inte förklara varför den hände.', 'ある{出来事|できごと}の{前|まえ}に{何|なに}が{起|お}きたかを{知|し}らなければ、なぜそれが{起|お}きたかを{説明|せつめい}できないからです。'),
  tf('q2', 'detail', 'Gränserna mellan perioderna i historien är naturliga.', False,
     'Men gränserna är inte naturliga.', 'しかし、{時代|じだい}の{境目|さかいめ}は{自然|しぜん}にあるものではありません。'),
  ch('q3', 'usage', 'Vad är en regeringstid?', ['Den tid som en kung eller drottning styr', 'Ett möte i regeringen', 'Tiden innan människor skrev', 'En lista över händelser'],
     'Förr räknade man ofta efter en kungs regeringstid, alltså den tid som en kung eller drottning styrde landet.', '{昔|むかし}は、{王|おう}や{女王|じょおう}が{国|くに}を{治|おさ}めた{期間|きかん}、つまり{治世|ちせい}で{年|とし}を{数|かぞ}えることがよくありました。'),
  ch('q4', 'detail', 'Vad hände i Sverige runt sekelskiftet 1900?', ['Människor flyttade till städerna', 'Människor började skriva', 'Kungen slutade styra', 'Alla fabriker stängdes'],
     'Människor flyttade från landet till städerna, nya fabriker byggdes, och många reste till Amerika.', '{人々|ひとびと}は{田舎|いなか}から{都市|とし}へ{移|うつ}り、{新|あたら}しい{工場|こうじょう}が{建|た}てられ、{多|おお}くの{人|ひと}がアメリカへ{渡|わた}りました。'),
  tf('q5', 'inference', 'En efterhandskonstruktion betyder att berättaren ljuger.', False,
     'Det betyder inte att berättaren ljuger, men forskaren måste jämföra med andra källor.', 'それは{語|かた}り{手|て}がうそをついているという{意味|いみ}ではありませんが、{研究者|けんきゅうしゃ}はほかの{史料|しりょう}と{比|くら}べなければなりません。')])
conv = ('Ni pratar om hur man delar in tiden i historien.',
 ['Vilken period i historien tycker du är mest intressant? Varför?', 'Vad tycker du om att räkna åren efter kejsarens tid, som i Japan?',
  'Lever vi i en brytningstid i dag? Varför eller varför inte?', 'Har du någon gång berättat om något i ditt liv på ett nytt sätt efteråt?'])
fd(466, 'kronologier-och-tidslinjer', 'Kronologier och tidslinjer', '{年代順|ねんだいじゅん}と{年表|ねんぴょう}',
   'Lär dig förklara hur historiker ordnar händelser i tid och delar in historien i perioder. Du kan också beskriva varför man måste vara försiktig när människor berättar om sitt liv i efterhand.',
   '{歴史家|れきしか}が{出来事|できごと}をどのように{時間|じかん}の{順|じゅん}に{並|なら}べ、{歴史|れきし}を{時代|じだい}に{分|わ}けるかを{説明|せつめい}できるようになります。また、{人|ひと}が{後|あと}から{自分|じぶん}の{人生|じんせい}を{語|かた}るときに{注意|ちゅうい}が{必要|ひつよう}な{理由|りゆう}も{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'metod', 'tid'])
