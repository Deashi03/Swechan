import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.tiokrona.1', examples=[{'sv': 'Tiokronan är lite tyngre än femkronan.', 'ja': '10クローナ{硬貨|こうか}は5クローナ{硬貨|こうか}より{少|すこ}し{重|おも}いです。'}])
reading = ('Leos spargris', [
 'Leo har sparat pengar i sin spargris i tre år. I dag ska han räkna dem. Han tar ut alla mynt och sedlar och lägger dem på bordet.',
 'Det är mest småpengar: många enkronor och femkronor, och några tiokronor. Femkronan och tiokronan har samma färg som guld, och tiokronan är lite tyngre.',
 'Det finns också några sedlar. Farmor har gett honom en tjugolapp varje födelsedag, och en gång fick han en hundralapp. På sedlarna finns bilder av kända svenskar.',
 'Längst ner ligger en gammal femhundralapp. Den hittade farmor i en låda och gav till honom. – Den är tyvärr ogiltig, säger Erik. Riksbanken har bytt ut sedlarna. Men man kan kanske lösa in den hos Riksbanken.',
 'Leo räknar till 843 kronor. Han vill köpa en ny cykel, men det räcker inte. Han måste spara ett år till.',
 'Aiko ger honom en portmonnä i present. Mynten lägger han i myntfacket och sedlarna bredvid.'],
 [ch('q1', 'detail', 'Hur länge har Leo sparat?', ['I tre år', 'I ett år', 'I en månad', 'I tio år'],
     'Leo har sparat pengar i sin spargris i tre år.', 'レオは{三年間|さんねんかん}、{豚|ぶた}の{貯金箱|ちょきんばこ}にお{金|かね}をためてきました。'),
  ch('q2', 'usage', 'Vad är en tjugolapp?', ['En sedel som är värd tjugo kronor', 'Ett mynt som är värt tjugo kronor', 'Tjugo enkronor', 'En lapp med tjugo namn'],
     'Farmor har gett honom en tjugolapp varje födelsedag, och en gång fick han en hundralapp.', '「tjugolapp」は20クローナのお{札|さつ}のくだけた{言|い}い{方|かた}です。「lapp」はお{札|さつ}のことです。'),
  tf('q3', 'detail', 'Femkronan är tyngre än tiokronan.', False,
     'Femkronan och tiokronan har samma färg som guld, och tiokronan är lite tyngre.', '10クローナ{硬貨|こうか}のほうが{少|すこ}し{重|おも}いです。'),
  tf('q4', 'detail', 'Den gamla femhundralappen går att betala med i affären.', False,
     '– Den är tyvärr ogiltig, säger Erik.', '{古|ふる}い500クローナ{札|さつ}は、もう{使|つか}えません。'),
  tf('q5', 'inference', 'Leo har tillräckligt med pengar för en ny cykel.', False,
     'Han vill köpa en ny cykel, men det räcker inte.', '843クローナでは{足|た}りないので、もう1{年|ねん}ためなければなりません。')])
conv = ('Ni pratar om sedlar och mynt: vilka som finns i Sverige och Japan, om ni använder kontanter och om ni sparade pengar som barn.',
 ['Vilka svenska mynt och sedlar har du sett?', 'Hade du en spargris när du var liten?', 'Har du småpengar i plånboken just nu?', 'Vilka bilder finns på japanska sedlar?'])
v3(50, 'sedlar-och-mynt', 'Sedlar och mynt', '{紙幣|しへい}と{硬貨|こうか}',
   'Lär dig känna igen svenska sedlar och mynt, räkna kontanter och prata om att spara pengar och om gamla sedlar som inte gäller längre.',
   'スウェーデンのお{札|さつ}と{硬貨|こうか}を{見分|みわ}け、{現金|げんきん}を{数|かぞ}え、お{金|かね}をためることや、もう{使|つか}えない{古|ふる}いお{札|さつ}について{話|はな}せるようになります。',
   'A2', reading, conv, tags=['handel', 'pengar'],
   factSources=[{'text': 'Femkronan och tiokronan är gjorda av nordiskt guld (en guldfärgad legering); femkronan väger 6,10 g och tiokronan 6,60 g.', 'source': 'Riksbankens föreskrifter (2014:84) om nya mynt av valörerna en krona, två kronor och fem kronor; Wikipedia, ”Swedish krona” (10-kronan: nordiskt guld, 6,60 g)', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'På de svenska sedlarna finns porträtt av kända svenskar, till exempel Astrid Lindgren på 20-kronorssedeln och Greta Garbo på 100-kronorssedeln.', 'source': 'Riksbanken, ”Sedlar” (sedelserien från 2015–2016)', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Riksbanken löser in ogiltiga svenska sedlar mot en avgift. Från 1 juli 2027 löser Riksbanken inte in sedlar som har varit ogiltiga i mer än tio år.', 'source': 'Riksbanken, ”Att lösa in ogiltiga sedlar” och pressmeddelandet ”Möjligheten att lösa in ogiltiga sedlar upphör 1 juli 2027” (2026)', 'checked': '2026-12-02', 'recheck': 'årligen'}])
