import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.jordbävning.1', defSv='När marken plötsligt skakar, för att berget djupt nere i jorden rör sig.',
 defJa='{地下|ちか}の{深|ふか}いところで{岩|いわ}が{動|うご}いて、{地面|じめん}が{急|きゅう}に{揺|ゆ}れること。')
fix('s.huvudö.1', examples=[
 {'sv': 'De flesta som bor i ögruppen bor på huvudön.', 'ja': 'その{諸島|しょとう}に{住|す}む{人|ひと}のほとんどは、{本島|ほんとう}に{住|す}んでいます。'},
 {'sv': 'Färjan går från huvudön till de mindre öarna.', 'ja': 'フェリーは、{本島|ほんとう}から{小|ちい}さな{島々|しまじま}へ{出|で}ています。'}])
reading = ('Livet på öar', [
 'En ö är ett stycke land som har vatten runt om. Öar finns i alla storlekar. Ett skär är en mycket liten ö av berg, där nästan ingenting växer. Grönland är världens största ö.',
 'Ett land som ligger på en eller flera öar kallas en östat. Japan, Island och Malta är östater. I en ögrupp är huvudön den största eller viktigaste ön. Där finns ofta den största staden och flygplatsen, och därifrån går båtar ut till de mindre öarna.',
 'Många öar har bildats av vulkaner. Island och många av Japans öar är vulkanöar. Där är jordbävningar också vanliga, eftersom öarna ligger där jordens plattor rör sig.',
 'Livet som öbo kan vara lugnt, men man är beroende av båtar och färjor. När vädret är dåligt kan det vara svårt att komma till fastlandet. Förr var det svårare för andra länder att anfalla en östat, eftersom havet skyddade den.',
 'Många öar i Medelhavet är populära resmål. Varje sommar kommer miljontals turister till badorterna. Massturismen ger pengar och jobb, men den kan också ge problem med trafik, sopor och brist på vatten. Utanför badorterna finns det ändå lugna platser, till exempel längst ut på en udde, där man bara hör vågorna.'],
 [ch('q1', 'detail', 'Vilken är världens största ö?', ['Grönland', 'Japan', 'Island', 'Malta'],
     'Grönland är världens största ö.', '{世界|せかい}でいちばん{大|おお}きい{島|しま}はグリーンランドです。'),
  ch('q2', 'usage', 'Vad kallas den största eller viktigaste ön i en ögrupp?', ['Huvudö', 'Skär', 'Udde', 'Östat'],
     'I en ögrupp är huvudön den största eller viktigaste ön.', '{諸島|しょとう}の{中|なか}でいちばん{大|おお}きい、または{重要|じゅうよう}な{島|しま}を「huvudö（{本島|ほんとう}）」と{言|い}います。'),
  tf('q3', 'inference', 'På vulkanöar kan det vara vanligt med jordbävningar.', True,
     'Där är jordbävningar också vanliga, eftersom öarna ligger där jordens plattor rör sig.', '{火山島|かざんとう}はプレートが{動|うご}くところにあるので、{地震|じしん}もよく{起|お}こります。'),
  tf('q4', 'detail', 'Massturismen ger bara problem.', False,
     'Massturismen ger pengar och jobb, men den kan också ge problem med trafik, sopor och brist på vatten.', 'マスツーリズムはお{金|かね}や{仕事|しごと}を{生|う}みますが、{交通|こうつう}やごみ、{水不足|みずぶそく}の{問題|もんだい}も{起|お}こします。'),
  ch('q5', 'inference', 'Vad kan vara svårt för en öbo när vädret är dåligt?', ['Att komma till fastlandet', 'Att hitta en badort', 'Att se havet', 'Att höra vågorna'],
     'När vädret är dåligt kan det vara svårt att komma till fastlandet.', '{天気|てんき}が{悪|わる}いと、{本土|ほんど}へ{行|い}くのが{難|むずか}しくなります。')])
conv = ('Ni pratar om öar och om att bo eller semestra på en ö.',
 ['Har du bott eller varit på en ö? Hur var det?', 'Vad är bra och dåligt med att Japan är en östat?',
  'Har du upplevt en jordbävning? Vad hände?', 'Vad kan man göra för att minska problemen med massturism?'])
fd(117, 'oar-obor-och-ostater', 'Öar, öbor och östater', '{島|しま}、{島民|とうみん}、{島国|しまぐに}',
   'Lär dig beskriva olika slags öar och förklara hur det är att leva på en ö och vad turismen betyder för öar vid Medelhavet.',
   'いろいろな{島|しま}について{説明|せつめい}し、{島|しま}で{暮|く}らすのはどんなことか、そして{観光|かんこう}が{地中海|ちちゅうかい}の{島々|しまじま}にとって{何|なに}を{意味|いみ}するかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'öar'])
