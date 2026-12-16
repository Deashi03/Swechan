import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att hitta rätt i luften', [
 'Navigation handlar om två frågor: Var är jag nu, och åt vilket håll ska jag åka för att komma fram? Förr använde piloter kompass, kartor och sådant de kunde se på marken. I dag får flygplanen sin position från satelliter, men frågorna är fortfarande samma.',
 'Arbetet börjar före starten. Piloten lämnar in en färdplan, där det står varifrån och vart planet ska, vilken flygrutt det ska följa, på vilken höjd det ska flyga och när det beräknas landa. En flygrutt är alltså vägen genom luften, och kursen är den riktning som planet åker i just nu. Kursen anges i grader: 90 grader är öster och 180 grader är söder.',
 'I cockpiten har piloten två viktiga reglage. Med styrspaken styr hon vart planet ska: drar hon den bakåt pekar nosen uppåt. Med gasreglaget bestämmer hon hur mycket kraft motorn ska ge. Farten läser hon av i knop, inte i kilometer i timmen. En knop är ungefär 1,85 kilometer i timmen. Bränslemätaren visar hur mycket bränsle som finns kvar, och den måste hon hålla koll på under hela resan.',
 'I moln eller mörker kan piloten inte se marken eller horisonten. Då flyger hon efter mätarna, och det kallas instrumentflygning. Det kräver ett särskilt certifikat, eftersom kroppen kan lura en. Man kan tro att planet flyger rakt fast det lutar.',
 'Den viktigaste mätaren i molnen är den konstgjorda horisonten. Den visar en linje mellan himlen, som är blå, och marken, som är brun. Lutar planet, lutar linjen också. Så vet piloten hur planet ligger i luften, även när hon inte ser något utanför fönstret.'],
 [ch('q1', 'detail', 'Vad står det i en färdplan, enligt texten?', ['Flygrutt, flyghöjd och tider', 'Namnen på alla passagerare', 'Priset på biljetterna', 'Vad det blir för mat'],
     'Piloten lämnar in en färdplan, där det står varifrån och vart planet ska, vilken flygrutt det ska följa, på vilken höjd det ska flyga och när det beräknas landa.', '{飛行計画|ひこうけいかく}には、ルート、{高度|こうど}、{時刻|じこく}などが{書|か}いてあります。'),
  ch('q2', 'usage', 'Vilken kurs har ett plan som flyger mot söder?', ['180 grader', '90 grader', '0 grader', '270 grader'],
     'Kursen anges i grader: 90 grader är öster och 180 grader är söder.', '{針路|しんろ}は{度|ど}で{表|あらわ}し、180{度|ど}は{南|みなみ}です。'),
  tf('q3', 'detail', 'Piloten bestämmer motorns kraft med styrspaken.', False,
     'Med gasreglaget bestämmer hon hur mycket kraft motorn ska ge.', 'エンジンの{力|ちから}を{決|き}めるのは{操縦桿|そうじゅうかん}ではなく、スロットルレバーです。'),
  tf('q4', 'inference', 'Vid instrumentflygning kan piloten inte lita på vad kroppen känner.', True,
     'Det kräver ett särskilt certifikat, eftersom kroppen kan lura en.', '{体|からだ}の{感覚|かんかく}はだまされることがあるので、{計器|けいき}だけを{頼|たよ}りにします。'),
  ch('q5', 'inference', 'Vad visar det att linjen i den konstgjorda horisonten lutar?', ['Att planet lutar', 'Att bränslet tar slut', 'Att planet flyger fort', 'Att planet har bytt flygrutt'],
     'Lutar planet, lutar linjen också.', '{人工水平儀|じんこうすいへいぎ}の{線|せん}が{傾|かたむ}いているのは、{飛行機|ひこうき}が{傾|かたむ}いているということです。')])
conv = ('Ni pratar om hur man hittar rätt, i luften och på marken.',
 ['Hur hittar du vägen i en stad som du inte känner?', 'Har du någon gång gått vilse? Vad gjorde du då?',
  'Skulle du kunna flyga ett plan efter bara mätarna? Varför eller varför inte?', 'Vad tror du att piloter gjorde innan det fanns satelliter?'])
fd(315, 'navigationssystem', 'Navigationssystem', '{航法|こうほう}システム',
   'Lär dig förklara hur en pilot planerar en flygning, styr planet och hittar rätt även när hon inte ser marken.',
   'パイロットがどのように{飛行|ひこう}を{計画|けいかく}し、{飛行機|ひこうき}を{操縦|そうじゅう}し、{地面|じめん}が{見|み}えないときにも{正|ただ}しい{方向|ほうこう}を{見|み}つけるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['flyg', 'teknik', 'navigation'])
