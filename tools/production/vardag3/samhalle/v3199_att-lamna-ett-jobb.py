import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.avskeda.1', defSv='Låta en anställning ta slut direkt, för att den anställda har gjort något mycket allvarligt.',
    defJa='{従業員|じゅうぎょういん}がとても{重大|じゅうだい}なことをしたために、{雇用|こよう}をすぐに{終|お}わらせる（{懲戒解雇|ちょうかいかいこ}する）。',
    explanation={'sv': 'Att avskeda någon betyder att anställningen tar slut direkt, utan uppsägningstid. Det används oftast i passiv form: han blev avskedad. I vardagen använder många avskeda och säga upp som om de betydde samma sak, men i lagen är det stor skillnad mellan dem.',
                 'ja': '「avskeda」は、{解雇予告期間|かいこよこくきかん}なしで{雇用|こよう}をすぐに{終|お}わらせることです。たいてい「han blev avskedad（{彼|かれ}は{懲戒解雇|ちょうかいかいこ}された）」のように{受動態|じゅどうたい}で{使|つか}います。ふだんは「avskeda」と「säga upp」を{同|おな}じ{意味|いみ}のように{使|つか}う{人|ひと}が{多|おお}いですが、{法律|ほうりつ}では{大|おお}きな{違|ちが}いがあります。'})
fix('s.tjänstgöringsintyg.1', defSv='Ett papper från en arbetsgivare som visar hur länge man har arbetat där och vad man har gjort.')
reading = ('Att sluta och börja om', [
 'Det finns två sätt att lämna en anställning. Antingen säger man upp sig själv, eller så säger arbetsgivaren upp en. I båda fallen finns det en uppsägningstid. Den som säger upp sig har enligt lagen minst en månads uppsägningstid. När arbetsgivaren säger upp någon blir uppsägningstiden längre ju längre personen har varit anställd, upp till sex månader.',
 'Hiroshi arbetade på en fabrik i Luleå. I höstas fick fabriken färre beställningar, och det blev arbetsbrist. Företaget varslade trettio anställda. Arbetsgivaren följde turordningen, och Hiroshi, som bara hade jobbat där i två år, fick sin uppsägning i oktober.',
 '– Många tror att jag fick sparken för att jag hade gjort något fel, men så var det inte, säger Hiroshi. Det var arbetsbrist. Den som blir avskedad måste sluta direkt, men jag hade två månaders uppsägningstid.',
 'På sin sista arbetsdag fick Hiroshi ett tjänstgöringsintyg av sin chef. Eftersom fabriken hade kollektivavtal fick han hjälp att hitta ett nytt jobb. En person som ger råd hjälpte honom att fundera på vad han ville göra. Om fabriken behöver anställa igen, ska han också få frågan först.',
 'Hiroshi bestämde sig för att inte bara byta jobb, utan också byta yrke. Nu går han en utbildning till sjuksköterska. – Det var tungt att bli av med jobbet, men nu är jag glad att jag fick börja om, säger han.'],
 [ch('q1', 'detail', 'Hur lång uppsägningstid har man enligt lagen minst om man säger upp sig själv?', ['En månad', 'En vecka', 'Sex månader', 'Ingen alls'],
     'Den som säger upp sig har enligt lagen minst en månads uppsägningstid.', '{法律|ほうりつ}では{最低|さいてい}1か{月|げつ}です。'),
  ch('q2', 'inference', 'Varför fick Hiroshi sin uppsägning?', ['Det blev arbetsbrist på fabriken.', 'Han kom ofta för sent.', 'Han ville byta jobb.', 'Han hade tagit saker från fabriken.'],
     'I höstas fick fabriken färre beställningar, och det blev arbetsbrist.', '{注文|ちゅうもん}が{減|へ}って{仕事|しごと}が{不足|ふそく}したからです。'),
  ch('q3', 'detail', 'Vad gör Hiroshi nu?', ['Han går en utbildning till sjuksköterska.', 'Han arbetar kvar på fabriken.', 'Han har startat ett företag.', 'Han är vikarie på en skola.'],
     'Nu går han en utbildning till sjuksköterska.', '{看護師|かんごし}になるための{教育|きょういく}を{受|う}けています。'),
  tf('q4', 'usage', 'Hiroshi fick sparken för att han hade gjort något fel.', False,
     '– Många tror att jag fick sparken för att jag hade gjort något fel, men så var det inte, säger Hiroshi.', 'ヒロシは{何|なに}か{悪|わる}いことをしてクビになったのではなく、{仕事|しごと}の{不足|ふそく}で{解雇|かいこ}されました。'),
  tf('q5', 'inference', 'Hiroshi blev inte avskedad.', True,
     'Den som blir avskedad måste sluta direkt, men jag hade två månaders uppsägningstid.', '{懲戒解雇|ちょうかいかいこ}ではなく、{仕事|しごと}の{不足|ふそく}による{解雇|かいこ}でした。')])
conv = ('Ni pratar om att sluta på ett jobb och om att byta yrke.',
 ['Har du någon gång sagt upp dig? Hur kändes det?', 'Vad är skillnaden mellan att bli uppsagd och att få sparken?',
  'Skulle du kunna tänka dig att byta yrke? Till vilket?', 'Vad är viktigt att göra på sin sista arbetsdag?'])
v3(199, 'att-lamna-ett-jobb', 'Att lämna ett jobb', '{仕事|しごと}を{辞|や}めるとき',
   'Lär dig prata om hur en anställning tar slut i Sverige, vad som gäller vid arbetsbrist och vad du har rätt till när du slutar.',
   'スウェーデンで{雇用|こよう}がどのように{終|お}わるか、{仕事|しごと}が{不足|ふそく}したときのルール、{辞|や}めるときに{何|なに}を{受|う}けられるかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'arbete', 'anställning'],
   factSources=[('Uppsägningstiden är minst en månad och vid uppsägning från arbetsgivaren upp till sex månader beroende på anställningstiden; vid arbetsbrist gäller turordning och företrädesrätt till återanställning.', 'Lagen (1982:80) om anställningsskydd 11, 22 och 25 §§', 'årligen')])
