import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.EKG.1', usageNote={'sv': 'När läkaren ska lyssna på hjärtat hör hon hur det låter. Ett EKG mäter i stället hjärtats signaler med en apparat.',
    'ja': '{医者|いしゃ}が{心臓|しんぞう}の{音|おと}を{聴|き}く（lyssna på hjärtat）ときは、どんな{音|おと}がするかを{聞|き}きます。{心電図|しんでんず}は、{機械|きかい}で{心臓|しんぞう}の{信号|しんごう}を{測|はか}ります。'})
fix('s.svartna-för-ögonen.1', synonyms=[{'senseId': 's.omtöcknad.1', 'relation': 'related'}],
    usageNote={'sv': 'Yr och yrsel handlar om balansen, och det snurrar i huvudet är ett vardagligt sätt att säga samma sak. Vimmelkantig är lättare och lite lekfullt, svimfärdig betyder att man nästan svimmar, och svartna för ögonen betyder att allt blir mörkt en kort stund.',
               'ja': '「yr」と「yrsel」はバランスについての{言葉|ことば}で、「det snurrar i huvudet」は{同|おな}じことを{言|い}う{日常的|にちじょうてき}な{言|い}い{方|かた}です。「vimmelkantig」はもっと{軽|かる}く、{少|すこ}しふざけた{感|かん}じがあります。「svimfärdig」は{気|き}を{失|うしな}いそうなこと、「svartna för ögonen」は{少|すこ}しの{間|あいだ}{目|め}の{前|まえ}が{真|ま}っ{暗|くら}になることです。'})
fix('s.pipande-andning.1', defSv='När det låter som ett tunt pip när man andas, ofta vid ett astmaanfall.',
    defJa='{息|いき}をするときに{細|ほそ}い「ピー」という{音|おと}がすること。{喘息|ぜんそく}の{発作|ほっさ}のときによく{起|お}こる。')
fix('s.epileptiskt-anfall.1', defSv='Något som plötsligt händer när hjärnan sänder ut för starka signaler, så att man kan falla och rycka i kroppen.',
    defJa='{脳|のう}が{強|つよ}すぎる{信号|しんごう}を{出|だ}して、{突然|とつぜん}{倒|たお}れたり{体|からだ}がけいれんしたりすること。')
fix('s.Alzheimers-sjukdom.1', synonyms=[{'senseId': 's.glömska.1', 'relation': 'related'}, {'senseId': 's.glömsk.1', 'relation': 'related'}],
    usageNote={'sv': 'Demens är ett samlat namn för sjukdomar som gör att man glömmer och får svårt att tänka, och Alzheimers sjukdom är den vanligaste. Alla glömmer saker ibland, men vid Alzheimers sjukdom blir det hela tiden värre. Sjukdomen kan ge en funktionsnedsättning.',
               'ja': 'demens（{認知症|にんちしょう}）はもの{忘|わす}れがひどくなり、{考|かんが}えることが{難|むずか}しくなる{病気|びょうき}の{総称|そうしょう}で、アルツハイマー{病|びょう}はその{中|なか}でいちばん{多|おお}いものです。だれでもときどきもの{忘|わす}れをしますが、アルツハイマー{病|びょう}ではどんどん{悪|わる}くなります。この{病気|びょうき}によって{障害|しょうがい}（funktionsnedsättning）が{生|しょう}じることがあります。'})
fix('s.talsvårighet.1', synonyms=[{'senseId': 's.AKUT-testet.1', 'relation': 'related'}],
    examples=[{'sv': 'Plötsliga talsvårigheter kan vara ett tecken på en blodpropp i hjärnan.', 'ja': '{急|きゅう}にろれつが{回|まわ}らなくなるのは、{脳|のう}の{血栓|けっせん}のサインのことがあります。'},
              {'sv': 'Efter blodproppen hade han talsvårigheter länge.', 'ja': '{血栓|けっせん}の{後|あと}、{彼|かれ}は{長|なが}い{間|あいだ}、うまく{話|はな}せませんでした。'}],
    explanation={'sv': 'Talsvårigheter betyder att det är svårt att prata. Man kan prata otydligt, säga fel ord eller inte förstå vad andra säger. Om det kommer plötsligt kan det vara ett tecken på en blodpropp i hjärnan, och då ska man ringa 112. Talsvårigheter kan också finnas hos barn som behöver hjälp av en logoped.',
                 'ja': '「talsvårigheter」は、{話|はな}すのが{難|むずか}しいことです。ろれつが{回|まわ}らなかったり、{間違|まちが}った{言葉|ことば}を{言|い}ったり、{人|ひと}の{言|い}うことがわからなかったりします。{急|きゅう}に{起|お}こった{場合|ばあい}は{脳|のう}の{血栓|けっせん}のサインのことがあり、112に{電話|でんわ}すべきです。{言語聴覚士|げんごちょうかくし}の{助|たす}けが{必要|ひつよう}な{子|こ}どもにも{見|み}られます。'},
    usageNote={'sv': 'Talsvårighet och hängande mungipa är två tecken på en blodpropp i hjärnan. Ser man dem ska man ringa 112 direkt.',
               'ja': 'talsvårighet と hängande mungipa（{垂|た}れ{下|さ}がった{口角|こうかく}）は、{脳|のう}の{血栓|けっせん}のサインです。{見|み}つけたらすぐ112に{電話|でんわ}します。'})
fix('s.förlamning.1', examples=[{'sv': 'Efter blodproppen i hjärnan hade hon förlamning i ena benet.', 'ja': '{脳|のう}の{血栓|けっせん}のあと、{彼女|かのじょ}は{片脚|かたあし}にまひがありました。'}])
reading = ('Sakis första vecka', [
 'Hej Naoko! Nu har jag arbetat en vecka som sjuksköterska på en vårdcentral i Lund. Det är mycket att lära sig, men alla är snälla. Varje morgon tar jag blodprov på kanske tjugo patienter.',
 'I måndags kom en äldre man som sa att det hade svartnat för ögonen när han reste sig. Vi tog ett EKG, och hjärtat såg bra ut. Läkaren tror att han dricker för lite vatten.',
 'På tisdagen kom en pappa med en liten flicka som hade pipande andning. Hon fick medicin och mådde snabbt bättre. Senare samma dag fick en ung man ett epileptiskt anfall i väntrummet. Vi lade något mjukt under hans huvud, och efter två minuter var det över.',
 'Det svåraste var i torsdags. En kvinna kom med sin man, som hade Alzheimers sjukdom. När jag skulle ta blodprov på honom blev han rädd och förstod inte var han var. Hans fru höll hans hand och pratade lugnt med honom.',
 'Och i går kom en kvinna med domning i ena armen och talsvårigheter. Vi ringde ambulansen direkt, för det kan vara en blodpropp i hjärnan. Ju snabbare man får vård, desto mindre är risken för förlamning. Jag hörde i dag att hon mår bra. Kram, Saki'],
 [ch('q1', 'detail', 'Vad gör Saki varje morgon?', ['Hon tar blodprov.', 'Hon tar EKG.', 'Hon ringer ambulansen.', 'Hon skriver mejl.'],
     'Varje morgon tar jag blodprov på kanske tjugo patienter.', '{毎朝|まいあさ}、20{人|にん}ぐらいの{患者|かんじゃ}から{採血|さいけつ}しています。'),
  tf('q2', 'detail', 'EKG:t visade att mannen hade problem med hjärtat.', False,
     'Vi tog ett EKG, och hjärtat såg bra ut.', '{心電図|しんでんず}では{心臓|しんぞう}に{問題|もんだい}はありませんでした。'),
  ch('q3', 'usage', 'Vad betyder det att det svartnade för ögonen på mannen?', ['Allt blev mörkt en kort stund.', 'Han fick ont i ögonen.', 'Han kunde inte prata.', 'Han somnade.'],
     'I måndags kom en äldre man som sa att det hade svartnat för ögonen när han reste sig.', '「svartna för ögonen」は、{少|すこ}しの{間|あいだ}{目|め}の{前|まえ}が{真|ま}っ{暗|くら}になることです。'),
  tf('q4', 'inference', 'Mannen med Alzheimers sjukdom tyckte inte om att vara på vårdcentralen.', True,
     'När jag skulle ta blodprov på honom blev han rädd och förstod inte var han var.', '{採血|さいけつ}のとき、{彼|かれ}は{怖|こわ}がり、どこにいるのか{分|わ}かりませんでした。'),
  ch('q5', 'inference', 'Varför ringde de ambulansen direkt för kvinnan i går?', ['Hon kunde ha en blodpropp i hjärnan.', 'Hon hade pipande andning.', 'Hon hade svimmat i väntrummet.', 'Hon ville åka hem.'],
     'Vi ringde ambulansen direkt, för det kan vara en blodpropp i hjärnan.', '{腕|うで}のしびれと{言語障害|げんごしょうがい}は{脳|のう}の{血栓|けっせん}のサインかもしれないからです。')],
)
conv = ('Ni pratar om besök i vården och om tecken på att man behöver hjälp snabbt.',
 ['Hur känns det för dig att ta blodprov?', 'Har det någon gång svartnat för ögonen på dig? Vad gjorde du?',
  'Vilka tecken betyder att man ska ringa 112 direkt?', 'Hur är det att gå till en vårdcentral i Sverige jämfört med i Japan?'])
v4(45, 'undersokning-och-provtagning', 'Undersökning och provtagning', '{診察|しんさつ}と{検査|けんさ}',
   'Lär dig förstå vad som händer vid undersökningar i vården och känna igen tecken på allvarliga sjukdomar.',
   '{医療機関|いりょうきかん}での{検査|けんさ}で{何|なに}が{行|おこな}われるかを{理解|りかい}し、{重|おも}い{病気|びょうき}のサインに{気|き}づけるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'vården'],
   factSources=[('Plötslig domning i ena armen och talsvårigheter kan vara tecken på en blodpropp i hjärnan, och då ska man ringa 112.', '1177: Stroke', 'årligen'),
                ('Vid ett epileptiskt anfall lägger man något mjukt under huvudet och ringer 112 om det håller på längre än fem minuter.', '1177: Epilepsi', 'årligen')])
