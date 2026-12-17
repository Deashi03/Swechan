import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.erövra.1', frame={'subject': 'Soldaterna', 'complement': 'borgen'}, examples=[
 {'sv': 'Soldaterna erövrade borgen efter flera månader.', 'ja': '{兵士|へいし}たちは{数|すう}か{月|げつ}{後|ご}に{城|しろ}を{攻|せ}め{落|お}としました。'},
 {'sv': 'Landet erövrades av grannlandet.', 'ja': 'その{国|くに}は{隣|となり}の{国|くに}に{征服|せいふく}されました。'}])
fix('s.erövra.2', defSv='Få något genom att arbeta hårt, till exempel ett pris eller en plats.')
fix('s.osmansk.1', examples=[
 {'sv': 'Det osmanska riket var mycket stort på 1500-talet.', 'ja': 'オスマン{帝国|ていこく}は16{世紀|せいき}にとても{大|おお}きくなりました。'},
 {'sv': 'De osmanska soldaterna kom ända fram till Wien.', 'ja': 'オスマンの{兵士|へいし}たちはウィーンまで{迫|せま}りました。'}])

reading = ('Kalifernas rike', [
 'När profeten Muhammed dog år 632 behövde muslimerna en ny ledare. De valde Abu Bakr, som blev den första kalifen. Ordet kalif betyder efterträdare. Alla höll inte med om valet, och senare blev det en splittring bland muslimerna.',
 'Under de första kaliferna erövrade arabiska soldater stora områden. Snart var kalifatet ett av de största rikena i världen. Det delades in i provinser, och varje provins hade en guvernör som samlade in skatt till kalifen.',
 'År 661 tog umayyaderna makten. Det var den första dynastin av kalifer, och huvudstaden blev Damaskus. År 750 tog en ny dynasti över, abbasiderna. De byggde en ny huvudstad, Bagdad, med stora palats, marknader och bibliotek. Överallt i riket byggdes moskéer, ofta med en hög minaret som syntes på långt håll.',
 'Tiden under abbasiderna kallas ofta islams guldålder. Handeln var stor, och många lärda arbetade i Bagdad. Människor som inte var muslimer kunde ofta leva i kalifatet om de betalade en särskild skatt, men de hade inte samma rättigheter som muslimerna.',
 'Efter en tid blev kalifernas makt svagare. Det blev strider om makten, och kalifatet föll sönder i flera mindre riken. Senare blev det osmanska riket den största muslimska staten. De osmanska sultanerna styrde från Istanbul ända fram till år 1922.',
 ], [
 ch('q1', 'detail', 'Vad betyder ordet kalif?', ['Efterträdare', 'Kung', 'Profet', 'Lärd'],
    'Ordet kalif betyder efterträdare.',
    '「カリフ」は「{後継者|こうけいしゃ}」という{意味|いみ}です。'),
 ch('q2', 'detail', 'Vad gjorde guvernören i en provins?', ['Samlade in skatt till kalifen', 'Skrev av Koranen', 'Byggde palats åt sig själv', 'Valde en ny kalif'],
    'Det delades in i provinser, och varje provins hade en guvernör som samlade in skatt till kalifen.',
    '{総督|そうとく}は、カリフのために{税|ぜい}を{集|あつ}めました。'),
 ch('q3', 'usage', 'Vad är en minaret?', ['Ett högt torn som hör till en moské', 'Ett stort palats', 'En marknad i Bagdad', 'En titel för en kung'],
    'Överallt i riket byggdes moskéer, ofta med en hög minaret som syntes på långt håll.',
    'ミナレットは、モスクに{付|つ}いている{高|たか}い{塔|とう}です。'),
 tf('q4', 'inference', 'De som inte var muslimer hade samma rättigheter som muslimerna i kalifatet.', False,
    'Människor som inte var muslimer kunde ofta leva i kalifatet om de betalade en särskild skatt, men de hade inte samma rättigheter som muslimerna.',
    'ムスリムでない{人|ひと}たちは{特別|とくべつ}な{税|ぜい}を{払|はら}えば{暮|く}らせましたが、ムスリムと{同|おな}じ{権利|けんり}はありませんでした。'),
 tf('q5', 'detail', 'Det osmanska riket fanns kvar till 1900-talet.', True,
    'De osmanska sultanerna styrde från Istanbul ända fram till år 1922.',
    'オスマンのスルタンたちは1922{年|ねん}までイスタンブールから{国|くに}を{治|おさ}めました。'),
 ])
conv = ('Ni pratar om kalifaten och om stora riken i historien.',
 ['Varför tror du att det var svårt att styra ett så stort rike?', 'Vad behöver en huvudstad för att bli ett centrum för kunskap?',
  'Känner du till någon annan dynasti i historien, till exempel i Japan?', 'Har du sett en moské? Hur såg den ut?'])
fo(258, 'kalifaten', 'Kalifaten', 'カリフ{国|こく}',
   'Lär dig berätta om kalifaten, islams guldålder och det osmanska riket.',
   'カリフ{国|こく}、イスラムの{黄金時代|おうごんじだい}、そしてオスマン{帝国|ていこく}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['historia', 'religion', 'islam'],
   factSources=[
    ('Abu Bakr valdes till den förste kalifen efter Muhammeds död 632. Ordet kalif (arab. khalifa) betyder efterträdare.', 'Nationalencyklopedin, uppslagsordet kalif', 'aldrig'),
    ('Umayyaderna styrde kalifatet från Damaskus 661–750. Abbasiderna tog makten 750 och grundade Bagdad 762.', 'Nationalencyklopedin, uppslagsorden umayyader och abbasider', 'aldrig'),
    ('Judar och kristna (dhimmi) fick utöva sin religion mot att betala en särskild skatt, men hade inte samma rättigheter som muslimer.', 'Nationalencyklopedin, uppslagsordet dhimmi', 'aldrig'),
    ('Det osmanska riket upphörde 1922 och kalifatet avskaffades 1924.', 'Nationalencyklopedin, uppslagsordet Osmanska riket', 'aldrig')])
