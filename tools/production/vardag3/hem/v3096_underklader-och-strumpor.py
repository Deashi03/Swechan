import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Tvättdag hos Karin och Jonas', [
 'Det är söndag, och Karin och Jonas har tvättdag. Karin har mjukisbyxor på sig, för det blir en lång dag hemma.',
 'Först sorterar de tvätten. Vita trosor, kalsonger och en bh lägger Karin i en hög för sig. Mörka kläder och Jonas svarta strumpbyxor från teatern går i en annan hög. – Strumpbyxorna tvättar jag för hand, säger Karin. De går lätt sönder.',
 'När tvätten är klar ska de hitta strumpor som hör ihop. Det är inte lätt. Till slut ligger fyra udda strumpor kvar på bordet. – Var är de andra? frågar Jonas. – Ingen vet, skrattar Karin. Det händer varje gång.',
 'Jonas hittar också sina knästrumpor från fotbollen. De är fortfarande lite blöta, så han hänger dem på elementet.',
 'På kvällen är det kallt i lägenheten. Karin tar på sig sin pyjamas och ett par tjocka raggsockor som hennes mormor har stickat. – Nu är tvätten klar för den här veckan, säger hon och sätter sig i soffan.'],
 [ch('q1', 'detail', 'Vad tvättar Karin för hand?', ['Strumpbyxorna', 'Pyjamasen', 'Knästrumporna', 'Strumporna'],
     '– Strumpbyxorna tvättar jag för hand, säger Karin.', 'カーリンはタイツを{手|て}で{洗|あら}います。'),
  ch('q2', 'usage', 'Vad är en udda strumpa?', ['En strumpa som inte har någon strumpa att höra ihop med', 'En strumpa med hål', 'En mycket tjock strumpa', 'En strumpa som går upp till knät'],
     'Till slut ligger fyra udda strumpor kvar på bordet.', '「udda strumpa」は、{組|くみ}になる{片方|かたほう}が{見|み}つからない{靴下|くつした}のことです。'),
  tf('q3', 'detail', 'Jonas hänger sina knästrumpor på elementet.', True,
     'De är fortfarande lite blöta, så han hänger dem på elementet.', 'まだ{少|すこ}し{濡|ぬ}れているので、ヨナスはハイソックスを{暖房|だんぼう}にかけます。'),
  tf('q4', 'inference', 'Det är första gången som strumpor försvinner i tvätten.', False,
     'Det händer varje gång.', 'カーリンは「{毎回|まいかい}そうなる」と{言|い}っているので、{初|はじ}めてではありません。'),
  ch('q5', 'inference', 'Varför tar Karin på sig raggsockor på kvällen?', ['Det är kallt i lägenheten.', 'Hon ska spela fotboll.', 'Hon ska gå ut.', 'Hennes andra strumpor är blöta.'],
     'På kvällen är det kallt i lägenheten.', '{夜|よる}は{部屋|へや}が{寒|さむ}いので、{厚|あつ}いウールの{靴下|くつした}をはきます。')])
conv = ('Ni pratar om kläder som man har hemma och om tvätt.',
 ['Vad har du på dig när du är hemma en hel dag?', 'Har du också udda strumpor? Vad gör du med dem?', 'Är det kallt inne på vintern i Japan? Vad har man på fötterna?', 'Hur ofta tvättar du, och hur sorterar du tvätten?'])
v3(96, 'underklader-och-strumpor', 'Underkläder och strumpor', '{下着|したぎ}と{靴下|くつした}',
   'Lär dig prata om underkläder, strumpor och kläder som man har hemma, och berätta hur du sorterar och tar hand om tvätten.',
   '{下着|したぎ}や{靴下|くつした}、{家|いえ}で{着|き}る{服|ふく}について{話|はな}し、{洗濯物|せんたくもの}の{分|わ}け{方|かた}や{手入|てい}れの{仕方|しかた}を{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['vardag', 'kläder', 'tvätt'])
