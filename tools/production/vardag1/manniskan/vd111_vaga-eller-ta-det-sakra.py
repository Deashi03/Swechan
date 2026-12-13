import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.bekvämlighetszon.1', synonyms=[{'senseId': 's.utmaning.1', 'relation': 'related'}], explanation={
    'sv': 'Bekvämlighetszonen är de situationer och vanor där man känner sig trygg och inte behöver anstränga sig. Att lämna sin bekvämlighetszon betyder att man gör något nytt som man är lite rädd för, till exempel att tala inför många eller flytta till ett nytt land. Många menar att man växer som människa när man gör det.',
    'ja': '「bekvämlighetszon」は、{安心|あんしん}していて{無理|むり}をしなくてよい{状況|じょうきょう}や{習慣|しゅうかん}の{範囲|はんい}です。「lämna sin bekvämlighetszon（コンフォートゾーンを{出|で}る）」は、{大勢|おおぜい}の{前|まえ}で{話|はな}す、{新|あたら}しい{国|くに}に{引|ひ}っ{越|こ}すなど、{新|あたら}しくて{少|すこ}し{怖|こわ}いことをするという{意味|いみ}です。そうすることで{人|ひと}として{成長|せいちょう}すると{考|かんが}える{人|ひと}は{多|おお}いです。'},
    usageNote={'sv': 'Bekvämlighetszonen är platsen där man känner sig trygg. Att ta steget betyder att man lämnar den och gör något nytt och svårt.',
               'ja': 'bekvämlighetszon は{安心|あんしん}できる{場所|ばしょ}です。ta steget（{一歩|いっぽ}を{踏|ふ}み{出|だ}す）は、そこを{出|で}て、{新|あたら}しくて{難|むずか}しいことをすることです。'})
fix('s.ta-det-säkra-före-det-osäkra.1', synonyms=[{'senseId': 's.varsam.1', 'relation': 'related'}], usageNote={
    'sv': 'Uttrycket handlar om ett val: man väljer det trygga. Det säger inte hur man gör något, till exempel hur försiktigt man bär ett glas.',
    'ja': 'この{表現|ひょうげん}は{選択|せんたく}についてのもので、{安全|あんぜん}なほうを{選|えら}びます。たとえばグラスをどれだけ{注意|ちゅうい}して{運|はこ}ぶかのような、やり{方|かた}を{表|あらわ}すものではありません。'})
fix('s.våghalsig.1', synonyms=[{'senseId': 's.djärv.1', 'relation': 'near'}], usageNote={
    'sv': 'Våghalsig är oftast negativt: man vill ta risker som är för stora. Modig är positivt och betyder att man vågar något svårt.',
    'ja': 'våghalsig はたいてい{否定的|ひていてき}な{言葉|ことば}で、{大|おお}きすぎるリスクをとる（ta risker）ことです。modig はいい{意味|いみ}の{言葉|ことば}で、{難|むずか}しいことに{思|おも}い{切|き}って{挑|いど}むことを{表|あらわ}します。'})
fix('s.sansad.1', examples=[
    {'sv': 'Hon svarade på ett sansat sätt.', 'ja': '{彼女|かのじょ}は{冷静|れいせい}に{答|こた}えました。'},
    {'sv': 'Kunden var mycket arg, men hon svarade sansat.', 'ja': 'お{客|きゃく}さんはとても{怒|おこ}っていましたが、{彼女|かのじょ}は{冷静|れいせい}に{答|こた}えました。'}])
reading = ('Saras kafé', [
 'Sara har en dröm: hon vill starta ett eget kafé. Men det betyder att hon måste sluta på sitt jobb. Det är inte lätt att våga.',
 'Sara är modig och nästan orädd. Hon tycker om äventyr och har alltid varit äventyrlig. Nu vill hon lämna sin bekvämlighetszon och ta steget.',
 'Hennes bror Lars är mer försiktig. Han brukar ta det säkra före det osäkra. – Det är våghalsigt, säger han. Du ska inte ta risker med dina pengar.',
 'Sara blir arg först. Men Lars är tålmodig och lyssnar på henne. Han ställer lugna och sansade frågor: Hur många kunder behöver du? Vad händer om det går dåligt?',
 'Sara tänker igenom allt en gång till och skriver en plan. Till slut ringer hon banken. Ett år senare har hon ett litet kafé, och Lars är hennes första kund.'],
 [ch('q1', 'detail', 'Vad vill Sara göra?', ['Starta ett eget kafé', 'Flytta till Japan', 'Börja plugga', 'Köpa en bil'],
     'Sara har en dröm: hon vill starta ett eget kafé.', 'サラは{自分|じぶん}のカフェを{開|ひら}きたいと{思|おも}っています。'),
  tf('q2', 'detail', 'Sara tycker inte om att prova nya saker.', False,
     'Hon tycker om äventyr och har alltid varit äventyrlig.', 'サラは{冒険|ぼうけん}が{好|す}きで、ずっと{冒険好|ぼうけんず}きです。'),
  ch('q3', 'usage', 'Lars brukar ”ta det säkra före det osäkra”. Vad betyder det?', ['Han väljer det som är tryggt', 'Han tycker om äventyr', 'Han tar stora risker', 'Han ändrar sig ofta'],
     'Han brukar ta det säkra före det osäkra.', 'ラーシュはリスクを{冒|おか}すより、{安全|あんぜん}なほうを{選|えら}ぶ{人|ひと}です。'),
  ch('q4', 'detail', 'Hur pratar Lars med Sara när hon blir arg?', ['Han är tålmodig och ställer lugna frågor', 'Han blir också arg', 'Han går hem', 'Han säger ingenting'],
     'Men Lars är tålmodig och lyssnar på henne.', 'ラーシュは{辛抱強|しんぼうづよ}くサラの{話|はなし}を{聞|き}き、{落|お}ち{着|つ}いた{質問|しつもん}をします。'),
  tf('q5', 'inference', 'Till slut tycker Lars om Saras kafé.', True,
     'Ett år senare har hon ett litet kafé, och Lars är hennes första kund.', 'ラーシュは{最初|さいしょ}のお{客|きゃく}さんになったので、カフェを{応援|おうえん}しているとわかります。')])
conv = ('Ni pratar om att våga och att vara försiktig.',
 ['Är du modig eller försiktig?', 'När lämnade du senast din bekvämlighetszon?', 'Vad är det svåraste du har vågat göra?', 'Brukar du ta risker, eller tar du det säkra före det osäkra?'])
vd(111, 'vaga-eller-ta-det-sakra', 'Våga eller ta det säkra', '{挑戦|ちょうせん}するか、{安全|あんぜん}をとるか',
   'Lär dig prata om att våga prova något nytt, att ta eller undvika risker och att vara lugn när man bestämmer sig.',
   '{新|あたら}しいことに{挑戦|ちょうせん}すること、リスクをとることや{避|さ}けること、{落|お}ち{着|つ}いて{決|き}めることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['personlighet'])
