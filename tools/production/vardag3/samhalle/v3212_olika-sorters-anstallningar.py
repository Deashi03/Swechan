import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.anställningsform.1', explanation={'sv': 'Anställningsform betyder sorten av anställning. I Sverige är huvudregeln att en anställning gäller tills vidare, utan slutdatum. Andra anställningsformer, till exempel en anställning för en viss tid eller en provanställning, måste arbetsgivaren och den anställda komma överens om.',
 'ja': '「anställningsform」は{雇用|こよう}の{種類|しゅるい}のことです。スウェーデンでは、{終|お}わりの{日|ひ}がなく、{期間|きかん}の{定|さだ}めのない{雇用|こよう}が{原則|げんそく}です。{一定|いってい}の{期間|きかん}だけの{雇用|こよう}や{試用期間|しようきかん}などの{他|ほか}の{雇用形態|こようけいたい}は、{雇用主|こようぬし}と{従業員|じゅうぎょういん}が{合意|ごうい}して{決|き}めなければなりません。'})
reading = ('Fem kollegor, fem anställningsformer', [
 'På en vårdcentral i Gävle arbetar många personer, men alla har inte samma anställningsform. Huvudregeln i lagen om anställningsskydd är att en anställning gäller tills vidare. Andra anställningsformer måste man komma överens om.',
 'Anna har arbetat där i femton år och har en tillsvidareanställning. Många säger att hon har en fast anställning. Hon har ett starkt anställningsskydd och jobbar heltid. Simon började i januari på en provanställning. En provanställning får vara högst sex månader. Om ingen säger något innan den slutar, blir den en tillsvidareanställning.',
 'Maria har ett vikariat. Hon är vikarie för en sjuksköterska som är föräldraledig i ett år, så hennes anställning är tidsbegränsad. Johan är student och har en visstidsanställning som sommarjobb. Han är också timanställd och jobbar några kvällar när det behövs.',
 'Lisa jobbar deltid. Hennes sysselsättningsgrad är 80 procent, eftersom hon vill ha mer tid med sina barn. På fredagarna är hon ledig.',
 'Ibland räcker inte personalen till. Då hyr vårdcentralen in en läkare från ett bemanningsföretag. Läkaren som de hyr in är anställd av bemanningsföretaget, inte av vårdcentralen.'],
 [ch('q1', 'detail', 'Vilken anställningsform har Anna?', ['Tillsvidareanställning', 'Vikariat', 'Provanställning', 'Hon jobbar via ett bemanningsföretag'],
     'Anna har arbetat där i femton år och har en tillsvidareanställning.', 'アンナは{期間|きかん}の{定|さだ}めのない{雇用|こよう}です。'),
  ch('q2', 'detail', 'Hur länge får en provanställning vara?', ['Högst sex månader', 'Högst ett år', 'Högst två veckor', 'Hur länge som helst'],
     'En provanställning får vara högst sex månader.', '{試用期間|しようきかん}は{最長|さいちょう}6か{月|げつ}です。'),
  ch('q3', 'usage', 'Varför är Marias anställning tidsbegränsad?', ['Hon är vikarie för någon som är föräldraledig.', 'Hon är student.', 'Hon jobbar deltid.', 'Hon jobbar via ett bemanningsföretag.'],
     'Hon är vikarie för en sjuksköterska som är föräldraledig i ett år, så hennes anställning är tidsbegränsad.', '{育児休業中|いくじきゅうぎょうちゅう}の{看護師|かんごし}の{代|か}わりに{働|はたら}いているからです。'),
  tf('q4', 'detail', 'Läkaren som vårdcentralen hyr in är anställd av vårdcentralen.', False,
     'Läkaren som de hyr in är anställd av bemanningsföretaget, inte av vårdcentralen.', 'その{医師|いし}の{雇用主|こようぬし}は{人材派遣会社|じんざいはけんがいしゃ}です。'),
  tf('q5', 'inference', 'Lisa arbetar färre timmar än Anna.', True,
     'Hennes sysselsättningsgrad är 80 procent, eftersom hon vill ha mer tid med sina barn.', 'アンナはフルタイムで、リサは80パーセントで{働|はたら}いています。')])
conv = ('Ni pratar om olika anställningsformer och om för- och nackdelar med dem.',
 ['Vilka anställningsformer finns i ditt land?', 'Vad är bra och dåligt med att vara timanställd?',
  'Skulle du hellre jobba heltid eller deltid? Varför?', 'Har du någon gång varit vikarie eller haft ett sommarjobb?'])
v3(212, 'olika-sorters-anstallningar', 'Olika sorters anställningar', 'いろいろな{雇用形態|こようけいたい}',
   'Lär dig förstå vilka sorters anställningar som finns i Sverige och vad de betyder för hur länge och hur mycket du arbetar.',
   'スウェーデンにどんな{雇用|こよう}の{種類|しゅるい}があるか、そしてそれが{働|はたら}く{期間|きかん}や{時間|じかん}にとってどんな{意味|いみ}を{持|も}つかがわかるようになります。',
   'B2', reading, conv, tags=['vardag', 'arbete', 'anställning'],
   factSources=[('Tillsvidareanställning är huvudregeln; en provanställning får vara högst sex månader och övergår annars i en tillsvidareanställning.', 'Lagen (1982:80) om anställningsskydd 4 och 6 §§', 'årligen')])
