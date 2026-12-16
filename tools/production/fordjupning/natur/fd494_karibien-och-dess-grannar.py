import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Öarna mellan två kontinenter', [
 'Söder om USA och Kuba ligger Karibiska havet, ett varmt hav mellan Centralamerika och Sydamerika. I havet ligger tusentals öar, som delas in i två grupper. Stora Antillerna är de fyra största öarna: Kuba, Hispaniola, Jamaica och Puerto Rico. Små Antillerna är en lång båge av små öar i öster.',
 'Många av Små Antillerna är vulkaner, eftersom de ligger där två plattor möts. Andra öar är platta och byggda av korallrev. Klimatet är varmt året runt, men från juni till november är det orkansäsong. Då kan starka stormar komma in från Atlanten och göra stor skada på hus och vägar.',
 'Turisterna är mycket viktiga för öarna. Varje vinter kommer miljontals turister, de flesta från Nordamerika. En amerikan från New York eller en kanadensare från Toronto kan flyga söderut på några timmar och byta snö mot sol. Många reser med kryssningsfartyg, som stannar en dag i varje hamn. Fartygen ger pengar till öarna, men de släpper också ut mycket avgaser.',
 'Språken på öarna visar deras historia. På Kuba, i Dominikanska republiken och i Puerto Rico talar man spanska, eftersom Spanien tog öarna på 1500-talet. På andra öar talar man engelska eller franska. Väster om Karibiska havet ligger Mexiko, och många mexikaner arbetar med turister på stränderna i landets östra del.',
 'På fastlandet runt havet finns tät regnskog. Där lever jaguaren, det största kattdjuret i Amerika. Den simmar bra och jagar ofta vid floder. I dag är jaguaren hotad på många platser, eftersom regnskogen huggs ner.'],
 [ch('q1', 'detail', 'Vilka öar hör till Stora Antillerna?', ['Kuba, Hispaniola, Jamaica och Puerto Rico', 'De små öarna i öster', 'Öarna utanför Mexiko', 'Alla öar i Atlanten'],
     'Stora Antillerna är de fyra största öarna: Kuba, Hispaniola, Jamaica och Puerto Rico.', '{大|だい}アンティル{諸島|しょとう}は、キューバ、イスパニョーラ、ジャマイカ、プエルトリコの4つの{大|おお}きな{島|しま}です。'),
  ch('q2', 'detail', 'När är det orkansäsong i Karibien?', ['Från juni till november', 'Från december till mars', 'Hela året', 'Bara i augusti'],
     'Klimatet är varmt året runt, men från juni till november är det orkansäsong.', '6{月|がつ}から11{月|がつ}はハリケーンシーズンです。'),
  tf('q3', 'inference', 'De flesta turister i Karibien kommer från Europa.', False,
     'Varje vinter kommer miljontals turister, de flesta från Nordamerika.', '{毎年|まいとし}{冬|ふゆ}に{何百万人|なんびゃくまんにん}もの{観光客|かんこうきゃく}が{来|き}ますが、その{多|おお}くは{北|きた}アメリカからです。'),
  ch('q4', 'usage', 'Varför talar man spanska på Kuba?', ['Spanien tog öarna på 1500-talet', 'Många mexikaner bor där', 'Turisterna talar spanska', 'Det är närmast USA'],
     'På Kuba, i Dominikanska republiken och i Puerto Rico talar man spanska, eftersom Spanien tog öarna på 1500-talet.', '16{世紀|せいき}にスペインがこれらの{島|しま}を{支配|しはい}したので、スペイン{語|ご}が{話|はな}されています。'),
  tf('q5', 'detail', 'Jaguaren är hotad på många platser.', True,
     'I dag är jaguaren hotad på många platser, eftersom regnskogen huggs ner.', '{熱帯雨林|ねったいうりん}が{切|き}り{倒|たお}されているため、ジャガーは{多|おお}くの{場所|ばしょ}で{絶滅|ぜつめつ}のおそれがあります。')])
conv = ('Ni pratar om Karibien och om att resa dit.',
 ['Skulle du vilja resa till Karibien? Vilken ö skulle du välja?', 'Vad tycker du om att resa med kryssningsfartyg?',
  'Kan du något spanska? Vilka ord?', 'Vilka problem kan turismen ge för små öar, i Karibien eller i Japan?'])
fd(494, 'karibien-och-dess-grannar', 'Karibien och dess grannar', 'カリブ{海|かい}とその{周辺|しゅうへん}',
   'Lär dig beskriva öarna i Karibien, deras klimat och historia, och hur turismen och grannländerna påverkar dem.',
   'カリブ{海|かい}の{島|しま}じまとその{気候|きこう}や{歴史|れきし}を{説明|せつめい}し、{観光|かんこう}や{近|ちか}くの{国|くに}ぐにがどう{影響|えいきょう}しているかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'Amerika'])
