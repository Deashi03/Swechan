import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.uppgång.1', defSv='En av flera dörrar in till ett stort hus, var och en med en egen trappa.')
fix('s.långtidsarbetslös.1', explanation={'sv': 'Den som har varit arbetslös länge, ofta mer än ett år, kallas långtidsarbetslös. Det kan bli svårare att få jobb ju längre man har varit utan arbete. Därför finns det särskilt stöd för långtidsarbetslösa.',
    'ja': '{長|なが}い{間|あいだ}、ふつうは1{年|ねん}{以上|いじょう}{失業|しつぎょう}している{人|ひと}を「långtidsarbetslös」と{言|い}います。{仕事|しごと}がない{期間|きかん}が{長|なが}いほど、{仕事|しごと}を{見|み}つけるのが{難|むずか}しくなることがあります。そのため、{長期失業者|ちょうきしつぎょうしゃ}のための{特別|とくべつ}な{支援|しえん}があります。'})
reading = ('När ekonomin går sämre', [
 'Ekonomin går i vågor. Efter en uppgång kommer förr eller senare en nedgång. Om ekonomin växer mycket långsamt eller krymper talar man om en lågkonjunktur. Då köper människor och företag mindre.',
 'En lågkonjunktur märks snabbt på arbetsmarknaden. Företagen säljer mindre och behöver färre som arbetar. En del säger upp personal, och fler blir arbetslösa. Arbetslösheten brukar därför stiga i en lågkonjunktur, medan sysselsättningen sjunker.',
 'Ibland börjar en lågkonjunktur med en finanskris. Då har banker lånat ut för mycket pengar, och många kan inte betala tillbaka. Bankerna vågar inte längre låna ut, och företagen får svårt att få pengar. Sverige hade en svår finanskris i början av 1990-talet, och hela världen drabbades av en finanskris 2008.',
 'En lågkonjunktur drabbar inte alla lika mycket. Ungdomsarbetslösheten brukar öka mest, eftersom unga har mindre erfarenhet och ofta har kortare anställningar. Det finns också en risk att fler blir långtidsarbetslösa. Ju längre man har varit utan jobb, desto svårare kan det bli att få ett nytt.',
 'Men en lågkonjunktur tar alltid slut. Efter några år vänder konjunkturen. Företagen börjar anställa igen, och arbetslösheten sjunker.'],
 [ch('q1', 'detail', 'Vad händer med arbetslösheten i en lågkonjunktur?', ['Den brukar stiga', 'Den brukar sjunka', 'Den är alltid samma', 'Den försvinner'],
     'Arbetslösheten brukar därför stiga i en lågkonjunktur, medan sysselsättningen sjunker.', '{不景気|ふけいき}のときは{失業率|しつぎょうりつ}が{上|あ}がり、{就業者|しゅうぎょうしゃ}が{減|へ}ります。'),
  tf('q2', 'detail', 'Sverige hade en svår finanskris i början av 1990-talet.', True,
     'Sverige hade en svår finanskris i början av 1990-talet, och hela världen drabbades av en finanskris 2008.', 'スウェーデンでは1990{年代|ねんだい}の{初|はじ}めに{深刻|しんこく}な{金融危機|きんゆうきき}がありました。'),
  ch('q3', 'inference', 'Varför brukar ungdomsarbetslösheten öka mest?', ['Unga har mindre erfarenhet och kortare anställningar', 'Unga vill inte arbeta', 'Unga får mer pengar från staten', 'Unga arbetar bara i banker'],
     'Ungdomsarbetslösheten brukar öka mest, eftersom unga har mindre erfarenhet och ofta har kortare anställningar.', '{若|わか}い{人|ひと}は{経験|けいけん}が{少|すく}なく、{雇用期間|こようきかん}も{短|みじか}いことが{多|おお}いからです。'),
  ch('q4', 'usage', 'Vad kallas den som har varit utan jobb länge, ofta mer än ett år?', ['Långtidsarbetslös', 'Arbetsmarknad', 'Uppgång', 'Finanskris'],
     'Det finns också en risk att fler blir långtidsarbetslösa.', '{長|なが}い{間|あいだ}{仕事|しごと}がない{人|ひと}を「långtidsarbetslös」と{言|い}います。'),
  tf('q5', 'inference', 'Enligt texten kan en lågkonjunktur fortsätta för alltid.', False,
     'Men en lågkonjunktur tar alltid slut.', '{不景気|ふけいき}は{必|かなら}ず{終|お}わります。')])
conv = ('Ni läser en nyhet om att arbetslösheten har stigit och pratar om vad det betyder.',
 ['Hur märker vanliga människor att det är lågkonjunktur?', 'Vad kan unga göra för att lättare få jobb?',
  'Vad borde staten göra för dem som är långtidsarbetslösa?', 'Hur ser arbetsmarknaden ut för unga i ditt land?'])
fo(183, 'lagkonjunktur-och-arbetsloshet', 'Lågkonjunktur och arbetslöshet', '{不景気|ふけいき}と{失業|しつぎょう}',
   'Lär dig förklara vad som händer på arbetsmarknaden när ekonomin går sämre och vem som drabbas mest.',
   '{経済|けいざい}が{悪|わる}くなると{労働市場|ろうどうしじょう}で{何|なに}が{起|お}きるか、また{誰|だれ}がいちばん{影響|えいきょう}を{受|う}けるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'arbete'])
