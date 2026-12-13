import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ordförande.1', defSv='Den person som styr en grupp och dess möten, till exempel ett utskott eller en förening.')

reading = ('En dag i utskottet', [
 'Sara är riksdagsledamot. Hon är också ledamot i ett av riksdagens utskott, det som arbetar med trafik. Ett utskott är en mindre grupp riksdagsledamöter från olika partier. Alla förslag går till ett utskott innan hela riksdagen röstar om dem.',
 'Varje tisdag och torsdag har utskottet sammanträde. I dag är det viktigaste ärendet ett förslag om nya regler för tåg. Utskottet har berett ärendet i flera veckor. Under beredningen har ledamöterna läst förslaget och tagit reda på fakta. De har också lyssnat på experter, som kan mycket om tåg.',
 'Ordföranden öppnar mötet klockan nio. Hon ser till att alla får tala och att allt som bestäms skrivs ner. Ledamöterna från de flesta partier vill att riksdagen ska säga ja till förslaget. Men två partier tycker att riksdagen ska avslå det, eftersom de vill ha andra regler.',
 'Till sist röstar utskottet, och de flesta säger ja. Om några veckor ska hela kammaren rösta om förslaget. Om riksdagen antar det, ska de nya reglerna träda i kraft den första juli nästa år. Då har företagen som kör tågen tid att förbereda sig.',
 'Efter mötet tänker Sara på hur mycket arbete som görs innan ett beslut fattas. – Folk ser bara när vi röstar i kammaren, säger hon. Men det mesta arbetet sker i utskotten.'],
 [ch('q1', 'detail', 'Hur ofta har utskottet sammanträde?', ['Varje tisdag och torsdag', 'Varje dag', 'En gång i månaden', 'Bara på fredagar'],
     'Varje tisdag och torsdag har utskottet sammanträde.', '{委員会|いいんかい}は{毎週|まいしゅう}{火曜日|かようび}と{木曜日|もくようび}に{会議|かいぎ}を{開|ひら}きます。'),
  ch('q2', 'usage', 'Vad gör utskottet under beredningen?', ['Läser förslaget och tar reda på fakta', 'Röstar i kammaren', 'Väljer en ny statsminister', 'Väljer en ny ordförande'],
     'Under beredningen har ledamöterna läst förslaget och tagit reda på fakta.', '{審議|しんぎ}の{間|あいだ}、{委員|いいん}たちは{案|あん}を{読|よ}み、{事実|じじつ}を{調|しら}べました。'),
  tf('q3', 'detail', 'Alla partier i utskottet vill att riksdagen ska säga ja till förslaget.', False,
     'Men två partier tycker att riksdagen ska avslå det, eftersom de vill ha andra regler.', '{二|ふた}つの{政党|せいとう}は、{別|べつ}の{規則|きそく}を{望|のぞ}んでいるので、{案|あん}を{否決|ひけつ}すべきだと{考|かんが}えています。'),
  ch('q4', 'inference', 'Varför ska reglerna inte träda i kraft direkt?', ['Företagen som kör tågen behöver tid att förbereda sig', 'Utskottet har inte röstat än', 'Ordföranden är inte klar', 'Experterna har sagt nej'],
     'Då har företagen som kör tågen tid att förbereda sig.', '{鉄道会社|てつどうがいしゃ}が{準備|じゅんび}する{時間|じかん}を{持|も}てるようにするためです。'),
  tf('q5', 'inference', 'Enligt Sara görs det mesta arbetet i kammaren.', False,
     'Men det mesta arbetet sker i utskotten.', 'サラによると、{仕事|しごと}のほとんどは{委員会|いいんかい}で{行|おこな}われます。')])
conv = ('Ni pratar om hur beslut förbereds i grupper.',
 ['Har du varit med i en grupp som har sammanträden? Hur gick de till?', 'Vilket utskott skulle du vilja sitta i, och varför?',
  'Varför är det bra att lyssna på experter innan man fattar beslut?', 'Vad gör en bra ordförande, tycker du?'])
gk(198, 'utskott-och-beredning', 'Utskott och beredning', '{委員会|いいんかい}と{審議|しんぎ}',
   'Lär dig förklara hur riksdagens utskott arbetar med ett förslag innan hela riksdagen röstar, och när en ny regel börjar gälla.',
   '{国会|こっかい}{全体|ぜんたい}が{投票|とうひょう}する{前|まえ}に、{国会|こっかい}の{委員会|いいんかい}が{案|あん}をどう{審議|しんぎ}するのか、そして{新|あたら}しい{規則|きそく}がいつから{効力|こうりょく}を{持|も}つのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'riksdag'],
   factSources=[('Riksdagen har utskott med ledamöter från olika partier, och ärenden ska beredas i ett utskott innan kammaren fattar beslut.', 'Riksdagsordningen 7 och 10 kap. (riksdagen.se)', 'årligen')])
