import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ljusshow.1', defSv='Färgade lampor och ljus som blinkar och lyser i takt med musiken.',
    defJa='{音楽|おんがく}に{合|あ}わせて{点滅|てんめつ}したり{光|ひか}ったりする、{色|いろ}のついたライトや{光|ひかり}。',
    explanation={'sv': 'På klubbar och festivaler är ljusshowen en stor del av upplevelsen. Ljuset blinkar ofta snabbare när musiken blir snabbare och starkare.',
                 'ja': 'クラブやフェスティバルでは、ライトショーは{体験|たいけん}の{大|おお}きな{部分|ぶぶん}です。{音楽|おんがく}が{速|はや}く{強|つよ}くなると、{光|ひかり}もより{速|はや}く{点滅|てんめつ}することがよくあります。'})

reading = ('En natt på klubben', [
 'Lisa jobbar med Yuki och älskar dansmusik. En lördag tar hon med Yuki till en nattklubb i Stockholm. Klockan är halv tolv, och det står en lång kö utanför.',
 'Vid dörren står två dörrvakter. Åldersgränsen är 23 år, så de vill se legitimation. Yuki är 31, men hon visar gärna sitt kort. Inne är det mörkt, och basen är så hög att golvet skakar.',
 'Dj:n står på en liten scen med stora hörlurar. Hon mixar låtarna så att musiken aldrig tar slut. Ibland spelar hon en remix av en känd poplåt, och då skriker alla. Under låten går samma loop runt och runt. Ljusshowen blinkar i rött och blått över dansgolvet.',
 'Yuki märker att musiken är hög och sätter i öronproppar. – Bra tänkt, säger Lisa. Jag glömmer alltid mina. Yuki berättar att det i Japan länge var förbjudet att dansa på klubbar efter midnatt. Lisa blir förvånad. – Här festar man till klockan tre!',
 'Klockan två är dansgolvet fullt. Musiken blir hårdare, och Lisa säger att det är techno. Länge växer den i ett långt crescendo, och när den är som starkast hoppar alla och skriker. Yuki dansar och tänker på sommaren. I augusti ska de åka på festival i Göteborg och dansa utomhus.',
 ], [
  ch('q1', 'detail', 'Hur gammal måste man vara för att komma in på klubben?', ['23 år', '18 år', '20 år', '31 år'],
     'Åldersgränsen är 23 år, så de vill se legitimation.', '{年齢制限|ねんれいせいげん}は23{歳|さい}です。'),
  ch('q2', 'detail', 'Vad gör dj:n så att musiken aldrig tar slut?', ['Hon mixar låtarna', 'Hon sjunger själv', 'Hon tar en paus', 'Hon spelar mycket tyst'],
     'Hon mixar låtarna så att musiken aldrig tar slut.', '{曲|きょく}をミックスして、{音楽|おんがく}が{途切|とぎ}れないようにしています。'),
  ch('q3', 'detail', 'Varför sätter Yuki i öronproppar?', ['Musiken är hög', 'Hon vill sova', 'Lisa pratar för mycket', 'Dörrvakten säger det'],
     'Yuki märker att musiken är hög och sätter i öronproppar.', '{音楽|おんがく}の{音|おと}が{大|おお}きいからです。'),
  tf('q4', 'detail', 'I Japan var det länge förbjudet att dansa på klubbar efter midnatt.', True,
     'Yuki berättar att det i Japan länge var förbjudet att dansa på klubbar efter midnatt.', '{日本|にほん}では{長|なが}い{間|あいだ}、{真夜中|まよなか}を{過|す}ぎてからクラブで{踊|おど}ることが{禁止|きんし}されていました。'),
  tf('q5', 'inference', 'Yuki vill inte gå ut och dansa igen.', False,
     'I augusti ska de åka på festival i Göteborg och dansa utomhus.', 'ユキは8{月|がつ}にフェスティバルで{踊|おど}るのを{楽|たの}しみにしています。'),
 ])
conv = ('Ni pratar om klubbar, festivaler och dansmusik.',
 ['Har du varit på en nattklubb eller en festival? Hur var det?', 'Tycker du om dansmusik, eller lyssnar du hellre på något annat?', 'Brukar du ha öronproppar på konserter?', 'Vad tycker du om åldersgränser på klubbar?'])
v3(28, 'elektronisk-dansmusik', 'Elektronisk dansmusik', '{電子|でんし}ダンス{音楽|おんがく}',
   'Lär dig prata om elektronisk dansmusik och om att gå på klubb och festival: vad en dj gör, hur låtarna byggs upp, vilka regler som gäller vid dörren och hur du skyddar hörseln när musiken är hög.',
   '{電子|でんし}ダンス{音楽|おんがく}と、クラブやフェスティバルに{行|い}くことについて{話|はな}せるようになります。DJの{仕事|しごと}、{曲|きょく}の{作|つく}り{方|かた}、{入口|いりぐち}でのルール、そして{音楽|おんがく}の{音|おと}が{大|おお}きいときに{耳|みみ}を{守|まも}る{方法|ほうほう}を{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'dansmusik'],
   factSources=[{'text': 'På restauranger och nattklubbar i Sverige får man köpa alkohol från 18 år, men många nattklubbar har en högre åldersgräns, till exempel 20 eller 23 år.', 'source': 'Alkohollagen (2010:1622) 3 kap. 8 §; Folkhälsomyndigheten', 'checked': '2026-11-26', 'recheck': 'årligen'}, {'text': 'Folkhälsomyndigheten har riktvärden för ljudnivån på konserter och nattklubbar för att skydda publikens hörsel.', 'source': 'Folkhälsomyndigheten, Folkhälsomyndighetens allmänna råd om höga ljudnivåer (FoHMFS 2014:15)', 'checked': '2026-11-26', 'recheck': 'årligen'}, {'text': 'Ordningsvakter, som ofta arbetar som dörrvakter på nattklubbar, måste ha utbildning och förordnande från Polisen.', 'source': 'Polisen, information om ordningsvakter', 'checked': '2026-11-26', 'recheck': 'årligen'}, {'text': 'I Japan begränsade lagen om nöjesverksamhet länge dans på klubbar efter midnatt; reglerna ändrades 2016.', 'source': 'Japanska regeringen, ändring av fūeihō (2015, i kraft 2016)', 'checked': '2026-11-26', 'recheck': 'aldrig'}])
