import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.klarna-upp.1', explanation={
    'sv': 'Det klarnar upp när molnen försvinner efter regn eller grått väder. Man säger nästan alltid det klarnar upp eller vädret klarnar upp. Uttrycket hör man ofta när någon berättar hur vädret ska bli.',
    'ja': '{雨|あめ}や{曇|くも}りの{後|あと}に{雲|くも}がなくなるとき、「det klarnar upp（{晴|は}れ{上|あ}がる）」と{言|い}います。ほとんどいつも「det klarnar upp」か「vädret klarnar upp」の{形|かたち}です。これからの{天気|てんき}を{話|はな}すときによく{聞|き}く{表現|ひょうげん}です。'})
fix('s.slå-om.1', examples=[
    {'sv': 'På eftermiddagen slog vädret om och det började snöa.', 'ja': '{午後|ごご}に{天気|てんき}が{急変|きゅうへん}して、{雪|ゆき}が{降|ふ}り{始|はじ}めました。'},
    {'sv': 'Uppe i bergen kan vädret slå om snabbt.', 'ja': '{山|やま}の{上|うえ}では、{天気|てんき}がすぐに{急変|きゅうへん}することがあります。'}],
    explanation={
    'sv': 'När vädret slår om blir det plötsligt helt annorlunda, till exempel från sol till regn eller från värme till kyla. Högt uppe på ett berg kan vädret slå om på några minuter, så man måste alltid ha varma kläder med sig.',
    'ja': '「vädret slår om」は、{天気|てんき}が{急|きゅう}にすっかり{変|か}わることです。たとえば{晴|は}れから{雨|あめ}へ、{暖|あたた}かさから{寒|さむ}さへと{変|か}わります。{高|たか}い{山|やま}の{上|うえ}では{数分|すうふん}で{天気|てんき}が{急変|きゅうへん}することがあるので、いつも{暖|あたた}かい{服|ふく}を{持|も}っていく{必要|ひつよう}があります。'})
fix('s.ombytlig.1', examples=[
    {'sv': 'Min chef är så ombytlig: en dag vill hon en sak, nästa dag en annan.', 'ja': '{私|わたし}の{上司|じょうし}はとても{気|き}が{変|か}わりやすく、ある{日|ひ}はこれ、{次|つぎ}の{日|ひ}は{別|べつ}のことを{求|もと}めます。'},
    {'sv': 'Vädret i april är ofta ombytligt.', 'ja': '4{月|がつ}の{天気|てんき}は{変|か}わりやすいことが{多|おお}いです。'}],
    usageNote={
    'sv': 'Ombytlig säger man om något som ändrar sig många gånger, till exempel vädret eller en persons humör. Om något ändras bara en gång, säger man i stället att det ändras eller slår om.',
    'ja': 'ombytlig は、{天気|てんき}や{人|ひと}の{機嫌|きげん}のように、{何度|なんど}も{変|か}わるものについて{言|い}います。{一度|いちど}だけ{変|か}わるときは、「ändras（{変|か}わる）」や「slår om（{急|きゅう}に{変|か}わる）」と{言|い}います。'})
fix('s.gummistövel.1', defSv='En hög sko av gummi som vatten inte kommer igenom.',
    defJa='{水|みず}を{通|とお}さない、ゴムでできた{丈|たけ}の{高|たか}い{靴|くつ}。')
reading = ('Aprilväder', [
 'April i Sverige är en ombytlig månad. På måndagen var det nästan sommarväder, med sol och femton grader. Karin och hennes son Albin åt glass i parken efter förskolan.',
 'Vädret slog om på tisdagen. Det blev ruskväder med regn och blåst, och Karin fick ta fram regnjackan igen. Hennes paraply gick sönder i vinden redan på väg till bussen.',
 'Men Albin tyckte att det var roligt. Han tog på sig sina gröna gummistövlar och hoppade i alla vattenpölar på vägen till förskolan. Han kom fram blöt men glad.',
 'På onsdagen kom en köldknäpp. På morgonen var det minus fem grader, och vattenpölarna hade blivit till is. Albin blev ledsen: nu gick det inte att hoppa i dem.',
 'Men på torsdagen började det klarna upp. Solen kom fram, och det blev varmt igen. – Vad blir det för väder i morgon då? frågade Albin. – Ingen vet, sa Karin och skrattade. Det är ju april.'],
 [ch('q1', 'detail', 'Hur var vädret på måndagen?', ['Nästan sommarväder', 'Ruskväder med regn', 'Minus fem grader', 'Snö och blåst'],
     'På måndagen var det nästan sommarväder, med sol och femton grader.', '{月曜日|げつようび}は{晴|は}れて15{度|ど}あり、ほとんど{夏|なつ}のような{天気|てんき}でした。'),
  tf('q2', 'detail', 'Karins paraply gick sönder i vinden.', True,
     'Hennes paraply gick sönder i vinden redan på väg till bussen.', 'バス{停|てい}へ{行|い}く{途中|とちゅう}で、カリンの{傘|かさ}は{風|かぜ}で{壊|こわ}れてしまいました。'),
  ch('q3', 'usage', 'Vad är en köldknäpp?', ['En kort tid då det blir mycket kallt', 'En dag med mycket regn', 'En dag då det klarnar upp', 'En kall vind från havet'],
     'På morgonen var det minus fem grader, och vattenpölarna hade blivit till is.', '「köldknäpp」は{急|きゅう}にとても{寒|さむ}くなる{短|みじか}い{期間|きかん}です。{水曜日|すいようび}の{朝|あさ}はマイナス5{度|ど}で、{水|みず}たまりが{凍|こお}っていました。'),
  tf('q4', 'inference', 'Albin kunde hoppa i vattenpölarna på onsdagen.', False,
     'Albin blev ledsen: nu gick det inte att hoppa i dem.', '{水|みず}たまりが{凍|こお}ってしまったので、アルビンはもう{跳|は}ねることができませんでした。'),
  ch('q5', 'inference', 'Varför säger Karin att ingen vet hur vädret blir i morgon?', ['Vädret i april ändrar sig ofta', 'Hon har inte läst om vädret', 'Det ska bli en köldknäpp', 'Albin vill inte veta'],
     'April i Sverige är en ombytlig månad.', 'スウェーデンの4{月|がつ}は{天気|てんき}が{変|か}わりやすいので、{明日|あした}どうなるかは{誰|だれ}にもわかりません。')])
conv = ('Ni pratar om väder som ändrar sig och om vad ni har på er när det regnar.',
 ['Vilken månad har ombytligt väder där du bor?', 'Vad gör du en dag med ruskväder?', 'Har du paraply eller regnjacka när det regnar? Varför?', 'Hoppade du i vattenpölar när du var liten?'])
vd(34, 'ombytligt-vader-och-regnklader', 'Ombytligt väder och regnkläder', '{変|か}わりやすい{天気|てんき}と{雨|あめ}の{日|ひ}の{服|ふく}',
   'Lär dig att berätta hur vädret ändrar sig från dag till dag och vad du tar på dig när det regnar eller blir kallt.',
   '{天気|てんき}が{日|ひ}によってどう{変|か}わるかを{話|はな}し、{雨|あめ}の{日|ひ}や{寒|さむ}くなった{日|ひ}に{何|なに}を{着|き}るかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['natur', 'väder'])
