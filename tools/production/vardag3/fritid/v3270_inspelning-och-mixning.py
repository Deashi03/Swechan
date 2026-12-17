import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.pålägg.3', explanation={
    'sv': 'I en studio spelar man sällan in allt på en gång. Först spelar man in grunden, till exempel trummor och bas, och sedan gör man pålägg: sång, piano eller en andra stämma, en sak i taget och på ett eget spår.',
    'ja': 'スタジオでは、{全部|ぜんぶ}を{一度|いちど}に{録音|ろくおん}することはあまりありません。まずドラムやベースなどの{土台|どだい}を{録音|ろくおん}し、それから{歌|うた}やピアノ、{二|ふた}つ{目|め}のパートなどを{一|ひと}つずつ{別|べつ}のトラックに{重|かさ}ねて{録音|ろくおん}します。'})
reading = ('En vecka i studion', [
 'I september åker Kenjis band till Stockholm för att spela in sin första skiva. Skivbolaget har hyrt en studio i en gammal fabrik i fem dagar. Lisa, producenten, och en ljudtekniker, Daniel, väntar på dem.',
 'Först spelar bandet in grunden: trummor och bas. Alla har hörlurar på sig. Varje instrument hamnar på ett eget spår, så att man kan ändra det senare. Efter den fjärde tagningen säger Lisa: – Nu sitter den!',
 'Sedan gör Kenji pålägg på piano, och Maja går in i sångbåset. Hon sjunger refrängen många gånger. – Ta om den sista raden, säger Lisa genom mikrofonen. Lite mjukare den här gången.',
 'Den sista dagen är det mixning. Daniel sitter vid mixerbordet och flyttar reglage upp och ner. Han sänker volymen på trummorna och höjer sången. Han tar också bort ett brus från en gammal förstärkare.',
 'Till sist klipper Lisa bort några sekunder tystnad i början av en låt. Bandet lyssnar på hela inspelningen. – Ljudbilden är fantastisk, säger Oskar. Det låter som ett riktigt band. – Ni är ett riktigt band, svarar Lisa.'],
 [ch('q1', 'detail', 'Hur länge har skivbolaget hyrt studion?', ['I fem dagar', 'I en månad', 'I en dag', 'I ett år'],
     'Skivbolaget har hyrt en studio i en gammal fabrik i fem dagar.', '{古|ふる}い{工場|こうじょう}のスタジオを5{日間|かかん}{借|か}りています。'),
  ch('q2', 'inference', 'Varför spelas varje instrument in på ett eget spår?', ['Så att man kan ändra det senare', 'Så att det låter högre', 'För att studion är liten', 'För att alla ska få hörlurar'],
     'Varje instrument hamnar på ett eget spår, så att man kan ändra det senare.', '{後|あと}でそれぞれの{楽器|がっき}の{音|おと}を{変|か}えられるようにするためです。'),
  ch('q3', 'usage', 'Vad vill Lisa när hon säger ”Ta om den sista raden”?', ['Att Maja sjunger raden en gång till', 'Att Maja slutar sjunga', 'Att Maja skriver en ny rad', 'Att Maja går hem'],
     '– Ta om den sista raden, säger Lisa genom mikrofonen.', '「ta om」はもう{一度|いちど}やり{直|なお}すことです。マヤにその{行|ぎょう}をもう{一度|いちど}{歌|うた}ってほしいのです。'),
  tf('q4', 'detail', 'Under mixningen höjer Daniel volymen på trummorna.', False,
     'Han sänker volymen på trummorna och höjer sången.', 'ドラムの{音量|おんりょう}は{下|さ}げて、{歌|うた}を{上|あ}げました。'),
  tf('q5', 'inference', 'Oskar är nöjd med inspelningen.', True,
     '– Ljudbilden är fantastisk, säger Oskar.', '「サウンドが{素晴|すば}らしい」と{言|い}っているので、{満足|まんぞく}しています。')])
conv = ('Ni pratar om att spela in musik och ljud.',
 ['Har du spelat in musik eller din röst någon gång? Hur gick det?', 'Vad tror du är svårast när man spelar in i en studio?',
  'Lyssnar du helst på musik i hörlurar eller i högtalare?', 'Tycker du att en inspelning eller en konsert är bäst?'])
v3(270, 'inspelning-och-mixning', 'Inspelning och mixning', '{録音|ろくおん}とミキシング',
   'Lär dig berätta hur det går till att spela in musik i en studio, från de första försöken till en färdig inspelning, och vad man gör när något inte blev bra.',
   'スタジオで{音楽|おんがく}を{録音|ろくおん}する{流|なが}れを、{最初|さいしょ}のテイクから{完成|かんせい}まで{話|はな}し、うまくいかなかったときにどうするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])
