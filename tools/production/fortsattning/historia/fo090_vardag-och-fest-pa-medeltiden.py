import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.fäll.1', defSv='Ett mjukt skinn från ett djur med håret kvar, som man ligger på eller har över sig.',
    explanation={'sv': 'En fäll är ett skinn från ett djur, till exempel ett får, med håret kvar. Förr använde man fällar som täcken i sängen, eftersom de var mycket varma. I dag ser man fällar som mattor eller på stolar.',
    'ja': '「fäll」は、{羊|ひつじ}などの{動物|どうぶつ}の{毛|け}がついたままの{皮|かわ}です。とても{暖|あたた}かいので、{昔|むかし}はベッドの{掛|か}け{布団|ぶとん}として{使|つか}いました。{今|いま}では{敷物|しきもの}やいすの{上|うえ}に{置|お}くものとして{見|み}かけます。'})
fix('s.brunn.2', examples=[{'sv': 'Regnvattnet rinner ner i brunnen vid gatan.', 'ja': '{雨水|あまみず}は{道|みち}のそばの{排水口|はいすいこう}に{流|なが}れ{込|こ}みます。'}])

reading = ('Ljus, mat och fest', [
 'Under medeltiden var vardagen mörk och kall för de flesta. På vintern sov man under en fäll, ett skinn från ett får eller ett annat djur. På kvällen tände man talgljus, som var gjorda av fett från djur. De luktade illa, men andra ljus var för dyra för vanliga människor.',
 'Vatten hämtade man i en brunn eller i en sjö. Vattnet var inte alltid rent, och därför drack både barn och vuxna ofta svagdricka till maten. Den liknade öl men hade mycket lite alkohol.',
 'Kyrkan bestämde mycket av året. Det fanns många dagar av fasta, när man inte fick äta kött. Den längsta fastan var de 40 dagarna före påsk. Då åt man fisk i stället, om man hade råd.',
 'Men året hade också sina högtider. Efter skörden och vid jul kunde en hel by samlas till gille, där man åt och drack tillsammans. En spelman spelade till dans, och ibland kom gycklare som kastade bollar i luften eller gick på händerna.',
 'Livet var ändå kort för många. Barnadödligheten var mycket hög, och många barn dog av sjukdomar innan de hade fyllt fem år. Det var inte ovanligt att en familj förlorade flera barn.',
 ], [
 ch('q1', 'detail', 'Vad var talgljus gjorda av?', ['Fett från djur', 'Trä', 'Halm', 'Sten'],
    'På kvällen tände man talgljus, som var gjorda av fett från djur.',
    '{獣脂|じゅうし}ろうそくは{動物|どうぶつ}の{脂|あぶら}で{作|つく}られていました。'),
 ch('q2', 'usage', 'Vad betyder fasta i texten?', ['En tid när man inte fick äta vissa saker', 'En stor fest efter skörden', 'En resa till kyrkan', 'En dryck med lite alkohol'],
    'Det fanns många dagar av fasta, när man inte fick äta kött.',
    '「fasta」は、{宗教|しゅうきょう}の{理由|りゆう}で、たとえば{肉|にく}を{食|た}べない{期間|きかん}のことです。'),
 tf('q3', 'detail', 'Under fastan före påsk åt man fisk i stället för kött.', True,
    'Då åt man fisk i stället, om man hade råd.',
    '{復活祭|ふっかつさい}{前|まえ}の{断食|だんじき}{期間|きかん}には、{余裕|よゆう}があれば{肉|にく}の{代|か}わりに{魚|さかな}を{食|た}べました。'),
 ch('q4', 'inference', 'Varför drack många svagdricka i stället för vatten?', ['Vattnet var inte alltid rent', 'Svagdricka kostade inget', 'Kyrkan bestämde det', 'Det fanns inga brunnar'],
    'Vattnet var inte alltid rent, och därför drack både barn och vuxna ofta svagdricka till maten.',
    '{水|みず}がいつもきれいだとは{限|かぎ}らなかったので、{弱|よわ}いビールを{飲|の}みました。'),
 tf('q5', 'inference', 'På ett gille var man oftast ensam.', False,
    'Efter skörden och vid jul kunde en hel by samlas till gille, där man åt och drack tillsammans.',
    '{宴会|えんかい}には{村|むら}{中|じゅう}の{人|ひと}が{集|あつ}まり、みんなで{食|た}べたり{飲|の}んだりしました。'),
 ])
conv = ('Ni jämför vardag och fest på medeltiden med i dag.',
 ['Vad i medeltidens vardag skulle vara svårast för dig?', 'Vilka högtider firar man i ditt land, och hur?',
  'Finns det dagar av fasta i någon religion du känner till?', 'Varför tror du att barnadödligheten har sjunkit så mycket?'])
fo(90, 'vardag-och-fest-pa-medeltiden', 'Vardag och fest på medeltiden', '{中世|ちゅうせい}の{日常|にちじょう}と{祭|まつ}り',
   'Lär dig berätta hur människor levde, åt och firade under medeltiden, och jämföra det med livet i dag.',
   '{中世|ちゅうせい}の{人々|ひとびと}がどのように{暮|く}らし、{食|た}べ、{祝|いわ}っていたかを{説明|せつめい}し、{今|いま}の{生活|せいかつ}と{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'vardagsliv'],
   factSources=[('Under medeltiden var fastan före påsk 40 dagar lång; kött var förbjudet men fisk tillåten. Talgljus var vanliga, medan vaxljus var dyra och mest användes i kyrkan.', 'Nationalencyklopedin, artiklarna fasta och ljus', 'aldrig'),
    ('Barnadödligheten var mycket hög under medeltiden; många barn dog före fem års ålder.', 'Nationalencyklopedin, artikeln barnadödlighet', 'aldrig')])
