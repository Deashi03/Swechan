import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Gifter som stannar kvar', [
 'Ett miljögift är ett ämne som skadar djur och människor och som stannar länge i naturen. Många miljögifter bryts ner mycket långsamt. De följer med vattnet ut i havet och samlas i djuren. Ju högre upp i näringskedjan ett djur lever, desto mer gift får det i sig.',
 'Ett känt exempel är DDT, ett medel mot insekter som man förr sprutade på åkrarna. På 1970-talet blev det förbjudet i Sverige. Då hade DDT och andra gifter redan skadat många djur i Östersjön. Sälarna fick svårt att få ungar, och det fanns bara några tusen kvar. När gifterna i havet minskade blev sälarna fler igen.',
 'I dag talar man mycket om PFAS. Det är en stor grupp ämnen som stöter bort vatten och fett. De finns till exempel i regnkläder, stekpannor och skum som man släcker bränder med. På några platser i Sverige har PFAS kommit ner i dricksvattnet. Vissa ämnen i plast och kosmetika är dessutom hormonstörande. De ger kroppen falska signaler och kan påverka hur barn växer.',
 'Därför ger Livsmedelsverket kostråd. Barn och unga kvinnor bör inte äta fet fisk från Östersjön för ofta, eftersom den kan innehålla miljögifter. Sverige har också ett mål om en giftfri miljö, där farliga ämnen inte ska skada människor eller natur.',
 'Frågor om miljön handlar också om resurser. Olja och kol är ändliga: en dag kommer de att ta slut. Solens energi är däremot nästan outtömlig. Ved ligger någonstans mittemellan. Den försvinner när man eldar, men ny skog kan växa upp om man inte tar mer än det som växer till.'],
 [ch('q1', 'detail', 'Vad hände med sälarna i Östersjön när det fanns mycket gift i havet?', ['De fick svårt att få ungar', 'De simmade till andra hav', 'De blev större', 'De slutade äta fisk'],
     'Sälarna fick svårt att få ungar, och det fanns bara några tusen kvar.', 'アザラシは{子|こ}どもを{産|う}むのが{難|むずか}しくなり、{数千頭|すうせんとう}しか{残|のこ}りませんでした。'),
  tf('q2', 'detail', 'DDT är fortfarande tillåtet i Sverige.', False,
     'På 1970-talet blev det förbjudet i Sverige.', 'DDTはスウェーデンでは1970{年代|ねんだい}に{禁止|きんし}されました。'),
  ch('q3', 'usage', 'Vilket ord beskriver en resurs som nästan aldrig tar slut?', ['Outtömlig', 'Ändlig', 'Giftfri', 'Hormonstörande'],
     'Solens energi är däremot nästan outtömlig.', '{太陽|たいよう}のエネルギーは、ほとんど{尽|つ}きることがない（outtömlig）と{書|か}かれています。'),
  tf('q4', 'inference', 'Kostråden om fet fisk från Östersjön finns för att skydda människors hälsa.', True,
     'Barn och unga kvinnor bör inte äta fet fisk från Östersjön för ofta, eftersom den kan innehålla miljögifter.', 'バルト{海|かい}の{脂|あぶら}の{多|おお}い{魚|さかな}には{有害化学物質|ゆうがいかがくぶっしつ}が{含|ふく}まれることがあるので、{健康|けんこう}を{守|まも}るためのアドバイスです。'),
  ch('q5', 'inference', 'När kan man säga att ved inte tar slut?', ['När lika mycket skog växer upp som man tar', 'När man eldar mycket', 'När man använder mer olja', 'När veden är torr'],
     'Den försvinner när man eldar, men ny skog kan växa upp om man inte tar mer än det som växer till.', '{燃|も}やせば{薪|まき}はなくなりますが、{育|そだ}つ{分|ぶん}より{多|おお}く{取|と}らなければ、{新|あたら}しい{森|もり}が{育|そだ}ちます。')])
conv = ('Ni pratar om miljögifter i vardagen och om resurser som kan ta slut.',
 ['Tänker du på miljögifter när du köper kläder, leksaker eller kosmetika?', 'Finns det kostråd om fisk i Japan också?',
  'Vilka resurser tror du tar slut först?', 'Är det bra att elda med ved, tycker du? Varför?'])
fd(509, 'miljogifter', 'Miljögifter och ändliga resurser', '{有害化学物質|ゆうがいかがくぶっしつ}と{限|かぎ}りある{資源|しげん}',
   'Lär dig förklara hur miljögifter sprids och skadar djur och människor, vad samhället gör mot dem och hur man skiljer mellan resurser som tar slut och resurser som inte gör det.',
   '{有害化学物質|ゆうがいかがくぶっしつ}がどのように{広|ひろ}がって{動物|どうぶつ}や{人間|にんげん}に{害|がい}を{与|あた}えるか、{社会|しゃかい}がどう{対策|たいさく}をとっているかを{説明|せつめい}し、なくなる{資源|しげん}となくならない{資源|しげん}を{区別|くべつ}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'miljögifter'])
