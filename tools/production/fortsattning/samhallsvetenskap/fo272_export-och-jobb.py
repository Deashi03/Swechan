import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.varsel.1', explanation={'sv': 'När ett företag planerar att säga upp minst fem personer för att det inte finns tillräckligt med arbete, måste det först lämna varsel till en myndighet. Ett varsel betyder inte att alla verkligen förlorar jobbet. Ordet hörs ofta i nyheter: Varslen ökar i landet.',
    'ja': '{会社|かいしゃ}が{仕事|しごと}の{不足|ふそく}を{理由|りゆう}に5{人|にん}{以上|いじょう}を{解雇|かいこ}しようとするときは、まず{役所|やくしょ}（{職業安定所|しょくぎょうあんていじょ}）に{予告|よこく}しなければなりません。{予告|よこく}されても、{全員|ぜんいん}が{本当|ほんとう}に{解雇|かいこ}されるとは{限|かぎ}りません。ニュースでよく{聞|き}く{言葉|ことば}です：「Varslen ökar i landet（{国内|こくない}で{人員削減|じんいんさくげん}の{予告|よこく}が{増|ふ}えている）」。'})
fix('s.permittera.1', examples=[{'sv': 'Fabriken permitterade hundra arbetare i två månader.', 'ja': '{工場|こうじょう}は100{人|にん}の{労働者|ろうどうしゃ}を2か{月間|げつかん}{一時帰休|いちじききゅう}させました。'},
    {'sv': 'Under krisen permitterade många företag sina anställda.', 'ja': '{危機|きき}の{間|あいだ}、{多|おお}くの{会社|かいしゃ}が{社員|しゃいん}を{一時帰休|いちじききゅう}させました。'}])
fix('s.handelshinder.1', explanation={'sv': 'Ett handelshinder är allt som gör handel mellan länder svårare eller dyrare. Det kan vara tullar, regler om att en vara inte får säljas, gränser för hur mycket man får föra in, eller olika regler för hur en vara ska vara. Frihandel betyder att man försöker ta bort handelshinder.',
    'ja': '「handelshinder（{貿易障壁|ぼうえきしょうへき}）」は、{国|くに}と{国|くに}の{貿易|ぼうえき}を{難|むずか}しく、または{高|たか}くするものすべてです。{関税|かんぜい}、{販売|はんばい}の{禁止|きんし}、{輸入量|ゆにゅうりょう}の{制限|せいげん}、{商品|しょうひん}についての{違|ちが}う{規則|きそく}などがあります。「frihandel（{自由貿易|じゆうぼうえき}）」は、{貿易障壁|ぼうえきしょうへき}をなくそうとすることです。'})
reading = ('Handeln och jobben', [
 'Sverige är ett litet land med stor utrikeshandel. Svenska företag exporterar till exempel lastbilar, papper och mediciner till hela världen. Länder i Europa, som Tyskland och Norge, är Sveriges viktigaste handelspartner.',
 'För att handeln ska fungera bra vill många länder ta bort handelshinder som tullar och olika regler. Växelkursen spelar också roll. När kronan är svag blir svenska varor billigare utomlands, och då kan företagen sälja mer.',
 'Om världsekonomin blir svagare köper andra länder mindre. Då kan ett svenskt företag få för lite att göra. Först kan företaget permittera personalen, alltså låta dem arbeta mindre en tid utan att säga upp dem.',
 'Om det inte blir bättre kan företaget lämna varsel. Det betyder att många anställda kanske kommer att förlora jobbet. Ett varsel betyder ändå inte alltid att alla måste sluta.',
 'Den som blir arbetslös skriver in sig på Arbetsförmedlingen och kan få pengar från a-kassan, om man har varit medlem och arbetat tillräckligt. När många är oroliga för jobben brukar familjerna hålla i pengarna, och då köper de ännu mindre.'],
 [ch('q1', 'detail', 'Vilka länder är Sveriges viktigaste handelspartner?', ['Länder i Europa', 'Länder i Asien', 'Länder i Afrika', 'Länder i Sydamerika'],
     'Länder i Europa, som Tyskland och Norge, är Sveriges viktigaste handelspartner.', 'スウェーデンのもっとも{重要|じゅうよう}な{貿易相手国|ぼうえきあいてこく}はヨーロッパの{国々|くにぐに}です。'),
  tf('q2', 'detail', 'En svag krona gör svenska varor dyrare utomlands.', False,
     'När kronan är svag blir svenska varor billigare utomlands, och då kan företagen sälja mer.', 'クローナが{弱|よわ}いと、スウェーデンの{商品|しょうひん}は{外国|がいこく}で{安|やす}くなります。'),
  ch('q3', 'usage', 'Vad betyder det att permittera personalen?', ['Låta dem arbeta mindre en tid utan att säga upp dem', 'Säga upp alla anställda', 'Ge dem högre lön', 'Anställa fler personer'],
     'Först kan företaget permittera personalen, alltså låta dem arbeta mindre en tid utan att säga upp dem.', '「permittera」は、{解雇|かいこ}せずに{一時的|いちじてき}に{働|はたら}く{時間|じかん}を{減|へ}らさせることです。'),
  tf('q4', 'inference', 'Alla som får ett varsel förlorar jobbet.', False,
     'Ett varsel betyder ändå inte alltid att alla måste sluta.', '{予告|よこく}があっても、{全員|ぜんいん}が{解雇|かいこ}されるとは{限|かぎ}りません。'),
  ch('q5', 'inference', 'Varför kan det bli ännu svårare för företagen när många är oroliga för jobben?', ['Familjerna köper mindre', 'Växelkursen blir högre', 'A-kassan stänger', 'Fler varor exporteras'],
     'När många är oroliga för jobben brukar familjerna hålla i pengarna, och då köper de ännu mindre.', '{仕事|しごと}が{心配|しんぱい}になると、{家庭|かてい}はお{金|かね}を{使|つか}わなくなり、さらに{買|か}わなくなります。')])
conv = ('Företaget där din vän arbetar har just lämnat varsel, och ni pratar om vad som kan hända.',
 ['Vad skulle du göra om du fick veta att ditt jobb kanske försvinner?', 'Är det bättre att bli permitterad än uppsagd? Varför?',
  'Vilka varor från andra länder skulle du sakna mest?', 'Brukar du hålla i pengarna när ekonomin går dåligt?'])
fo(272, 'export-och-jobb', 'Export och jobb', '{輸出|ゆしゅつ}と{雇用|こよう}',
   'Lär dig förklara hur utrikeshandeln och växelkursen påverkar svenska företag, och vad som händer med de anställda när det går dåligt.',
   '{外国貿易|がいこくぼうえき}や{為替|かわせ}レートがスウェーデンの{会社|かいしゃ}にどう{影響|えいきょう}するか、そして{景気|けいき}が{悪|わる}いときに{社員|しゃいん}に{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['ekonomi', 'arbete', 'internationellt'],
   factSources=[('Tyskland och Norge hör till Sveriges största handelspartner', 'Statistiska centralbyrån (SCB), utrikeshandel', 'årligen')])
