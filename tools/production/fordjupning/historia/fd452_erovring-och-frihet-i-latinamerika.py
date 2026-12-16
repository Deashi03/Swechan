import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från kolonier till fria stater i Latinamerika', [
 'Människor hade rest över haven långt före Columbus. Människor från Polynesien seglade över Stilla havet i kanoter med en utriggare, en lång bit trä som gjorde kanoten mer stabil. Forskare tror att de kan ha nått Sydamerika redan för många hundra år sedan. Men den stora förändringen kom först på 1500-talet, med soldaterna från Spanien.',
 'Konkistadorerna erövrade på kort tid stora riken i Mexiko och Peru. De hade gevär, hästar och vapen av stål, men den största hjälpen fick de av en sjukdom. Smittkoppor kom med fartygen från Europa, och eftersom folken i Amerika aldrig hade haft sjukdomen dog miljontals människor.',
 'Kolonierna gjorde Spanien rikt. Högt uppe i bergen i dagens Bolivia fanns en stor silvergruva, och silvret skeppades över havet till Europa. Ursprungsfolken tvingades arbeta i gruvorna, och präster försökte omvända dem till den kristna tron. Senare fördes miljontals människor från Afrika till Amerika. Slaveriet blev grunden för stora plantager med socker och kaffe.',
 'I början av 1800-talet ville många kreoler, alltså personer som var födda i kolonierna men hade släkt från Spanien, inte längre lyda kungen i Europa. Den första kolonin som blev fri var ändå Haiti, efter ett stort slavuppror som började 1791. Haiti blev självständigt 1804.',
 'Andra länder följde. En general som själv var kreol ledde arméer som gjorde flera länder i Sydamerika fria, och han kallas fortfarande ”befriaren”. I dag firar nästan alla länder i Latinamerika en självständighetsdag. Men frihet för landet betydde inte frihet för alla. I Brasilien tog slaveriet slut först 1888.'],
 [ch('q1', 'detail', 'Vad gjorde utriggaren med kanoten?', ['Den gjorde kanoten mer stabil', 'Den gjorde kanoten snabbare', 'Den gjorde det möjligt att ta med fler människor', 'Den skyddade mot vågorna'],
     'Människor från Polynesien seglade över Stilla havet i kanoter med en utriggare, en lång bit trä som gjorde kanoten mer stabil.', 'アウトリガーはカヌーの{横|よこ}につけた{長|なが}い{木|き}で、カヌーを{安定|あんてい}させました。'),
  ch('q2', 'inference', 'Varför dog så många människor av smittkoppor i Amerika?', ['De hade aldrig haft sjukdomen', 'Det fanns inga läkare', 'Sjukdomen kom med silvret', 'Konkistadorerna gav dem dålig mat'],
     'Smittkoppor kom med fartygen från Europa, och eftersom folken i Amerika aldrig hade haft sjukdomen dog miljontals människor.', 'アメリカの{人々|ひとびと}はそれまで{天然痘|てんねんとう}にかかったことがなかったので、{何百万人|なんびゃくまんにん}もが{亡|な}くなりました。'),
  ch('q3', 'usage', 'Vem var en kreol?', ['En person född i kolonin med släkt från Spanien', 'En person från Afrika', 'En präst från Europa', 'En soldat från Haiti'],
     'I början av 1800-talet ville många kreoler, alltså personer som var födda i kolonierna men hade släkt från Spanien, inte längre lyda kungen i Europa.', 'クリオーリョとは、{植民地|しょくみんち}で{生|う}まれ、スペイン{系|けい}の{家族|かぞく}を{持|も}つ{人|ひと}のことです。'),
  tf('q4', 'detail', 'Haiti blev fritt efter ett slavuppror.', True,
     'Den första kolonin som blev fri var ändå Haiti, efter ett stort slavuppror som började 1791.', '{最初|さいしょ}に{独立|どくりつ}した{植民地|しょくみんち}はハイチで、1791{年|ねん}に{始|はじ}まった{大|おお}きな{奴隷反乱|どれいはんらん}の{後|あと}でした。'),
  tf('q5', 'inference', 'När Brasilien blev självständigt blev alla människor där fria.', False,
     'Men frihet för landet betydde inte frihet för alla.', '{国|くに}の{独立|どくりつ}は、すべての{人|ひと}の{自由|じゆう}を{意味|いみ}しませんでした。')])
conv = ('Ni pratar om hur länderna i Latinamerika blev fria.',
 ['Varför tror du att sjukdomar var så viktiga när Amerika erövrades?', 'Vad tycker du om att kalla en person för ”befriaren”?',
  'Hur firar man självständighetsdagen i ett land som du känner till?', 'Finns det en dag i Japan som liknar en självständighetsdag?'])
fd(452, 'erovring-och-frihet-i-latinamerika', 'Erövring och frihet i Latinamerika', 'ラテンアメリカの{征服|せいふく}と{独立|どくりつ}',
   'Lär dig förklara hur Spanien erövrade stora delar av Amerika och vad kolonierna betydde för de människor som bodde där. Du kan också beskriva hur länderna i Latinamerika blev fria och vem som kämpade för det.',
   'スペインがどのようにアメリカの{大部分|だいぶぶん}を{征服|せいふく}し、{植民地|しょくみんち}がそこに{住|す}む{人々|ひとびと}にとって{何|なに}を{意味|いみ}したかを{説明|せつめい}できるようになります。また、ラテンアメリカの{国々|くにぐに}がどのように{独立|どくりつ}し、{誰|だれ}がそのために{戦|たたか}ったかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'amerika', 'kolonialism'])
