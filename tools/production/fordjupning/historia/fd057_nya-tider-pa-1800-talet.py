import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från by till stad, från isolering till kontakt', [
 'I början av 1800-talet bodde nästan alla svenskar på landsbygden. Många var fattiga. En torpare bodde i ett litet hus på någon annans mark och fick betala för det genom att arbeta flera dagar i veckan på den stora gården.',
 'Under andra halvan av 1800-talet började urbaniseringen på allvar. Fabrikerna i städerna behövde arbetare, och många unga människor lämnade landsbygden för att söka jobb. Städerna växte snabbt, medan livet i byarna förändrades långsammare.',
 'Samtidigt ville många visa vad som var typiskt svenskt. Nationalromantiken målade svensk natur och människor i gamla kläder från landsbygden, och man samlade in gamla sånger och sagor. År 1891 öppnade Skansen i Stockholm, där man kan se hur människor levde förr. Sången ”Du gamla, du fria” skrevs 1844 och används i dag som Sveriges nationalsång. Redan 1842 hade riksdagen bestämt att alla barn skulle gå i folkskola och lära sig läsa, skriva och räkna.',
 'Långt borta i Asien förändrades Japan ännu snabbare. Landet hade levt i isolering i över 200 år och hade bara lite handel med andra länder. Efter 1868 började regeringen modernisera landet. Japan byggde järnvägar, fabriker och skolor, och många började bära västerländska kläder.',
 'Andra folk ville bestämma mer själva. Finland hörde till Ryssland från 1809, men hade självstyre och egna lagar om många saker. År 1917 blev Finland ett självständigt land. I dag har till exempel Åland självstyre inom Finland.',
 ], [
  ch('q1', 'detail', 'Hur betalade en torpare för sitt hus?', ['Han arbetade på den stora gården', 'Han betalade med pengar varje månad', 'Han gav bort sina djur', 'Han arbetade i en fabrik i staden'],
     'En torpare bodde i ett litet hus på någon annans mark och fick betala för det genom att arbeta flera dagar i veckan på den stora gården.', '{小作人|こさくにん}は{他人|たにん}の{土地|とち}の{小|ちい}さな{家|いえ}に{住|す}み、{週|しゅう}に{何日|なんにち}も{大|おお}きな{農場|のうじょう}で{働|はたら}くことで、その{代|か}わりを{払|はら}いました。'),
  ch('q2', 'inference', 'Varför flyttade många unga till städerna?', ['De sökte arbete i fabrikerna', 'De ville gå i folkskolan', 'De ville se Skansen', 'De fick självstyre där'],
     'Fabrikerna i städerna behövde arbetare, och många unga människor lämnade landsbygden för att söka jobb.', '{都市|とし}の{工場|こうじょう}が{労働者|ろうどうしゃ}を{必要|ひつよう}としていたので、{多|おお}くの{若者|わかもの}が{仕事|しごと}を{求|もと}めて{田舎|いなか}を{離|はな}れました。'),
  ch('q3', 'usage', 'Vilket ord passar? Konstnärer som målade svensk natur och gamla traditioner hörde till …', ['nationalromantiken', 'urbaniseringen', 'isoleringen', 'självstyret'],
     'Nationalromantiken målade svensk natur och människor i gamla kläder från landsbygden, och man samlade in gamla sånger och sagor.', '{民族|みんぞく}ロマン{主義|しゅぎ}は、スウェーデンの{自然|しぜん}や{田舎|いなか}の{昔|むかし}の{服|ふく}を{着|き}た{人々|ひとびと}を{描|えが}き、{古|ふる}い{歌|うた}や{物語|ものがたり}を{集|あつ}めました。'),
  tf('q4', 'detail', 'Japan hade mycket handel med andra länder före 1868.', False,
     'Landet hade levt i isolering i över 200 år och hade bara lite handel med andra länder.', '{日本|にほん}は200{年|ねん}{以上|いじょう}{鎖国|さこく}をしていて、ほかの{国|くに}との{貿易|ぼうえき}はわずかでした。'),
  tf('q5', 'inference', 'Finland bestämde själv över vissa frågor redan före 1917.', True,
     'Finland hörde till Ryssland från 1809, men hade självstyre och egna lagar om många saker.', 'フィンランドは1809{年|ねん}からロシアに{属|ぞく}していましたが、{自治|じち}があり、{多|おお}くのことについて{独自|どくじ}の{法律|ほうりつ}を{持|も}っていました。'),
 ])
conv = ('Ni pratar om hur länder förändrades på 1800-talet.',
 ['Bor du helst i en stad eller på landsbygden? Varför?', 'Vad tycker du är typiskt för ditt land, i naturen eller i kulturen?',
  'Vad är bra och dåligt med att modernisera ett land snabbt?', 'Vilka områden i världen har självstyre, som du vet om?'])
fd(57, 'nya-tider-pa-1800-talet', 'Nya tider på 1800-talet', '1800{年代|ねんだい}の{新|あたら}しい{時代|じだい}',
   'Lär dig berätta om hur livet förändrades på 1800-talet: hur människor flyttade till städerna, hur Sverige sökte det typiskt svenska och hur Japan öppnade sig mot omvärlden.',
   '1800{年代|ねんだい}に{生活|せいかつ}がどう{変|か}わったかを{話|はな}せるようになります。{人々|ひとびと}が{都市|とし}へ{移|うつ}ったこと、スウェーデンが「スウェーデンらしさ」を{求|もと}めたこと、そして{日本|にほん}が{外|そと}の{世界|せかい}に{国|くに}を{開|ひら}いたことを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', '1800-talet', 'urbanisering'])
