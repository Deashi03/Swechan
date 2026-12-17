import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.skiftarbete.1', defSv='Arbete där olika grupper tar över efter varandra, så att arbetet pågår hela dagen och natten eller under många timmar.',
    explanation={'sv': 'Skiftarbete betyder att man inte alltid arbetar på samma tider. Arbetet är uppdelat i pass, till exempel ett morgonpass, ett kvällspass och ett nattpass, och olika grupper tar över efter varandra. Det är vanligt på sjukhus, i fabriker och på bussar och tåg.',
                 'ja': '「skiftarbete」は、いつも{同|おな}じ{時間|じかん}に{働|はたら}くわけではない{働|はたら}き{方|かた}です。{仕事|しごと}は{朝|あさ}・{夕方|ゆうがた}・{夜|よる}などのシフトに{分|わ}けられ、{別|べつ}のグループが{順番|じゅんばん}に{交代|こうたい}します。{病院|びょういん}、{工場|こうじょう}、バスや{電車|でんしゃ}でよく{見|み}られます。'})
fix('s.obekväm-arbetstid.1', explanation={'sv': 'Obekväm arbetstid är arbete på tider när de flesta andra är lediga: kvällar, nätter, helger och helgdagar. Den som arbetar på obekväm arbetstid får ofta lite extra betalt, men det står inte i lagen. Det bestäms i avtal för olika yrken.',
                 'ja': '「obekväm arbetstid」は、{多|おお}くの{人|ひと}が{休|やす}んでいる{時間|じかん}、つまり{夜|よる}、{深夜|しんや}、{週末|しゅうまつ}、{祝日|しゅくじつ}に{働|はたら}くことです。この{時間|じかん}に{働|はたら}くと{少|すこ}し{多|おお}く{支払|しはら}われることが{多|おお}いですが、それは{法律|ほうりつ}には{書|か}かれていません。{職種|しょくしゅ}ごとの{協約|きょうやく}で{決|き}まります。'})

reading = ('Två olika scheman', [
 'Maria och Johan är gifta, men de har helt olika arbetstider. Johan arbetar heltid på ett kontor, åtta timmar om dagen. De har flextid, så han kan börja mellan sju och nio. Han brukar jobba hemifrån två dagar i veckan.',
 'Maria arbetar på ett sjukhus. Där är det skiftarbete, eftersom sjukhuset är öppet hela dagen och natten. Hon får ett nytt schema var fjärde vecka. Chefen schemalägger alla, och ibland får Maria ett nattpass. Hon arbetar mycket på obekväm arbetstid, till exempel på helger.',
 'Maria jobbar deltid, 80 procent. Ett arbetspass på sjukhuset är ofta långt, och det är inte alltid lätt att ta rast. Ibland frågar chefen om hon kan arbeta övertid när någon är sjuk.',
 'Förra veckan hade Maria ett kvällspass som slutade klockan tio och ett morgonpass som började klockan sju. – Då får du inte vila tillräckligt länge, sa hennes kollega Sofia. Enligt lagen ska man i regel vara ledig minst elva timmar i följd på 24 timmar. Sofia erbjöd sig att byta pass med Maria.',
 'Nu försöker Maria och Johan planera så att de kan äta middag tillsammans några kvällar i veckan. – Det är svårt när vi har så olika scheman, säger Johan. Men vi är glada för de lediga dagarna vi har tillsammans.',
 ], [
  ch('q1', 'detail', 'Varför kan Johan börja jobba mellan sju och nio?', ['De har flextid på hans kontor.', 'Han jobbar deltid.', 'Han har ett nattpass.', 'Han är chef.'],
     'De har flextid, så han kan börja mellan sju och nio.', 'フレックスタイムなので、7{時|じ}から9{時|じ}の{間|あいだ}に{仕事|しごと}を{始|はじ}められます。'),
  ch('q2', 'inference', 'Varför är det skiftarbete på sjukhuset?', ['Sjukhuset är öppet hela dagen och natten.', 'Maria vill jobba på natten.', 'Det finns för många som arbetar där.', 'Chefen tycker om scheman.'],
     'Där är det skiftarbete, eftersom sjukhuset är öppet hela dagen och natten.', '{病院|びょういん}は{昼|ひる}も{夜|よる}も{開|あ}いているので、{交代勤務|こうたいきんむ}になっています。'),
  ch('q3', 'usage', 'Vad betyder det att Sofia erbjöd sig att byta pass med Maria?', ['Sofia tar Marias pass, och Maria tar ett av Sofias.', 'Sofia blir Marias chef.', 'Maria får en ny arbetsplats.', 'Maria slutar jobba på kvällen.'],
     'Sofia erbjöd sig att byta pass med Maria.', 'ソフィアがマリアのシフトに{入|はい}り、マリアはソフィアのシフトに{入|はい}るということです。'),
  tf('q4', 'detail', 'Maria arbetar heltid på sjukhuset.', False,
     'Maria jobbar deltid, 80 procent.', 'マリアはパートタイムで、80パーセント{働|はたら}いています。'),
  tf('q5', 'inference', 'Johan och Maria har svårt att träffas på kvällarna.', True,
     '– Det är svårt när vi har så olika scheman, säger Johan.', '{二人|ふたり}のスケジュールがとても{違|ちが}うので、{夜|よる}に{一緒|いっしょ}に{過|す}ごすのは{難|むずか}しいです。'),
 ])
conv = ('Ni pratar om arbetstider och scheman, i Sverige och i Japan.',
 ['Vilka arbetstider har du, eller vilka skulle du vilja ha?', 'Skulle du vilja jobba på obekväm arbetstid? Varför eller varför inte?',
  'Är flextid vanligt i Japan?', 'Vad är bra och dåligt med att jobba deltid?'])
v2(81, 'arbetstider-och-arbetspass', 'Arbetstider och scheman', '{勤務時間|きんむじかん}とシフト',
   'Lär dig berätta om dina arbetstider och ditt schema och förstå vanliga ord om pass, heltid och deltid på en arbetsplats.',
   '{自分|じぶん}の{勤務時間|きんむじかん}やシフトについて{話|はな}し、{職場|しょくば}でよく{使|つか}われるシフトやフルタイム、パートタイムの{言葉|ことば}がわかるようになります。',
   'B1', reading, conv, tags=['arbete', 'arbetstid'],
   factSources=[('Man ska i regel ha minst elva timmars sammanhängande ledighet under varje period om 24 timmar. Kollektivavtal kan ersätta många av reglerna.', 'Arbetstidslagen (1982:673), 13 §', 'årligen'),
                ('Ersättning för obekväm arbetstid regleras i kollektivavtal, inte i lag.', 'Arbetsmiljöverket: Arbetstider', 'årligen')])
