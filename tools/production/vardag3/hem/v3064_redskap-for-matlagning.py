import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Lådan med redskap', [
 'Aiko och Erik har köpt ett nytt köksbord, och Aiko packar upp alla redskap till köket. Det finns många saker som hon inte vet vad de heter på svenska. Erik förklarar.',
 '– Det här är ett durkslag. Där häller man pastan, så att vattnet rinner bort. Aiko visar ett rivjärn. – Det har vi i Japan också, för ingefära.',
 'Sedan hittar hon en osthyvel. – Den finns i nästan alla svenska hem, säger Erik. Man skär tunna skivor ost till frukost. Bredvid ligger en potatisskalare.',
 '– Och den här mjuka saken? – Det är en slickepott. Den tar ut det sista ur skålen. Aiko skrattar. – Vilket roligt ord!',
 'Aiko har med sig en mortel från Japan, för sesam. Erik har en vitlökspress och grillspett till sommaren. Ugnsformarna ställer de i skåpet under spisen.',
 'När de ska äta middag vid det nya bordet står det inte stilla. Ett bordsben är lite kortare än de andra. Erik lägger en bit papper under det.'],
 [ch('q1', 'detail', 'Vad häller man pastan i?', ['Ett durkslag', 'En mortel', 'En ugnsform', 'Ett rivjärn'],
     'Där häller man pastan, så att vattnet rinner bort.', 'エリックによると、パスタはざるにあけて{水|みず}を{切|き}ります。'),
  ch('q2', 'detail', 'Vad har Aiko använt ett rivjärn till i Japan?', ['Ingefära', 'Ost', 'Bröd', 'Potatis'],
     '– Det har vi i Japan också, för ingefära.', '{日本|にほん}では、おろし{金|がね}でしょうがをすりおろします。'),
  tf('q3', 'detail', 'En osthyvel är ovanlig i Sverige.', False,
     '– Den finns i nästan alla svenska hem, säger Erik.', 'チーズスライサーは、スウェーデンではほとんどどの{家|いえ}にもあります。'),
  ch('q4', 'usage', 'Vad gör man med en slickepott?', ['Man tar ut det sista ur skålen.', 'Man skär bröd.', 'Man river ost.', 'Man krossar kryddor.'],
     'Den tar ut det sista ur skålen.', 'ゴムべらは、ボウルから{最後|さいご}まで{取|と}り{出|だ}すために{使|つか}います。'),
  tf('q5', 'inference', 'Det nya bordet står inte stilla för att ett ben är för kort.', True,
     'Ett bordsben är lite kortare än de andra.', 'テーブルの{脚|あし}が1{本|ぽん}だけ{短|みじか}いので、テーブルががたがたします。')])
conv = ('Ni pratar om köksredskap: vilka du använder mest, svenska redskap som osthyvel, och japanska redskap som är ovanliga i Sverige.',
 ['Vilket köksredskap använder du mest?', 'Vilka japanska köksredskap finns inte i ett svenskt kök?', 'Vad tycker du om osthyveln?', 'Vilket redskap skulle du ta med dig om du flyttade utomlands?'])
v3(64, 'redskap-for-matlagning', 'Redskap för matlagning', '{調理器具|ちょうりきぐ}',
   'Lär dig vad de vanligaste redskapen i ett svenskt kök heter och vad man gör med dem när man lagar mat, bakar och grillar.',
   'スウェーデンの{台所|だいどころ}でよく{使|つか}う{道具|どうぐ}の{名前|なまえ}と、{料理|りょうり}をしたり、お{菓子|かし}を{焼|や}いたり、バーベキューをしたりするときの{使|つか}い{方|かた}を{学|まな}びます。',
   'B1', reading, conv, tags=['hemmet', 'mat'],
   factSources=[{'text': 'Osthyveln uppfanns av norrmannen Thor Bjørklund, som fick patent på den 1925.', 'source': 'Nationalencyklopedin och Store norske leksikon, uppslaget ”osthyvel”/”ostehøvel”', 'checked': '2026-11-26', 'recheck': 'aldrig'}])
