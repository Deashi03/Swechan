import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Nyheter om säkerhet från kommunen', [
 'Hej alla som bor i kommunen! Här kommer höstens nyheter från vår medborgarservice. Har du frågor kan du alltid ringa oss eller komma förbi.',
 'Förra månaden brann det i ett flerbostadshus i centrum. Räddningsinsatsen tog fyra timmar. Två rökdykare gick in i huset och hjälpte en äldre man ut. Ingen blev skadad. Men trapphuset var fullt av cyklar, och det gjorde arbetet svårare. Kom ihåg att trapphuset är en utrymningsväg!',
 'Nästa vecka har skolorna och biblioteket brandövning. Titta gärna var närmaste nödutgång är nästa gång du är i en offentlig byggnad.',
 'Sommaren var torr, och det var eldningsförbud i flera veckor. Tack till alla som inte grillade i skogen!',
 'Hesa Fredrik testas fyra gånger om året, klockan tre på eftermiddagen. Hör du sirenen en annan gång är det på riktigt. Gå då inomhus, stäng fönstren och lyssna på radio. Där kommer ett VMA som berättar vad som har hänt. Tänk också på din krisberedskap: har du vatten, mat och en radio som går på batteri hemma?'],
 [ch('q1', 'detail', 'Hur länge pågick räddningsinsatsen i centrum?', ['Fyra timmar', 'En hel natt', 'Två dagar', 'En halvtimme'],
     'Räddningsinsatsen tog fyra timmar.', '{救助|きゅうじょ}・{消火活動|しょうかかつどう}は4{時間|じかん}かかりました。'),
  tf('q2', 'inference', 'Cyklarna i trapphuset gjorde det svårare för rökdykarna.', True,
     'Men trapphuset var fullt av cyklar, och det gjorde arbetet svårare.', '{階段|かいだん}に{自転車|じてんしゃ}がたくさんあったので、{消防士|しょうぼうし}の{活動|かつどう}が{難|むずか}しくなりました。'),
  ch('q3', 'usage', 'Vad ska man göra om man hör Hesa Fredrik vid en annan tid än testet?', ['Gå inomhus och lyssna på radio.', 'Gå ut på gatan.', 'Ringa kommunen.', 'Öppna alla fönster.'],
     'Gå då inomhus, stäng fönstren och lyssna på radio.', 'テスト{以外|いがい}のときにサイレンが{鳴|な}ったら、{屋内|おくない}に{入|はい}り、{窓|まど}を{閉|し}めてラジオを{聞|き}きます。'),
  tf('q4', 'detail', 'Det var eldningsförbud hela vintern.', False,
     'Sommaren var torr, och det var eldningsförbud i flera veckor.', 'たき{火|び}が{禁止|きんし}されたのは{冬|ふゆ}ではなく、{乾燥|かんそう}した{夏|なつ}の{数週間|すうしゅうかん}です。'),
  ch('q5', 'detail', 'Vad hör till krisberedskap enligt texten?', ['Vatten, mat och en radio som går på batteri', 'En cykel i trapphuset', 'En grill i skogen', 'Ett bokmärke för kommunens webbplats'],
     'Tänk också på din krisberedskap: har du vatten, mat och en radio som går på batteri hemma?', '{危機|きき}への{備|そな}えとして、{水|みず}、{食料|しょくりょう}、{電池式|でんちしき}のラジオを{家|いえ}に{用意|ようい}しておくとよいと{書|か}いてあります。')])
conv = ('Du pratar med en granne om brand och säkerhet där ni bor.',
 ['Vet du var utrymningsvägarna finns där du bor och arbetar?', 'Har du varit med om en brandövning? Hur gick det till?',
  'Vad har du hemma om elen försvinner i flera dagar?', 'Hur varnar man människor för en stor fara i Japan?'])
v4(31, 'raddningstjanst', 'Räddningstjänst', '{消防|しょうぼう}・{救助|きゅうじょ}サービス',
   'Lär dig förstå information om brand och säkerhet från kommunen och vad du ska göra när sirenerna går.',
   '{自治体|じちたい}からの{火事|かじ}や{安全|あんぜん}についての{情報|じょうほう}を{理解|りかい}し、サイレンが{鳴|な}ったときにどうすればいいかがわかるようになります。',
   'B2', reading, conv, tags=['samhälle', 'räddningstjänst', 'säkerhet'])
