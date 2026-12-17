import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.trampa-i-klaveret.1', defSv='Säga eller göra något dumt som gör en situation pinsam, ofta utan att förstå det själv.')
fix('s.klavertramp.1', explanation={'sv': 'Ett klavertramp är när man säger något som inte passar utan att tänka, till exempel frågar en kvinna när barnet ska komma, fast hon inte väntar barn. Ordet kommer från uttrycket trampa i klaveret. Det är vanligt i tidningar när en politiker har sagt något dumt.',
 'ja': 'klavertramp は、よく{考|かんが}えずにその{場|ば}に{合|あ}わないことを{言|い}うことです。たとえば、{妊娠|にんしん}していない{女性|じょせい}に{出産|しゅっさん}はいつかと{聞|き}いてしまうようなことです。この{言葉|ことば}は trampa i klaveret という{表現|ひょうげん}から{来|き}ています。{政治家|せいじか}が{変|へん}なことを{言|い}ったときに、{新聞|しんぶん}でよく{使|つか}われます。'})
fix('s.fadäs.1', defSv='Ett pinsamt misstag, särskilt när man bryter mot en regel som alla känner till men ingen säger högt.',
    defJa='{気|き}まずい{失敗|しっぱい}。とくに、みんなが{知|し}っているのに{誰|だれ}も{口|くち}に{出|だ}さないルールを{破|やぶ}ってしまうこと。')
reading = ('Ett litet klavertramp', [
 'Yuki har bott i Sverige i två år. Hon har lärt sig att många problem mellan människor beror på kulturskillnader. Varje land har sina egna regler som ingen skriver ner.',
 'I Japan säger man ofta nej på ett indirekt sätt. När chefen frågade om Yuki kunde jobba på lördag svarade hon: – Det är lite svårt. Chefen trodde att hon menade ja. Svenskar är ofta mer frispråkiga och säger rakt ut vad de tycker.',
 'Yuki har också trampat i klaveret. En gång frågade hon en kollega när barnet skulle komma, men kollegan väntade inte barn. Det kändes mycket genant. Yuki var rädd att hon skulle tappa ansiktet inför hela gruppen.',
 'Men en annan kollega, Lars, räddade situationen. Han skrattade bort det och började prata om något annat. Yuki kände en stor tacksamhetsskuld till honom. Nästa dag tog hon med sig kaffe och bullar till Lars. Men hon ville inte låtsas att inget hade hänt, så hon sa förlåt till kollegan en gång till.',
 'En annan gång gav Yuki en present till en vän och sa, som man gör i Japan, att den inte var något speciellt. Vännen förstod inte varför hon ville ge bort något som inte var speciellt. Sådana små fadäser händer alla som bor i ett nytt land. Yuki tycker att det viktigaste är att man kan skratta åt sina klavertramp och lära sig något.'],
 [ch('q1', 'detail', 'Vad svarade Yuki när chefen frågade om hon kunde jobba på lördag?', ['Det är lite svårt.', 'Nej, det kan jag inte.', 'Ja, gärna.', 'Det går bra.'],
     'När chefen frågade om Yuki kunde jobba på lördag svarade hon: – Det är lite svårt.', '「ちょっと{難|むずか}しいです」と{答|こた}えました。'),
  ch('q2', 'inference', 'Varför trodde chefen att Yuki menade ja?', ['Hon sa nej på ett indirekt sätt.', 'Hon pratade för tyst.', 'Chefen var frispråkig.', 'Hon pratade japanska.'],
     'I Japan säger man ofta nej på ett indirekt sätt.', 'ユキが{遠回|とおまわ}しに{断|ことわ}ったので、{上司|じょうし}は「はい」の{意味|いみ}だと{思|おも}いました。'),
  tf('q3', 'detail', 'Kollegan som Yuki frågade väntade barn.', False,
     'En gång frågade hon en kollega när barnet skulle komma, men kollegan väntade inte barn.', 'その{同僚|どうりょう}は{妊娠|にんしん}していませんでした。'),
  ch('q4', 'usage', 'Hur räddade Lars situationen?', ['Han skrattade bort det och började prata om något annat.', 'Han blev arg på Yuki.', 'Han gick hem.', 'Han berättade för chefen.'],
     'Han skrattade bort det och började prata om något annat.', '{笑|わら}ってごまかし、ほかの{話|はなし}を{始|はじ}めました。'),
  tf('q5', 'inference', 'Yuki ville göra något tillbaka för Lars.', True,
     'Nästa dag tog hon med sig kaffe och bullar till Lars.', 'ユキはラーシュに{恩|おん}を{感|かん}じて、{次|つぎ}の{日|ひ}にコーヒーとパンを{持|も}って{行|い}きました。')])
conv = ('Ni pratar om missförstånd och pinsamma stunder mellan människor från olika kulturer.',
 ['Har du varit med om en kulturkrock? Vad hände?', 'Är du mer indirekt eller mer frispråkig när du säger nej?',
  'Har du trampat i klaveret någon gång? Hur räddade du situationen?', 'Vilka oskrivna regler i ditt land kan vara svåra för svenskar?'])
v3(20, 'klavertramp-och-pinsamma-stunder', 'Klavertramp och pinsamma stunder', '{失言|しつげん}と{気|き}まずい{瞬間|しゅんかん}',
   'Lär dig berätta om sociala misstag mellan kulturer, hur det känns när något blir pinsamt och hur man kan rädda en svår stund.',
   '{文化|ぶんか}の{違|ちが}いから{起|お}きる{人付|ひとづ}き{合|あ}いの{失敗|しっぱい}や、{気|き}まずくなったときの{気持|きも}ち、その{場|ば}をうまく{収|おさ}める{方法|ほうほう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'artighet', 'kultur'])
