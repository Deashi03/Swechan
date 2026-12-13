import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.formell.1', explanation={
 'sv': 'Formellt språk har ofta längre ord och hela meningar, som ”Vi ber er att svara så snart som möjligt” i stället för ”Svara snabbt!”. Motsatsen är vardagligt språk, som man använder med vänner.',
 'ja': '{改|あらた}まった{言葉|ことば}づかいでは、「Svara snabbt!（{早|はや}く{返事|へんじ}してね）」ではなく「Vi ber er att svara så snart som möjligt（できるだけ{早|はや}くご{返答|へんとう}ください）」のように、{長|なが}めの{言葉|ことば}や{完全|かんぜん}な{文|ぶん}をよく{使|つか}います。{反対|はんたい}は、{友達|ともだち}と{話|はな}すときのくだけた{言葉|ことば}づかいです。'})
reading = ('Du eller ni?', [
 'Kenji har flyttat till Sverige för att studera. På japanska märks det tydligt i verbformerna om man talar formellt eller informellt. På svenska fungerar det på ett annat sätt. Där märks registret mer i valet av ord och i tonen.',
 'Det första som Kenji lägger märke till är tilltalet. I Sverige duar man nästan alla, även lärare, chefer och läkare. Man använder förnamnet. Det kändes konstigt i början, men Kenji tänker: man får ta seden dit man kommer.',
 'En gång niade Kenji en äldre kvinna i en butik för att vara artig. Hon skrattade och sa: – Du kan säga du till mig! För många svenskar kan ni låta kallt.',
 'Men formellt språk finns också på svenska. Ett brev till en myndighet ska vara formellt, och ett mejl till en vän kan vara informellt. Vid en högtidlig middag håller man ofta ett ganska formellt tal, även om man duar alla vid bordet.',
 'Efter ett år åker Kenji hem till Japan på sommaren. Det är skönt att prata japanska igen och äta mammas mat. – Borta bra men hemma bäst, säger han på svenska, och hela familjen skrattar.'],
 [ch('q1', 'detail', 'Var märks registret mest på svenska, enligt texten?', ['I valet av ord och i tonen', 'I verbformerna', 'I bokstäverna', 'I hur långa orden är'],
     'Där märks registret mer i valet av ord och i tonen.', 'スウェーデン{語|ご}では、{言葉|ことば}づかいの{違|ちが}いは{主|おも}に{言葉|ことば}の{選|えら}び{方|かた}と{口調|くちょう}に{表|あらわ}れます。'),
  ch('q2', 'usage', 'Vad gör man när man duar någon?', ['Säger du till personen', 'Säger ni till personen', 'Skriver ett formellt brev', 'Använder efternamnet'],
     'I Sverige duar man nästan alla, även lärare, chefer och läkare.', 'スウェーデンでは、ほとんど{誰|だれ}にでも「du」で{話|はな}します。'),
  tf('q3', 'inference', 'Kvinnan i butiken ville att Kenji skulle nia henne.', False,
     '– Du kan säga du till mig!', '{女性|じょせい}は「du」で{話|はな}してほしいと{言|い}いました。'),
  tf('q4', 'detail', 'Ett brev till en myndighet ska vara formellt.', True,
     'Ett brev till en myndighet ska vara formellt, och ett mejl till en vän kan vara informellt.', '{役所|やくしょ}への{手紙|てがみ}は{改|あらた}まった{書|か}き{方|かた}にし、{友|とも}だちへのメールはくだけた{書|か}き{方|かた}でかまいません。'),
  ch('q5', 'usage', 'Varför säger Kenji ”Borta bra men hemma bäst”?', ['Han är glad att vara hemma igen', 'Han vill flytta till Sverige för alltid', 'Han tycker inte om att resa', 'Han har glömt japanska'],
     'Det är skönt att prata japanska igen och äta mammas mat.', 'また{日本語|にほんご}を{話|はな}し、お{母|かあ}さんの{料理|りょうり}を{食|た}べられるのがうれしいからです。')])
conv = ('Ni pratar om hur man talar till andra på svenska och japanska.',
 ['Hur kändes det första gången du duade en lärare eller en chef?', 'När använder du ett formellt register på japanska?',
  'Finns det situationer i Sverige där man fortfarande niar?', 'Håller du med om att man ska ta seden dit man kommer? Ge ett exempel.'])
gk(224, 'sprakliga-register', 'Språkliga register', '{言葉|ことば}づかいの{使|つか}い{分|わ}け',
   'Lär dig hur svenskar anpassar sitt sätt att tala och skriva efter situationen, och hur det skiljer sig från japanska.',
   'スウェーデン{人|じん}が{場面|ばめん}に{合|あ}わせて{話|はな}し{方|かた}や{書|か}き{方|かた}をどう{変|か}えるのか、そしてそれが{日本語|にほんご}とどう{違|ちが}うのかを{学|まな}びます。',
   'B1', reading, conv, tags=['språk', 'kommunikation'])
