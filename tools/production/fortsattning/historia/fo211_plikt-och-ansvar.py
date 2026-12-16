import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.anständig.1', examples=[{'sv': 'Alla ska bli behandlade på ett anständigt sätt.', 'ja': '{誰|だれ}もがきちんと{扱|あつか}われるべきです。'},
    {'sv': 'Han hade anständiga kläder på mötet.', 'ja': '{彼|かれ}は{会議|かいぎ}にきちんとした{服|ふく}を{着|き}ていきました。'}])

reading = ('Att göra sin plikt', [
 'Moralfilosofi är den del av filosofin som studerar frågor om rätt och fel. En viktig fråga är varför en handling är omoralisk. Är det för att den får dåliga följder, eller för att den bryter mot en plikt?',
 'Filosofen Immanuel Kant menade att vi har plikter som alltid gäller, till exempel att inte ljuga och att hålla sitt löfte. Enligt Kant ska man göra det som är rätt av pliktkänsla, inte för att man vinner något på det.',
 'Andra filosofer menar att man måste se på följderna. Den som inte tänker på vad som kan hända är ansvarslös. Att ta ansvar betyder då att man tänker på hur ens handlingar påverkar andra.',
 'I alla tider har människor fördömt dem som gör andra orätt, till exempel genom att ljuga, stjäla eller använda våld. Samtidigt har man talat väl om den som är plikttrogen och gör sin plikt även när det är svårt.',
 'Många tycker i dag att det viktigaste är att vara en anständig människa: att vara ärlig, visa respekt och behandla andra som man själv vill bli behandlad.',
 ], [
 ch('q1', 'detail', 'Vad studerar moralfilosofi?', ['Frågor om rätt och fel', 'Hur man bygger hus', 'Stjärnor och planeter', 'Gamla språk'],
    'Moralfilosofi är den del av filosofin som studerar frågor om rätt och fel.',
    '{倫理学|りんりがく}は、{善悪|ぜんあく}についての{問|と}いを{研究|けんきゅう}する{哲学|てつがく}の{一分野|いちぶんや}です。'),
 ch('q2', 'usage', 'Vad betyder det att göra något av pliktkänsla?', ['Man gör det för att man känner att man måste', 'Man gör det för att få pengar', 'Man gör det för att det är roligt', 'Man gör det av misstag'],
    'Enligt Kant ska man göra det som är rätt av pliktkänsla, inte för att man vinner något på det.',
    '「av pliktkänsla」は、{得|とく}をするためではなく、するべきだという{気持|きも}ちからするという{意味|いみ}です。'),
 tf('q3', 'detail', 'Kant menade att man ska göra rätt för att vinna något på det.', False,
    'Enligt Kant ska man göra det som är rätt av pliktkänsla, inte för att man vinner något på det.',
    'カントは、{得|とく}をするためではなく{義務感|ぎむかん}から{正|ただ}しいことをするべきだと{考|かんが}えました。'),
 ch('q4', 'inference', 'Hur beter sig en ansvarslös person enligt texten?', ['Hen tänker inte på vad som kan hända', 'Hen håller alltid sitt löfte', 'Hen gör alltid sin plikt', 'Hen studerar moralfilosofi'],
    'Den som inte tänker på vad som kan hända är ansvarslös.',
    '{何|なに}が{起|お}こりうるかを{考|かんが}えない{人|ひと}は{無責任|むせきにん}です。'),
 tf('q5', 'inference', 'Att vara anständig handlar om hur man behandlar andra.', True,
    'Många tycker i dag att det viktigaste är att vara en anständig människa: att vara ärlig, visa respekt och behandla andra som man själv vill bli behandlad.',
    'きちんとした{人|ひと}であるとは、{正直|しょうじき}で、{他人|たにん}を{尊重|そんちょう}し、{自分|じぶん}がされたいように{他人|たにん}に{接|せっ}することです。'),
 ])
conv = ('Ni pratar om plikt, ansvar och vad som gör en handling rätt.',
 ['Är det alltid fel att ljuga, eller kan det ibland vara rätt?', 'När har du gjort något bara av pliktkänsla?',
  'Vad betyder det för dig att ta ansvar?', 'Vad är en anständig människa i ditt land?'])
fo(211, 'plikt-och-ansvar', 'Plikt och ansvar', '{義務|ぎむ}と{責任|せきにん}',
   'Lär dig förklara två sätt att avgöra om en handling är rätt eller fel och resonera om plikt och ansvar i vardagen.',
   '{行動|こうどう}が{正|ただ}しいか{間違|まちが}っているかを{判断|はんだん}する{二|ふた}つの{考|かんが}え{方|かた}を{説明|せつめい}し、{日常|にちじょう}の{義務|ぎむ}と{責任|せきにん}について{論|ろん}じられるようになります。',
   'B2', reading, conv, tags=['historia', 'filosofi', 'etik'],
   factSources=[('Immanuel Kant (1724–1804) menade att moraliska plikter, som att inte ljuga och att hålla löften, gäller villkorslöst och att en handling har moraliskt värde när den görs av plikt.', 'Nationalencyklopedin, artikeln Immanuel Kant; Stanford Encyclopedia of Philosophy, Kant’s Moral Philosophy', 'aldrig')])
