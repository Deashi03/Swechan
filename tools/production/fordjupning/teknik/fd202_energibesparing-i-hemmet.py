import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Små och stora sätt att spara energi', [
 'Ett vanligt svenskt hushåll använder mycket energi till värme, varmt vatten och apparater. Energibesparing handlar om att använda mindre utan att leva sämre. En del åtgärder kostar mycket, som att byta fönster, medan andra bara handlar om vanor.',
 'Ett första steg är att leta efter energitjuvar. En gammal frys i källaren kan dra mer el än alla lampor i huset tillsammans. Om det har bildats mycket is i frysen, drar den ännu mer, så det lönar sig att avfrosta den med jämna mellanrum. Många apparater, som tv:n och datorn, står också i standbyläge dygnet runt och drar lite el hela tiden.',
 'När man köper en ny apparat är energimärkningen till stor hjälp. Den visar energiklassen på en skala från A till G och ofta hur många kilowattimmar apparaten använder per år. I tvättmaskinen och diskmaskinen kan man välja ett ekoprogram. Det tar längre tid men använder mindre el och vatten. Den som lufttorkar tvätten i stället för att använda torktumlaren sparar ännu mer.',
 'Varmt vatten kostar också energi. En snålspolande dusch släpper ut mindre vatten, och då behöver man värma mindre vatten.',
 'Hos många elnätsföretag beror en del av räkningen på när man använder elen. Med en effektavgift betalar man efter de timmar då man använde mest el. Därför lönar det sig att inte köra spisen, tvättmaskinen och laddningen av bilen samtidigt. Den som vill ha hjälp kan ringa kommunens energirådgivare. Rådgivningen är gratis, och rådgivaren arbetar inte för något företag som säljer något.'],
 [ch('q1', 'detail', 'Vad kan en gammal frys i källaren dra?', ['Mer el än alla lampor i huset', 'Mindre el än en lampa', 'Bara el i standbyläge', 'Lika mycket el som en dusch'],
     'En gammal frys i källaren kan dra mer el än alla lampor i huset tillsammans.', '{地下室|ちかしつ}の{古|ふる}い{冷凍庫|れいとうこ}は、{家|いえ}じゅうの{電灯|でんとう}を{合|あ}わせたより{多|おお}くの{電気|でんき}を{使|つか}うことがあります。'),
  tf('q2', 'detail', 'Ett ekoprogram går snabbare än ett vanligt program.', False,
     'Det tar längre tid men använder mindre el och vatten.', '{時間|じかん}は{長|なが}くかかりますが、{電気|でんき}と{水|みず}を{少|すこ}ししか{使|つか}いません。'),
  ch('q3', 'usage', 'Vad ska man göra om det har bildats mycket is i frysen?', ['Avfrosta den', 'Lufttorka den', 'Energimärka den', 'Sätta den i standbyläge'],
     'Om det har bildats mycket is i frysen, drar den ännu mer, så det lönar sig att avfrosta den med jämna mellanrum.', '{冷凍庫|れいとうこ}に{氷|こおり}がたくさんできると、さらに{電気|でんき}を{使|つか}うので、{定期的|ていきてき}に{霜|しも}を{取|と}るほうが{得|とく}です。'),
  ch('q4', 'inference', 'Hur kan man få en lägre effektavgift?', ['Genom att inte använda stora apparater samtidigt', 'Genom att köpa en större frys', 'Genom att duscha längre', 'Genom att ha tv:n i standbyläge'],
     'Därför lönar det sig att inte köra spisen, tvättmaskinen och laddningen av bilen samtidigt.', 'そのため、コンロ、{洗濯機|せんたくき}、{車|くるま}の{充電|じゅうでん}を{同時|どうじ}に{使|つか}わないほうが{得|とく}です。'),
  tf('q5', 'inference', 'En snålspolande dusch sparar både vatten och energi.', True,
     'En snålspolande dusch släpper ut mindre vatten, och då behöver man värma mindre vatten.', '{節水型|せっすいがた}のシャワーは{出|で}る{水|みず}が{少|すく}ないので、{温|あたた}める{水|みず}も{少|すく}なくてすみます。')])
conv = ('Ni pratar om hur man kan spara energi hemma.',
 ['Vilka energitjuvar tror du att det finns hemma hos dig?', 'Tittar du på energimärkningen när du köper något? Varför?',
  'Lufttorkar du tvätten, eller använder du torktumlare?', 'Vilken åtgärd för att spara energi är lättast att börja med, tycker du?'])
fd(202, 'energibesparing-i-hemmet', 'Energibesparing i hemmet', '{家庭|かてい}での{省|しょう}エネ',
   'Lär dig ge råd om hur man använder mindre el och varmt vatten hemma, och förklara hur effektavgiften påverkar räkningen.',
   '{家|いえ}で{電気|でんき}やお{湯|ゆ}を{節約|せつやく}する{方法|ほうほう}をアドバイスし、ピーク{料金|りょうきん}が{電気代|でんきだい}にどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'energi'])
