import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.panna.3', defSv='En stor apparat som värmer vatten till husets element och kranar, till exempel med olja eller trä.')
fix('s.kamin.1', defSv='En liten eldstad av järn eller sten där man eldar trä för att värma upp ett rum.')
fix('s.återställa.1', frame={'subject': 'Kommunen', 'complement': 'våtmarken'})
reading = ('Värmen i huset när elen försvinner', [
 'De flesta hushåll i Sverige behöver värme mer än halva året. Hur ett hus värms upp beror på dess uppvärmningssystem. Ett system består av något som gör värme och något som för ut den i rummen.',
 'I många äldre villor står en panna i källaren. Den värms med olja, trä eller el och värmer vatten som går i rör till element i varje rum. En sådan vattenburen värme gör det lätt att byta värmekälla, till exempel till en värmepump. Andra hus har elvärme, där varje element värms med el för sig. Det är enkelt och billigt att bygga, men elräkningen kan bli hög på vintern.',
 'I gamla hus finns ofta en kakelugn. Den är hög, täckt med kakel och värmer rummet i många timmar efter att elden har slocknat. En kamin är mindre och blir snabbt varm, men den svalnar också snabbt.',
 'Nästan alla moderna uppvärmningssystem behöver el. Även en panna som eldas med olja har en pump och andra delar som går på el. När en kraftig vind slår ut elnätet kan därför stora områden bli både mörklagda och kalla på några timmar. Den som har en kakelugn eller en kamin kan då ändå hålla värmen i åtminstone ett rum.',
 'Efter ett långt strömavbrott arbetar nätföretaget med att återställa elen så snabbt som möjligt. Om strömmen har varit borta i minst tolv timmar i sträck har kunderna enligt lagen rätt till avbrottsersättning. Ju längre avbrottet har varat, desto mer pengar får man. Det är nätföretaget som ska betala, och man behöver oftast inte själv ansöka.'],
 [ch('q1', 'detail', 'Vad är en fördel med vattenburen värme?', ['Det är lätt att byta värmekälla', 'Den behöver ingen el alls', 'Den är billigast att bygga', 'Den finns bara i gamla hus'],
     'En sådan vattenburen värme gör det lätt att byta värmekälla, till exempel till en värmepump.', '{温水式|おんすいしき}の{暖房|だんぼう}なら、たとえばヒートポンプへのように、{熱源|ねつげん}を{簡単|かんたん}に{変|か}えられます。'),
  tf('q2', 'detail', 'En kamin håller värmen längre än en kakelugn.', False,
     'En kamin är mindre och blir snabbt varm, men den svalnar också snabbt.', 'ストーブは{小|ちい}さくてすぐに{暖|あたた}まりますが、すぐに{冷|さ}めてしまいます。'),
  ch('q3', 'usage', 'Hur kan ett område beskrivas när elnätet har slagits ut?', ['Mörklagt', 'Vattenburet', 'Återställt', 'Avbrottsersatt'],
     'När en kraftig vind slår ut elnätet kan därför stora områden bli både mörklagda och kalla på några timmar.', '{強|つよ}い{風|かぜ}で{電力網|でんりょくもう}が{止|と}まると、{広|ひろ}い{地域|ちいき}が{数時間|すうじかん}で{真|ま}っ{暗|くら}になり、{寒|さむ}くなります。'),
  ch('q4', 'inference', 'Varför kan en panna som eldas med olja sluta värma vid ett strömavbrott?', ['Den har en pump som går på el', 'Oljan fryser', 'Elementen värms med el för sig', 'Kakelugnen tar all värme'],
     'Även en panna som eldas med olja har en pump och andra delar som går på el.', '{灯油|とうゆ}で{燃|も}やすボイラーでも、ポンプなどの{部品|ぶひん}は{電気|でんき}で{動|うご}きます。'),
  tf('q5', 'inference', 'Ett hushåll som var utan el i sex timmar har enligt lagen rätt till avbrottsersättning.', False,
     'Om strömmen har varit borta i minst tolv timmar i sträck har kunderna enligt lagen rätt till avbrottsersättning.', '{電気|でんき}が{続|つづ}けて12{時間|じかん}{以上|いじょう}{止|と}まったとき、{客|きゃく}は{法律|ほうりつ}により{停電補償|ていでんほしょう}を{受|う}ける{権利|けんり}があります。')],
)
conv = ('Ni pratar om hur man håller värmen hemma, även när elen försvinner.',
 ['Hur värms bostaden där du bor?', 'Har du varit med om ett långt strömavbrott? Vad gjorde du?',
  'Vad skulle du behöva hemma för att klara några dagar utan el på vintern?', 'Hur värmer man hus i Japan jämfört med i Sverige?'])
fd(186, 'varme-och-stromavbrott-i-hemmet', 'Värme och strömavbrott i hemmet', '{家|いえ}の{暖房|だんぼう}と{停電|ていでん}',
   'Lär dig beskriva olika sätt att värma ett hus och förklara vad som händer med värmen och dina rättigheter vid ett långt strömavbrott.',
   '{家|いえ}を{暖|あたた}めるいろいろな{方法|ほうほう}を{説明|せつめい}し、{長|なが}い{停電|ていでん}のときに{暖房|だんぼう}がどうなるか、そしてどんな{権利|けんり}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'uppvärmning'],
   factSources=[('Rätt till avbrottsersättning efter minst tolv timmars sammanhängande avbrott', 'Ellagen (1997:857) 10 kap. 10 §; Energimarknadsinspektionen', 'årligen')])
