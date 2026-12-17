import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('En kväll med syntar', [
 'Albin och hans kollega Saki går på en kurs i elektronisk musik på kulturhuset. Läraren, Ida, har ställt fram en synt, ett keyboard, en trummaskin och en dator på bordet. Överallt ligger sladdar.',
 'Först kopplar de in synten i högtalarna. Ida vrider på en ratt, och ljudet ändras från en mjuk flöjt till ett djupt och mörkt ljud. – Med en synt kan man skapa nästan vilket ljud som helst, säger hon. Sedan sätter Albin på trummaskinen. Den spelar samma rytm om och om igen.',
 'Ida visar också en effektpedal till en elgitarr. När hon trampar på den får ljudet mycket distorsion, och med en annan pedal blir det eko.',
 'Sedan tar hon fram en theremin. Den spelar man utan att röra vid den – man rör bara händerna i luften. – Thereminen är ett av de äldsta elektroniska instrumenten, säger Ida.',
 'Till sist ska Saki sjunga en låt, och Albin ska kompa henne på keyboardet. Men två toner skär sig i ett ackord, och det låter fel. Ida tittar i noterna. – Här står det ett kryss, så tonen ska vara lite högre, säger hon. Albin spelar igen, och nu låter det fint.',
 ],
 [
  ch('q1', 'detail', 'Vad gör Ida för att ändra ljudet på synten?', ['Hon vrider på en ratt', 'Hon trampar på en pedal', 'Hon byter högtalare', 'Hon sätter på trummaskinen'],
     'Ida vrider på en ratt, och ljudet ändras från en mjuk flöjt till ett djupt och mörkt ljud.', 'つまみを{回|まわ}して{音|おと}を{変|か}えます。', correct=2),
  ch('q2', 'usage', 'Vad gör Albin när han kompar Saki?', ['Han spelar ackord till hennes sång', 'Han sjunger melodin själv', 'Han lyssnar och klappar', 'Han trampar på en pedal'],
     'Till sist ska Saki sjunga en låt, och Albin ska kompa henne på keyboardet.', 'サキが{歌|うた}い、アルビンはキーボードでコードを{弾|ひ}いて{伴奏|ばんそう}します。', correct=1),
  ch('q3', 'inference', 'Varför låter det fel i ackordet först?', ['Albin spelar en ton som är för låg', 'Saki sjunger för högt', 'Högtalaren är trasig', 'Thereminen stör'],
     '– Här står det ett kryss, så tonen ska vara lite högre, säger hon.', 'シャープがあるので、その{音|おと}は{少|すこ}し{高|たか}く{弾|ひ}くべきでした。アルビンは{低|ひく}すぎる{音|おと}を{弾|ひ}いていたのです。', correct=3),
  tf('q4', 'detail', 'Man måste röra vid thereminen när man spelar på den.', False,
     'Den spelar man utan att röra vid den – man rör bara händerna i luften.', 'テルミンは{触|さわ}らずに{演奏|えんそう}します。'),
  tf('q5', 'detail', 'När Ida trampar på effektpedalen får ljudet distorsion.', True,
     'När hon trampar på den får ljudet mycket distorsion, och med en annan pedal blir det eko.', 'エフェクターを{踏|ふ}むと{音|おと}がひずみます。'),
 ])
conv = ('Ni pratar om elektroniska instrument och om att göra musik med dator.',
 ['Har du provat att spela på en synt eller ett keyboard?', 'Har du kompat någon som sjunger, eller sjungit när någon annan kompat?', 'Tycker du att elektroniska instrument är riktiga instrument?', 'Vilket ljud skulle du vilja skapa med en synt?'])
v4(149, 'elektroniska-instrument', 'Elektroniska instrument', '{電子楽器|でんしがっき}',
   'Lär dig prata om syntar och andra elektroniska instrument: vad apparaterna gör, hur man ändrar ljudet med rattar och pedaler, och vad man säger när en ton låter fel.',
   'シンセサイザーなどの{電子楽器|でんしがっき}について{話|はな}せるようになります。{機器|きき}の{働|はたら}き、つまみやペダルでの{音|おと}の{変|か}え{方|かた}、そして{音|おと}がおかしく{聞|き}こえるときの{言|い}い{方|かた}を{学|まな}びます。',
   'B2', reading, conv, tags=['musik', 'instrument', 'teknik'], factSources=[('Thereminen uppfanns omkring år 1920 och är ett av de äldsta elektroniska instrumenten.', 'Nationalencyklopedin, theremin', 'aldrig')])
