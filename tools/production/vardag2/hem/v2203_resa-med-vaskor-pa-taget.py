import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Till Malmö med tåg', [
 'Anders och Eva ska åka tåg från Stockholm till Malmö och sedan vara en vecka i Skåne. De har mycket packning: två rullväskor, två ryggsäckar och Anders cykel.',
 'Innan de åker sätter Eva en adresslapp på varje väska. – Om vi tappar bort en väska vet man vems den är, säger hon.',
 'På perrongen släpar Anders den största väskan efter sig. Den har hjul, men ett av dem är trasigt. Cykeln tar han till vagnen där det finns cykelplatser. Han måste ha bokat en plats för cykeln i förväg.',
 'I vagnen måste Eva lyfta upp ryggsäckarna på bagagehyllan. De är tunga, men det går. Rullväskorna är för stora för hyllan, så de ställer dem i bagageutrymmet vid dörren.',
 'Resan tar mer än fyra timmar. De läser, äter och tittar ut på skogar och sjöar.',
 'I Malmö hjälper en man Eva att lyfta ner ryggsäckarna. – Tack! säger hon. Sedan tar de allt bagage och cykeln ut från stationen. Nu börjar semestern.',
 ], [
  ch('q1', 'detail', 'Varför sätter Eva adresslappar på väskorna?', ['Så att man vet vems väskan är', 'För att det är fint', 'För att tåget kräver det', 'För att hitta rätt vagn'],
     'Om vi tappar bort en väska vet man vems den är, säger hon.', 'かばんをなくしても、{誰|だれ}のものか{分|わ}かるようにするためです。'),
  ch('q2', 'inference', 'Varför släpar Anders väskan?', ['Ett av hjulen är trasigt.', 'Den är för liten.', 'Han har ont i ryggen.', 'Eva vill det.'],
     'Den har hjul, men ett av dem är trasigt.', '{車輪|しゃりん}の{一|ひと}つが{壊|こわ}れているので、{重|おも}いかばんを{引|ひ}きずっています。'),
  ch('q3', 'detail', 'Var ställer de rullväskorna?', ['I bagageutrymmet', 'På bagagehyllan', 'Under stolarna', 'Vid cykelplatsen'],
     'Rullväskorna är för stora för hyllan, så de ställer dem i bagageutrymmet vid dörren.', 'キャリーケースは{棚|たな}には{大|おお}きすぎるので、ドアのそばの{荷物|にもつ}{置|お}き{場|ば}に{置|お}きます。'),
  tf('q4', 'usage', 'Anders kan ta med cykeln på tåget utan att boka.', False,
     'Han måste ha bokat en plats för cykeln i förväg.', '{自転車|じてんしゃ}を{持|も}ち{込|こ}むには、{前|まえ}もって{予約|よやく}しておく{必要|ひつよう}があります。'),
  tf('q5', 'detail', 'En man hjälper Eva i Malmö.', True,
     'I Malmö hjälper en man Eva att lyfta ner ryggsäckarna.', 'マルメで、{男|おとこ}の{人|ひと}がエヴァのリュックを{下|お}ろすのを{手伝|てつだ}います。'),
 ])
conv = ('Du ska åka långt med tåg och har mycket bagage.',
 ['Hur mycket packning brukar du ha när du reser?', 'Reser du hellre med rullväska eller ryggsäck?', 'Har du tagit med en cykel på ett tåg?', 'Hur gör man med stora väskor på tåget i Japan?'])
v2(203, 'resa-med-vaskor-pa-taget', 'Resa med väskor på tåget', '{荷物|にもつ}を{持|も}って{列車|れっしゃ}で{旅|たび}する',
   'Lär dig prata om ditt bagage, hitta rätt plats för väskor och cykel på tåget och be om hjälp att lyfta.',
   '{荷物|にもつ}について{話|はな}し、{列車|れっしゃ}でかばんや{自転車|じてんしゃ}を{置|お}く{場所|ばしょ}を{見|み}つけ、{持|も}ち{上|あ}げるのを{手伝|てつだ}ってもらえるようになります。',
   'A2', reading, conv, tags=['resor', 'tåg', 'bagage'])
