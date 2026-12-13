import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.svälja-stoltheten.1', explanation={
    'sv': 'Att svälja stoltheten betyder att man gör något fast det känns jobbigt eller fast man tycker att man har lite rätt, till exempel att be om förlåtelse eller be om hjälp. Bilden är att man sväljer något som är svårt att få ner. Man kan också säga svälja sin stolthet.',
    'ja': '「svälja stoltheten」は、たとえば{謝|あやま}ったり{助|たす}けを{求|もと}めたりするなど、つらく{感|かん}じても、{少|すこ}しは{自分|じぶん}が{正|ただ}しいと{思|おも}っていても、あえて{何|なに}かをすることです。{飲|の}み{込|こ}みにくいものを{飲|の}み{込|こ}むというイメージです。「svälja sin stolthet」とも{言|い}います。'})
fix('s.springa-ärenden.1', defSv='Gå till affärer eller posten och fixa saker, ofta åt någon annan.',
    defJa='{店|みせ}や{郵便局|ゆうびんきょく}に{行|い}って、たいていほかの{人|ひと}のために{用事|ようじ}を{済|す}ませる。')
reading = ('Två bebisar i huset', [
 'När Sofia och Daniel fick två bebisar samtidigt i höstas blev livet plötsligt mycket svårare. De sov lite, och huset var aldrig rent. Dessutom har de en hund som måste ut tre gånger om dagen.',
 'Daniel är van att klara allt själv. Han tycker inte om att vara beroende av andra. Men efter en månad var han så trött att han nästan somnade vid bordet.',
 'En dag ringde Sofias syster Elin. – Jag kan gå ut med hunden varje morgon, sa hon. Och mamma kan springa ärenden åt er. Daniel ville först säga nej, men Sofia tittade på honom. Till slut var det Daniel som svalde stoltheten och tackade ja till erbjudandet.',
 '– Det är okej att ta emot hjälp, sa Elin. Alla behöver ett nätverk. De tog hjälp av en granne också. Hon hade själv haft två bebisar samtidigt, och hon gav dem många bra råd.',
 'Efter några veckor bestämde de sig för att betala för städhjälp varannan vecka. – Praktisk hjälp är det bästa man kan få, säger Daniel nu. Nästa år vill han själv hjälpa någon annan som har fått barn.'],
 [ch('q1', 'detail', 'Hur många gånger om dagen måste hunden ut?', ['Tre gånger', 'En gång', 'Två gånger', 'Fyra gånger'],
     'Dessutom har de en hund som måste ut tre gånger om dagen.', '{犬|いぬ}は1{日|にち}に3{回|かい}{外|そと}に{出|だ}す{必要|ひつよう}があります。'),
  tf('q2', 'inference', 'Det var lätt för Daniel att be om hjälp.', False,
     'Han tycker inte om att vara beroende av andra.', 'ダニエルはほかの{人|ひと}に{頼|たよ}るのが{好|す}きではありません。'),
  ch('q3', 'usage', 'Vad menas med att Daniel ”svalde stoltheten”?', ['Han sa ja fast det kändes svårt', 'Han åt mycket', 'Han blev arg', 'Han sa nej till hjälpen'],
     'Till slut var det Daniel som svalde stoltheten och tackade ja till erbjudandet.', 'ダニエルはプライドを{捨|す}てて、{申|もう}し{出|で}を{受|う}け{入|い}れました。'),
  tf('q4', 'detail', 'En granne gav dem råd om små barn.', True,
     'Hon hade själv haft två bebisar samtidigt, och hon gav dem många bra råd.', '{自分|じぶん}も{双子|ふたご}を{育|そだ}てた{近所|きんじょ}の{人|ひと}が、たくさんアドバイスをくれました。'),
  ch('q5', 'detail', 'Hur ofta har de städhjälp?', ['Varannan vecka', 'Varje dag', 'En gång om året', 'Varje morgon'],
     'Efter några veckor bestämde de sig för att betala för städhjälp varannan vecka.', '2{週間|しゅうかん}に1{回|かい}、{掃除|そうじ}を{頼|たの}むことにしました。')])
conv = ('Ni pratar om att be om och ta emot hjälp.',
 ['Är det lätt eller svårt för dig att ta emot hjälp? Varför?', 'Vilka personer finns i ditt nätverk?',
  'Är det vanligt med städhjälp i Japan?', 'Hur kan man hjälpa en familj som just har fått barn?'])
vd(201, 'tacka-ja-till-hjalp', 'Tacka ja till hjälp', '{助|たす}けを{受|う}け{入|い}れる',
   'Lär dig prata om att be om och ta emot hjälp i vardagen, och om vilka människor man kan vända sig till.',
   '{日常|にちじょう}で{助|たす}けを{頼|たの}んだり{受|う}け{入|い}れたりすることや、{頼|たよ}れる{人|ひと}たちについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hjälp', 'familj', 'vardag'])
