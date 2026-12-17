import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Att snorkla i Okinawa', [
 'Karin och Kenji semestrar på en liten ö i Okinawa i södra Japan. Runt ön finns stora korallrev, och första dagen åker de ut med en båt för att snorkla.',
 'Under vattnet är det fullt av liv. Guiden visar en korall på nära håll. – Varje korall består av tusentals små djur som heter polyper, säger hon. En blå papegojfisk äter alger från korallerna, och på botten ligger sjöstjärnor och sjöborrar. – Rör inte sjöborrarna, de sticks! säger guiden.',
 'Plötsligt glider en stor mantarocka förbi under dem. Den är flera meter bred, men den är inte farlig. Karin blir så glad att hon nästan glömmer att andas.',
 'Men en del av korallreven är vita. – Det är korallblekning, förklarar guiden. När havet blir för varmt förlorar korallerna de små alger som lever i dem, och då blir de vita.',
 'På kvällen metar de från hamnen. Kenji tittar på flötet, men han får inget napp. En gammal fiskare säger att det finns mindre fisk nu än förr. Karin berättar att fiskebestånden har minskat i Östersjön också. – I EU bestämmer man varje år en fiskekvot för många arter, alltså hur mycket fisk varje land får fånga, säger hon.'],
 [ch('q1', 'detail', 'Var semestrar Karin och Kenji?', ['På en ö i södra Japan', 'I Australien', 'På Gotland', 'I Tokyo'],
     'Karin och Kenji semestrar på en liten ö i Okinawa i södra Japan.', 'カリンとケンジは、{日本|にほん}の{南|みなみ}にある{沖縄|おきなわ}の{小|ちい}さな{島|しま}で{休暇|きゅうか}を{過|す}ごしています。'),
  ch('q2', 'usage', 'Varför säger guiden att man inte ska röra sjöborrarna?', ['De sticks', 'De är sällsynta', 'De är giftiga att äta', 'De simmar bort'],
     '– Rör inte sjöborrarna, de sticks! säger guiden.', 'ウニはとげで{刺|さ}すので、{触|さわ}ってはいけません。'),
  tf('q3', 'detail', 'Mantarockan är farlig för människor.', False,
     'Den är flera meter bred, men den är inte farlig.', 'マンタは{幅|はば}が{何|なん}メートルもありますが、{危険|きけん}ではありません。'),
  ch('q4', 'inference', 'Varför är en del av korallreven vita?', ['Havet har varit för varmt', 'Det ligger mycket sand där', 'Korallerna är unga', 'Papegojfiskarna har ätit dem'],
     'När havet blir för varmt förlorar korallerna de små alger som lever i dem, och då blir de vita.', '{海|うみ}が{温|あたた}かくなりすぎると、サンゴは{中|なか}にすむ{小|ちい}さな{藻|も}を{失|うしな}って{白|しろ}くなります。'),
  tf('q5', 'detail', 'Kenji får napp när de metar från hamnen.', False,
     'Kenji tittar på flötet, men han får inget napp.', 'ケンジは{浮|う}きを{見|み}ていますが、{当|あ}たりはありません。')])
conv = ('Ni pratar om korallrev, om att snorkla och om hur man kan skydda haven.',
 ['Har du snorklat eller dykt någon gång? Var?', 'Vilket djur på ett korallrev skulle du helst vilja se?',
  'Varför tror du att det finns mindre fisk i haven nu än förr?', 'Vad kan vi göra för att skydda korallreven?'])
v4(121, 'liv-i-korallrev', 'Korallrev och fiske', 'サンゴ{礁|しょう}と{漁業|ぎょぎょう}',
   'Lär dig berätta om livet på ett korallrev och om varför både korallrev och fisk i haven behöver skyddas.',
   'サンゴ{礁|しょう}にすむ{生|い}き{物|もの}について{話|はな}し、サンゴ{礁|しょう}も{海|うみ}の{魚|さかな}もなぜ{守|まも}る{必要|ひつよう}があるのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'djur', 'fiskar', 'hav'],
   factSources=[('Runt Ishigaki i Okinawa finns stora korallrev (bland annat Sekisei-lagunen), och mantarockor kan ofta ses där.', 'Japans miljöministerium (Iriomote-Ishigaki nationalpark); Okinawa Convention & Visitors Bureau', 'aldrig'),
                ('Korallblekning uppstår när korallerna stöter ut sina alger vid för höga vattentemperaturer.', 'NOAA Ocean Service, ”What is coral bleaching?”', 'aldrig'),
                ('Inom EU fastställs varje år fångstkvoter (TAC) för många fiskarter, som fördelas mellan medlemsländerna; torskbestånden i Östersjön har minskat kraftigt.', 'Europeiska kommissionen, fiskemöjligheter; Havs- och vattenmyndigheten', 'årligen')])
