import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.hälla.1', defSv='Låta något flytande rinna ur en flaska, en kopp eller en kastrull.',
 defJa='{液体|えきたい}を、びんやカップ、{鍋|なべ}などから{流|なが}し{出|だ}す。')
reading = ('Att forma metall utan att smälta den', [
 'Det finns två huvudsakliga sätt att ge metall en form. Det ena är att smälta den och hälla den i en form. Det andra är att forma metallen när den är fast men varm. Det kallas smidning, och det är ett av människans äldsta hantverk.',
 'I en gammal smedja värms metallen i ässjan, en öppen eld där smeden blåser in luft så att kolen blir mycket heta. När en stång av järn har blivit röd och mjuk lägger smeden den på städet, ett tungt block av järn. Sedan slår han på den med hammaren tills den får rätt form. Så har smeder i tusentals år smitt yxor, knivar och spikar. I dag smider många hantverkare grindar, staket och ljusstakar av smidesjärn.',
 'Smidning gör metallen starkare än gjutning, eftersom slagen pressar ihop materialet. Därför smids många delar som måste tåla stora krafter, till exempel delar till bilar och verktyg. I industrin görs smidningen nästan alltid av stora maskiner som pressar metallen.',
 'Ett annat sätt att forma fast metall är att valsa den. Då går metallen mellan två tunga cylindrar som snurrar, ungefär som när man kavlar ut en deg. För varje gång blir metallen tunnare och längre.',
 'I ett stålverk gjuter man först stora block av stål. Ett sådant göt värms upp och skickas sedan in i ett valsverk. Valsverket kan vara hundratals meter långt, och det glödheta stålet åker genom flera par av cylindrar. Det som kommer ut i andra änden kan vara plåt till bilar, stänger till byggen eller spår till järnvägen.'],
 [ch('q1', 'detail', 'Var värms metallen i en gammal smedja?', ['I ässjan', 'I valsverket', 'På städet', 'I göten'],
     'I en gammal smedja värms metallen i ässjan, en öppen eld där smeden blåser in luft så att kolen blir mycket heta.', '{古|ふる}い{鍛冶場|かじば}では、{金属|きんぞく}は{火床|ほど}で{熱|ねっ}せられます。{火床|ほど}は{開|ひら}いた{火|ひ}で、{鍛冶屋|かじや}が{空気|くうき}を{送|おく}り{込|こ}んで{炭|すみ}をとても{熱|あつ}くします。'),
  tf('q2', 'detail', 'Vid smidning smälter man metallen först.', False,
     'Det andra är att forma metallen när den är fast men varm.', 'もう{一|ひと}つは、{金属|きんぞく}を{固体|こたい}のまま{熱|あつ}くして{形|かたち}を{作|つく}る{方法|ほうほう}です。'),
  ch('q3', 'usage', 'Vad gör man när man valsar metall?', ['Låter den gå mellan två cylindrar som snurrar', 'Slår på den med en hammare', 'Häller den i en form', 'Lägger den i ässjan'],
     'Då går metallen mellan två tunga cylindrar som snurrar, ungefär som när man kavlar ut en deg.', 'そのとき{金属|きんぞく}は、{回転|かいてん}する{二本|にほん}の{重|おも}いロールの{間|あいだ}を{通|とお}ります。ちょうどめん{棒|ぼう}で{生地|きじ}をのばすようなものです。'),
  ch('q4', 'inference', 'Varför smids många delar till bilar?', ['Smidning gör metallen starkare', 'Smidning är det billigaste sättet', 'Bilar får inte ha delar av gjutjärn', 'Smidningen görs alltid för hand'],
     'Smidning gör metallen starkare än gjutning, eftersom slagen pressar ihop materialet.', 'たたくことで{材料|ざいりょう}が{押|お}し{固|かた}められるので、{鍛造|たんぞう}は{鋳造|ちゅうぞう}よりも{金属|きんぞく}を{強|つよ}くします。'),
  tf('q5', 'inference', 'Ett göt är ett mellansteg innan stålet blir plåt eller stänger.', True,
     'Ett sådant göt värms upp och skickas sedan in i ett valsverk.', 'そのようなインゴットは{加熱|かねつ}されてから、{圧延|あつえん}{工場|こうじょう}に{送|おく}られます。')])
conv = ('Ni pratar om hantverk och industri med metall.',
 ['Har du sett en smed arbeta? Var?', 'Vilka saker av metall har du hemma som kanske är smidda?',
  'Skulle du vilja lära dig ett gammalt hantverk? Vilket?', 'Vilka kända hantverk med metall finns i Japan?'])
fd(254, 'smidning-och-valsning', 'Smidning och valsning', '{鍛造|たんぞう}と{圧延|あつえん}',
   'Lär dig förklara hur man formar metall genom smidning och valsning, och hur det skiljer sig från gjutning.',
   '{鍛造|たんぞう}と{圧延|あつえん}で{金属|きんぞく}の{形|かたち}をどう{作|つく}るか、そしてそれが{鋳造|ちゅうぞう}とどう{違|ちが}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'material'])
