import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.sandsäck.1', examples=[{'sv': 'De lade sandsäckar längs floden för att stoppa vattnet.', 'ja': '{水|みず}を{食|く}い{止|と}めるために、{川|かわ}に{沿|そ}って{土嚢|どのう}を{積|つ}みました。'}])
fix('s.garde.2', defSv='En grupp soldater som skyddar kungen och kungens familj.',
    defJa='{国王|こくおう}とその{家族|かぞく}を{守|まも}る{兵士|へいし}の{部隊|ぶたい}。',
    examples=[{'sv': 'Gardet går genom stan varje dag på sommaren.', 'ja': '{夏|なつ}には{毎日|まいにち}、{近衛兵|このえへい}が{町|まち}を{行進|こうしん}します。'}])

reading = ('Sara börjar boxas', [
 'Sara sitter stilla på jobbet hela dagarna. En kollega tipsar om boxning på ett gym i stan. – Du behöver inte slåss mot någon. Det är bra träning för hela kroppen, säger hon.',
 'Det första passet börjar med hopprep och skuggboxning framför en spegel. Ali, som har varit boxare i många år, visar hur man står i garde: ena foten fram, händerna uppe vid ansiktet och armbågarna nära kroppen. – Fotarbetet är lika viktigt som slagen, säger han.',
 'Sedan sätter Sara på sig boxningshandskar och slår på en sandsäck. Hon lär sig raka slag och en krok. Efter tre minuter hörs en signal, och alla vilar en minut, precis som mellan två ronder i en match.',
 'I slutet av passet får de som vill gå in i ringen och öva med en partner. De har tandskydd och slår lätt. Sara övar att parera och att flytta huvudet åt sidan när partnern slår. – Det är nästan som att dansa, säger hon.',
 'Efter passet berättar Ali att proffsboxning var förbjuden i Sverige i många år. Sedan 2007 är den tillåten igen, men bara med tillstånd. På gymmet boxas de flesta bara för att må bra och hålla sig i form.',
 ], [
  ch('q1', 'detail', 'Varför börjar Sara boxas?', ['Hon sitter stilla på jobbet hela dagarna', 'Hon vill boxas i ringen', 'Hennes man är boxare', 'Hon har vunnit en tävling'],
     'Sara sitter stilla på jobbet hela dagarna.', 'サラは{一日中|いちにちじゅう}{仕事|しごと}で{座|すわ}ったままです。'),
  ch('q2', 'usage', 'Hur står man i garde enligt Ali?', ['Med händerna uppe vid ansiktet', 'Med händerna i fickorna', 'Med båda fötterna bredvid varandra', 'Med armarna rakt ut'],
     'Ali, som har varit boxare i många år, visar hur man står i garde: ena foten fram, händerna uppe vid ansiktet och armbågarna nära kroppen.', 'ガードでは、{片足|かたあし}を{前|まえ}に{出|だ}し、{手|て}を{顔|かお}の{前|まえ}に{上|あ}げ、ひじを{体|からだ}に{近|ちか}づけます。'),
  ch('q3', 'detail', 'Vad gör Sara när partnern slår?', ['Hon parerar och flyttar huvudet åt sidan', 'Hon slår tillbaka hårt', 'Hon går ut ur ringen', 'Hon tar av sig handskarna'],
     'Sara övar att parera och att flytta huvudet åt sidan när partnern slår.', 'サラは、{相手|あいて}が{打|う}ってきたときに{受|う}け{流|なが}したり、{頭|あたま}を{横|よこ}に{動|うご}かしたりする{練習|れんしゅう}をします。'),
  tf('q4', 'inference', 'På gymmet vilar man en minut efter varje tre minuter, som mellan ronderna i en match.', True,
     'Efter tre minuter hörs en signal, och alla vilar en minut, precis som mellan två ronder i en match.', '{試合|しあい}のラウンドの{間|あいだ}と{同|おな}じように、3{分|ぷん}ごとに1{分|ぷん}{休|やす}みます。'),
  tf('q5', 'detail', 'Proffsboxning är förbjuden i Sverige i dag.', False,
     'Sedan 2007 är den tillåten igen, men bara med tillstånd.', '2007{年|ねん}からは、{許可|きょか}があればプロボクシングが{再|ふたた}び{認|みと}められています。'),
 ])
conv = ('Ni pratar om boxning och andra sätt att träna på gym.',
 ['Har du provat boxning eller en annan kampsport?', 'Vad tycker du om boxning som träning?', 'Är boxning populärt i Japan?', 'Vilken träning hjälper dig att må bra efter jobbet?'])
v2(54, 'boxning-pa-gymmet', 'Boxning på gymmet', 'ジムでボクシング',
   'Lär dig berätta hur ett boxningspass går till, vilken utrustning man behöver och hur man skyddar sig.',
   'ボクシングの{練習|れんしゅう}の{流|なが}れや、{必要|ひつよう}な{道具|どうぐ}、{身|み}の{守|まも}り{方|かた}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'kampsport'],
   factSources=[('Proffsboxning var förbjuden i Sverige från 1970 och är tillåten med tillstånd sedan 2007.', 'Lag (2006:1006) om tävlingar i kampsport; Länsstyrelsen Örebro län, Kampsportsdelegationen (lansstyrelsen.se)', 'aldrig')])
