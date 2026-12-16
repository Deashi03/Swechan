import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.bedrägeri.1', usageNote={'sv': 'Bedrägeri är ett brott, och ordet används till exempel av polisen. Nätfiske är en sorts bedrägeri med falska mejl och sms.',
    'ja': '「bedrägeri」は{犯罪|はんざい}で、{警察|けいさつ}などが{使|つか}う{言葉|ことば}です。「nätfiske」は、にせのメールやSMSを{使|つか}う{詐欺|さぎ}の{一種|いっしゅ}です。'},
    synonyms=[{'senseId': 's.bluff.1', 'relation': 'related'}])
fix('s.rattfylleri.1', examples=[
    {'sv': 'Polisen stoppade honom och tror att det är rattfylleri.', 'ja': '{警察|けいさつ}は{彼|かれ}を{止|と}め、{飲酒運転|いんしゅうんてん}だと{考|かんが}えています。'},
    {'sv': 'Hon förlorade körkortet efter att ha åkt fast för rattfylleri.', 'ja': '{彼女|かのじょ}は{飲酒運転|いんしゅうんてん}で{捕|つか}まって、{免許|めんきょ}を{失|うしな}いました。'}])
reading = ('En vecka på polisstationen', [
 'På en vanlig polisstation i Sverige anmäler människor många olika brott varje vecka. Varje anmälan får en brottsrubricering. Här är några av de vanligaste brotten och vad som skiljer dem åt.',
 'Bedrägeri betyder att någon lurar en annan person för att få pengar, till exempel med ett falskt sms. Skadegörelse betyder att någon med avsikt förstör något som tillhör någon annan, till exempel krossar en ruta. Även klotter på en vägg eller ett tåg räknas som skadegörelse.',
 'Brott mot en person är ofta allvarligare. Misshandel betyder att någon slår eller skadar en annan människa så att det gör ont. Olaga hot betyder att någon säger att hen ska skada en annan person, så att den personen blir allvarligt rädd. Ofredande är mindre allvarligt, till exempel att knuffa någon eller ringa hela tiden mitt i natten.',
 'Många brott finns i en grov form. Om någon har använt ett vapen eller om skadan är mycket stor kan domstolen bedöma brottet som grovt, och då blir straffet hårdare. Det allvarligaste är när någon dödar en annan människa med uppsåt. Då är det mord eller, om brottet är mindre grovt, dråp.',
 'I trafiken är rattfylleri ett vanligt brott. Gränsen i Sverige är låg, så redan efter ett glas vin kan det vara rattfylleri att köra bil.'],
 [ch('q1', 'detail', 'Vad räknas klotter som?', ['Skadegörelse', 'Bedrägeri', 'Ofredande', 'Misshandel'],
     'Även klotter på en vägg eller ett tåg räknas som skadegörelse.', '{壁|かべ}や{電車|でんしゃ}への{落書|らくが}きは{器物損壊|きぶつそんかい}になります。'),
  tf('q2', 'detail', 'Ofredande är mer allvarligt än olaga hot.', False,
     'Ofredande är mindre allvarligt, till exempel att knuffa någon eller ringa hela tiden mitt i natten.', '{迷惑行為|めいわくこうい}は{脅迫|きょうはく}より{軽|かる}い{犯罪|はんざい}です。'),
  ch('q3', 'usage', 'Vilket brott är det när någon lurar en annan person för att få pengar?', ['Bedrägeri', 'Dråp', 'Rattfylleri', 'Skadegörelse'],
     'Bedrägeri betyder att någon lurar en annan person för att få pengar, till exempel med ett falskt sms.', 'お{金|かね}を{取|と}るために{人|ひと}をだますのは「bedrägeri（{詐欺|さぎ}）」です。'),
  tf('q4', 'inference', 'Om någon har använt en kniv vid en misshandel kan brottet bedömas som grovt.', True,
     'Om någon har använt ett vapen eller om skadan är mycket stor kan domstolen bedöma brottet som grovt, och då blir straffet hårdare.', '{武器|ぶき}を{使|つか}った{場合|ばあい}、{重大|じゅうだい}な{犯罪|はんざい}と{判断|はんだん}されることがあります。'),
  ch('q5', 'inference', 'Vad har mord och dråp gemensamt?', ['Någon har dödat en annan människa med uppsåt', 'Straffet är lika hårt', 'Någon har kört bil efter att ha druckit', 'Ingen har dött'],
     'Det allvarligaste är när någon dödar en annan människa med uppsåt.', 'どちらも、{故意|こい}に{人|ひと}を{殺|ころ}したことを{意味|いみ}します。')])
conv = ('Ni läser polisens lista över veckans anmälningar i er stad.',
 ['Vilka brott tror du är vanligast där du bor?', 'Hur kan man skydda sig mot bedrägeri på nätet?',
  'Är klotter konst eller brott? Varför?', 'Vad tycker du om att gränsen för rattfylleri är så låg i Sverige?'])
fo(189, 'vald-hot-och-andra-brott', 'Våld, hot och andra brott', '{暴力|ぼうりょく}・{脅迫|きょうはく}などの{犯罪|はんざい}',
   'Lär dig skilja mellan vanliga brott och förklara vad som gör ett brott grovt.',
   'よくある{犯罪|はんざい}を{区別|くべつ}し、どんなときに{犯罪|はんざい}が{重大|じゅうだい}とされるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'brott'])
