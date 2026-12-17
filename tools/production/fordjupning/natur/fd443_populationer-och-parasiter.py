import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.massförökning.1', examples=[
 {'sv': 'Efter den varma sommaren blev det massförökning av insekter i skogen.', 'ja': '{暑|あつ}い{夏|なつ}のあと、{森|もり}で{昆虫|こんちゅう}が{大発生|だいはっせい}しました。'},
 {'sv': 'Under lämmelår blir det massförökning av lämlar i fjällen.', 'ja': 'レミングの{大発生|だいはっせい}の{年|とし}には、{山|やま}でレミングが{大量|たいりょう}に{増|ふ}えます。'}],
 explanation={'sv': 'Massförökning betyder att en art förökar sig så mycket att den plötsligt finns överallt. Det händer ofta med insekter och smågnagare när vädret är bra och maten räcker. En massförökning kan göra stor skada, till exempel när små skalbaggar dödar granar eller när insekter äter upp bladen på träden.',
  'ja': '「massförökning」は、ある{種|しゅ}がとても{多|おお}く{繁殖|はんしょく}して、{突然|とつぜん}どこにでもいるようになることです。{天気|てんき}がよく{食|た}べ{物|もの}が{十分|じゅうぶん}にあるとき、{昆虫|こんちゅう}や{小|ちい}さなネズミの{仲間|なかま}によく{起|お}こります。{小|ちい}さな{甲虫|こうちゅう}がトウヒを{枯|か}らしたり、{昆虫|こんちゅう}が{木|き}の{葉|は}を{食|た}べ{尽|つ}くしたりして、{大|おお}きな{被害|ひがい}が{出|で}ることがあります。'})
reading = ('Varför ändras antalet djur?', [
 'Antalet djur av en art är sällan detsamma från år till år. Hur många individer det finns på en viss yta kallas populationstäthet. Den kan öka och minska mycket, och forskarna försöker förstå varför.',
 'Varje område har en bärförmåga, alltså ett största antal djur som det kan ge mat och plats åt under lång tid. Om en population blir större än bärförmågan räcker inte maten. Då dör fler djur, eller färre ungar föds, och populationen minskar igen. Det som tar slut först kallas den begränsande faktorn. För en växt i öknen är det oftast vatten, och för många djur är det maten.',
 'Även rovdjur kan begränsa en population. I den svenska skogen jagar lodjuret skogsharen. När det finns många harar får lodjuren gott om mat och fler ungar. Efter några år finns det så många lodjur att antalet harar minskar, och sedan minskar också lodjuren. I trädgårdar jagar sparvhöken småfåglar på samma sätt.',
 'Ibland blir en art plötsligt mycket talrik. En sådan massförökning händer ofta med insekter när vädret är bra. Ett känt exempel är granbarkborren, en liten skalbagge som gräver gångar under barken på granar. Efter stormar och varma, torra somrar kan granbarkborrarna döda stora skogar.',
 'Parasiter lever på eller i andra djur och tar näring från dem. Huvudlusen lever i håret på människor och suger blod. Iglar lever oftast i vatten, och många av dem suger blod från fiskar eller andra djur. Bandmasken lever i tarmen och kan bli flera meter lång. När populationstätheten är hög sprids parasiter och sjukdomar lättare, eftersom djuren lever nära varandra.'],
 [ch('q1', 'usage', 'Vad kallas det största antal djur som ett område kan ge mat åt under lång tid?', ['Bärförmåga', 'Populationstäthet', 'Massförökning', 'Begränsande faktor'],
     'Varje område har en bärförmåga, alltså ett största antal djur som det kan ge mat och plats åt under lång tid.', 'ある{地域|ちいき}が{長期間|ちょうきかん}{支|ささ}えられる{最大|さいだい}の{数|かず}を「bärförmåga（{環境収容力|かんきょうしゅうようりょく}）」と{言|い}います。'),
  ch('q2', 'detail', 'Vad är oftast den begränsande faktorn för en växt i öknen?', ['Vatten', 'Ljus', 'Plats', 'Fiender'],
     'För en växt i öknen är det oftast vatten, och för många djur är det maten.', '{砂漠|さばく}の{植物|しょくぶつ}にとって、{制限要因|せいげんよういん}はたいてい{水|みず}です。'),
  tf('q3', 'inference', 'När antalet harar ökar får lodjuren fler ungar.', True,
     'När det finns många harar får lodjuren gott om mat och fler ungar.', 'ウサギが{多|おお}いと、オオヤマネコは{食|た}べ{物|もの}が{十分|じゅうぶん}にあり、{子|こ}を{多|おお}く{産|う}みます。'),
  ch('q4', 'detail', 'När kan granbarkborrarna döda stora skogar?', ['Efter stormar och varma, torra somrar', 'Efter en kall vinter', 'När det regnar mycket', 'När det finns många lodjur'],
     'Efter stormar och varma, torra somrar kan granbarkborrarna döda stora skogar.', '{嵐|あらし}のあとや、{暑|あつ}くて{乾|かわ}いた{夏|なつ}のあとに、ヤツバキクイムシが{広|ひろ}い{森|もり}を{枯|か}らすことがあります。'),
  tf('q5', 'detail', 'Bandmasken lever i håret på människor.', False,
     'Bandmasken lever i tarmen och kan bli flera meter lång.', 'サナダムシは{腸|ちょう}の{中|なか}にすんでいます。{髪|かみ}にすむのはアタマジラミです。')])
conv = ('Ni pratar om djur, populationer och parasiter.',
 ['Har du märkt att det finns fler eller färre av något djur vissa år, till exempel myggor eller fåglar?', 'Vad tycker du om att man skjuter rovdjur för att skydda andra djur?',
  'Har du varit med om huvudlöss i en skola eller på en förskola?', 'Vilka parasiter tror du är vanligast i Japan?'])
fd(443, 'populationer-och-parasiter', 'Populationer och parasiter', '{個体群|こたいぐん}と{寄生虫|きせいちゅう}',
   'Lär dig förklara varför antalet djur av en art ökar och minskar, och hur parasiter lever på andra djur.',
   'ある{種|しゅ}の{動物|どうぶつ}の{数|かず}が{増|ふ}えたり{減|へ}ったりする{理由|りゆう}と、{寄生虫|きせいちゅう}がほかの{動物|どうぶつ}からどのように{生|い}きているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
