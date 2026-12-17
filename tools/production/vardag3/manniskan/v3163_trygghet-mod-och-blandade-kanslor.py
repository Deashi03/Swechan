import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ambivalens.1', explanation={
    'sv': 'Ambivalens är när man har två olika känslor om samma sak samtidigt. Det är helt normalt, till exempel inför stora förändringar som att flytta, byta jobb eller få barn. Ambivalens kan göra det svårt att fatta beslut, eftersom man hela tiden vill två saker.',
    'ja': '「ambivalens」は、{同|おな}じことについて{同時|どうじ}に{二|ふた}つの{違|ちが}う{気持|きも}ちを{持|も}つことです。{引|ひ}っ{越|こ}し、{転職|てんしょく}、{出産|しゅっさん}などの{大|おお}きな{変化|へんか}の{前|まえ}には、ごく{自然|しぜん}なことです。いつも{二|ふた}つのことを{望|のぞ}んでいるので、{決|き}めるのが{難|むずか}しくなることがあります。'})
fix('s.stressreaktion.1', synonyms=[{'senseId': 's.stresspåslag.1', 'relation': 'related'}], examples=[
    {'sv': 'Att hjärtat slår snabbt är en vanlig stressreaktion.', 'ja': '{心臓|しんぞう}がどきどきするのは、よくあるストレス{反応|はんのう}です。'},
    {'sv': 'Efter olyckan fick han en stark stressreaktion.', 'ja': '{事故|じこ}の{後|あと}、{彼|かれ}に{強|つよ}いストレス{反応|はんのう}が{出|で}ました。'}],
    usageNote={
    'sv': 'Stressreaktion är ordet för allt som händer i kroppen och tankarna. Stressymtom är de tecken man märker, till exempel huvudvärk. Den som är stresskänslig får lättare starka stressreaktioner.',
    'ja': '「stressreaktion」は、{体|からだ}と{心|こころ}に{起|お}こることすべてを{指|さ}す{言葉|ことば}です。「stressymtom」は{頭痛|ずつう}など、{自分|じぶん}で{気|き}づくしるしのことです。ストレスに{弱|よわ}い{人|ひと}は、{強|つよ}いストレス{反応|はんのう}が{出|で}やすくなります。'})
reading = ('Yuki flyttar till Stockholm', [
 'Yuki har fått ett nytt jobb i Stockholm. Hon är glad, men hon är också ambivalent. Hon vill flytta, men hon vill inte lämna sina vänner och sin familj i Lund. Hennes mamma förstår hennes ambivalens. – Det är normalt att vilja två saker samtidigt, säger hon.',
 'Familjen har alltid varit Yukis skyddsnät. När hon var liten beskyddade hennes storebror henne i skolan. Nu tar mamma hand om Yukis katt de första månaderna. – Katten är i goda händer hos mig, säger mamma.',
 'Veckan före flytten börjar Yuki stressa upp sig för allt: lådorna, den nya lägenheten och de nya kollegorna. Hon sover dåligt, och hjärtat slår snabbt. – Det är en vanlig stressreaktion, säger hennes vän Maja. Andas lugnt.',
 'Yuki har en djärv plan. Hon vill börja ett nytt liv, med nya vänner och en ny hobby. Första veckan lyckas hon ta mod till sig och fråga en kollega om hon vill gå på bio.',
 'Kollegan säger nej, hon har inte tid. Yuki blir lite ledsen, men sedan tänker hon: det är ingen idé att gråta över spilld mjölk. Veckan efter frågar hon en annan kollega, som säger ja.',
 ], [
  ch('q1', 'detail', 'Varför är Yuki ambivalent?', ['Hon vill flytta men inte lämna sina vänner och sin familj.', 'Hon vill inte ha det nya jobbet.', 'Hon tycker inte om Stockholm.', 'Hon vet inte om hon vill ha en katt.'],
     'Hon vill flytta, men hon vill inte lämna sina vänner och sin familj i Lund.', '{引|ひ}っ{越|こ}したいけれど、ルンドの{友達|ともだち}や{家族|かぞく}から{離|はな}れたくないからです。'),
  tf('q2', 'detail', 'Yuki tar med sig katten till Stockholm direkt.', False,
     'Nu tar mamma hand om Yukis katt de första månaderna.', '{最初|さいしょ}の{数|すう}か{月|げつ}は、お{母|かあ}さんが{猫|ねこ}の{世話|せわ}をします。'),
  ch('q3', 'usage', 'Vad menar mamma med att katten är ”i goda händer”?', ['Hon tar väl hand om katten.', 'Katten tycker om hennes händer.', 'Katten ska få en ny familj.', 'Katten måste vara inne hela tiden.'],
     '– Katten är i goda händer hos mig, säger mamma.', '「i goda händer」は、ちゃんと{世話|せわ}をするから{安心|あんしん}していい、という{意味|いみ}です。'),
  tf('q4', 'inference', 'Yukis sömn påverkas av stressen före flytten.', True,
     'Hon sover dåligt, och hjärtat slår snabbt.', '{引|ひ}っ{越|こ}しの{前|まえ}のストレスで、よく{眠|ねむ}れなくなっています。'),
  ch('q5', 'inference', 'Hur reagerar Yuki när kollegan säger nej?', ['Hon går vidare och frågar någon annan.', 'Hon flyttar tillbaka till Lund.', 'Hon slutar prata med kollegan.', 'Hon gråter i flera dagar.'],
     'Veckan efter frågar hon en annan kollega, som säger ja.', '{落|お}ち{込|こ}まずに、{次|つぎ}の{週|しゅう}に{別|べつ}の{同僚|どうりょう}を{誘|さそ}いました。'),
 ])
conv = ('Ni pratar om trygghet, mod och blandade känslor inför stora förändringar.',
 ['Vem eller vad är ditt skyddsnät?', 'När har du behövt ta mod till dig?', 'Har du varit ambivalent inför ett stort beslut? Vad gjorde du?', 'Finns det ett japanskt uttryck som liknar ”gråta över spilld mjölk”?'])
v3(163, 'trygghet-mod-och-blandade-kanslor', 'Trygghet, mod och blandade känslor', '{安心|あんしん}、{勇気|ゆうき}、{複雑|ふくざつ}な{気持|きも}ち',
   'Lär dig beskriva blandade känslor inför en stor förändring, prata om vad som ger trygghet och berätta hur du blir modig när något känns svårt.',
   '{大|おお}きな{変化|へんか}の{前|まえ}の{複雑|ふくざつ}な{気持|きも}ちを{表|あらわ}し、{何|なに}が{安心|あんしん}を{与|あた}えてくれるかを{話|はな}し、{難|むずか}しいときにどう{勇気|ゆうき}を{出|だ}すかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['känslor', 'mod', 'människan'])
