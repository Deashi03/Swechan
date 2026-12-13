import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ordning i hallen', [
 'I Sofias och Anders hall är det alltid fullt av jackor, mössor och skor. Lägenheten är fin, men den har dålig förvaring. På lördag bestämmer de sig för att göra något åt det.',
 'De köper en klädhängare och ställer den vid dörren. Där hänger de jackorna. De fina kläderna hänger de på galgar i garderoben.',
 'På väggen sätter Anders upp fem krokar och en vägghylla. På kroken längst till vänster hänger de nycklarna. Mössor och vantar lägger de i en stor korg på hyllan.',
 'I sovrummet står en gammal byrå med fyra lådor. Den flyttar de ut i hallen. I lådorna lägger de sådant som de inte använder varje dag. Ovanför byrån sätter de upp en spegel.',
 'Bokhyllan i hallen flyttar de till vardagsrummet. Nu ser hallen mycket större ut. – Var är mina nycklar? frågar Anders. – På kroken, så klart! säger Sofia och skrattar.'],
 [ch('q1', 'detail', 'Vad är problemet i hallen?', ['Det finns för lite förvaring.', 'Den är för mörk.', 'Dörren går inte att stänga.', 'Den är för kall.'],
     'Lägenheten är fin, men den har dålig förvaring.', 'アパートはすてきですが、{収納|しゅうのう}が{少|すく}ないです。'),
  ch('q2', 'detail', 'Var lägger de mössor och vantar?', ['I en korg på hyllan', 'I byrån', 'På galgar', 'I bokhyllan'],
     'Mössor och vantar lägger de i en stor korg på hyllan.', '{帽子|ぼうし}と{手袋|てぶくろ}は、{棚|たな}の{上|うえ}の{大|おお}きなかごに{入|い}れます。'),
  ch('q3', 'usage', 'Vad hänger man på en galge?', ['Kläder', 'Böcker', 'Nycklar', 'Skor'],
     'De fina kläderna hänger de på galgar i garderoben.', 'ハンガーには{服|ふく}をかけます。{二人|ふたり}はいい{服|ふく}をクローゼットのハンガーにかけます。'),
  tf('q4', 'detail', 'Bokhyllan står kvar i hallen.', False,
     'Bokhyllan i hallen flyttar de till vardagsrummet.', '{本棚|ほんだな}はリビングに{移|うつ}します。'),
  tf('q5', 'inference', 'Nu är det lättare att hitta nycklarna.', True,
     '– På kroken, så klart! säger Sofia och skrattar.', '{鍵|かぎ}にはフックという{決|き}まった{場所|ばしょ}があるので、すぐに{見|み}つかります。')])
conv = ('Ni pratar om förvaring hemma: var ni har kläder, skor, böcker och andra saker.',
 ['Har du bra förvaring hemma? Vad saknar du?', 'Var hänger du din jacka när du kommer hem?',
  'Hur ser en vanlig hall ut i Japan? Är det annorlunda i Sverige?', 'Vad har du i din bokhylla?'])
vd(109, 'hyllor-och-krokar-i-hallen', 'Hyllor och krokar i hallen', '{玄関|げんかん}の{棚|たな}とフック',
   'Lär dig prata om förvaring hemma och säga var kläder, nycklar och andra saker ska hänga, stå eller ligga.',
   '{家|いえ}の{収納|しゅうのう}について{話|はな}し、{服|ふく}や{鍵|かぎ}などをどこにかけるか、{置|お}くか、しまうかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['hem', 'möbler', 'förvaring'])
