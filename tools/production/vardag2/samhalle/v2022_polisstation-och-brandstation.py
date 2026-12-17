import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.passexpedition.1', defSv='Ett kontor hos polisen där man ansöker om pass.',
    defJa='{警察|けいさつ}にある、パスポートを{申請|しんせい}する{窓口|まどぐち}。')

reading = ('Omar hos polisen', [
 'Omar har glömt sin väska på bussen. I väskan låg hans pass. Han går till polisen i centrum. Utanför huset står två polisbilar.',
 'Inne hos polisen frågar Omar om någon har lämnat in väskan som hittegods. Ingen har gjort det, så han gör en polisanmälan. – Någon kan ha tagit den, säger polisen.',
 'Polisen visar honom vägen till passexpeditionen. Där tar de ett passfoto, och Omar ansöker om ett nytt pass. Det tar några veckor innan passet är klart.',
 'På väg hem går Omar förbi brandstationen. Porten står öppen, och han ser tre röda brandbilar. En brandman tvättar en lång brandslang, och en annan klättrar upp på en stege för att öva.',
 'Plötsligt kommer ett larm. Brandmännen springer till bilarna, och efter en minut är de på väg med blåljus. – Jag hörde att det brinner i en fabrik i industriområdet, säger en kvinna som står bredvid Omar. – De åker ut både dag och natt.',
 ], [
  ch('q1', 'detail', 'Varför går Omar till polisen?', ['Han har glömt sin väska med passet på bussen.', 'Han vill bli polis.', 'Han har hittat en väska.', 'Han ska hämta sitt körkort.'],
     'Omar har glömt sin väska på bussen.', 'オマールはパスポートの{入|はい}ったかばんをバスに{忘|わす}れました。'),
  ch('q2', 'usage', 'Vad gör Omar när väskan inte finns bland hittegodset?', ['Han gör en polisanmälan.', 'Han går hem.', 'Han ringer bussbolaget.', 'Han köper en ny väska.'],
     'Ingen har gjort det, så han gör en polisanmälan.', 'だれも{届|とど}けていなかったので、オマールは{警察|けいさつ}に{被害届|ひがいとどけ}を{出|だ}します。'),
  ch('q3', 'detail', 'Vad gör Omar på passexpeditionen?', ['Han ansöker om ett nytt pass.', 'Han hämtar sin väska.', 'Han betalar en bot.', 'Han gör en polisanmälan.'],
     'Där tar de ett passfoto, och Omar ansöker om ett nytt pass.', 'そこでパスポート{写真|しゃしん}を{撮|と}り、{新|あたら}しいパスポートを{申請|しんせい}します。'),
  tf('q4', 'detail', 'Brandmännen sitter och vilar när Omar går förbi.', False,
     'En brandman tvättar en lång brandslang, och en annan klättrar upp på en stege för att öva.', '{一人|ひとり}の{消防士|しょうぼうし}はホースを{洗|あら}い、もう{一人|ひとり}ははしごに{登|のぼ}って{練習|れんしゅう}しています。'),
  tf('q5', 'inference', 'Brandmännen kan åka ut på natten också.', True,
     '– De åker ut både dag och natt.', '{消防士|しょうぼうし}は{昼|ひる}も{夜|よる}も{出動|しゅつどう}します。'),
 ])
conv = ('Ni pratar om polisen och brandkåren i Sverige och i Japan.',
 ['Har du någon gång lämnat in eller hämtat något på ett hittegods?', 'Hur ansöker man om ett nytt pass i Japan?',
  'Har du varit på en brandstation? Vad såg du där?', 'Vad gör man om man ser en brand?'])
v2(22, 'polisstation-och-brandstation', 'Polisstation och brandstation', '{警察署|けいさつしょ}と{消防署|しょうぼうしょ}',
   'Lär dig berätta vad du gör hos polisen när du har förlorat något och förstå vad som händer på en brandstation.',
   '{物|もの}をなくしたときに{警察|けいさつ}ですることを{話|はな}し、{消防署|しょうぼうしょ}で{何|なに}が{行|おこな}われているかがわかるようになります。',
   'B1', reading, conv, tags=['samhälle', 'polis', 'räddningstjänst', 'offentliga byggnader'],
   factSources=[('Man ansöker om pass hos polisen, på en passexpedition, där man också blir fotograferad.', 'Polismyndigheten, polisen.se', 'årligen'),
                ('Räddningstjänsten kan rycka ut dygnet runt.', 'Lagen (2003:778) om skydd mot olyckor', 'årligen')])
