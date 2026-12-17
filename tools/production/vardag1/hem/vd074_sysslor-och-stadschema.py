import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.damma.1', defSv='Ta bort damm från bord, böcker och andra saker i hemmet.',
    defJa='テーブルや{本|ほん}など、{家|いえ}の{中|なか}の{物|もの}のほこりを{取|と}る。',
    examples=[{'sv': 'Aiko dammar bordet.', 'ja': 'アイコはテーブルのほこりを{払|はら}います。'}],
    frame={'subject': 'Hon', 'complement': 'bordet'})
fix('s.disk.1', defSv='Smutsiga tallrikar, glas och koppar som man ska diska.',
    defJa='{洗|あら}う{必要|ひつよう}のある{汚|よご}れた{皿|さら}、グラスやカップ。')
reading = ('Ordning i lägenheten', [
 'Simon, Elsa och Omar delar en stor lägenhet. I början var det ofta smutsigt, och disken stod i köket i flera dagar.',
 'Nu har de ett städschema som hänger på kylskåpet. Där står vem som gör vilka sysslor varje vecka. Simon tar disken, Elsa vattnar blommorna och Omar tar soporna.',
 'Varje söndag har de veckostädning. Elsa dammar, Omar dammsuger och Simon gör badrummet rent. Det tar bara en timme, och nu är det en rutin.',
 'En gång om året gör de storstädning. Då putsar de fönstren och tvättar allt. – I Japan gör man storstädning före nyår, säger Omar, som har bott i Tokyo.',
 'Efter storstädningen hittar Simon en skrynklig tröja längst ner i en låda. – Den har legat där sedan förra året! säger han. Alla skrattar.'],
 [ch('q1', 'detail', 'Var hänger städschemat?', ['På kylskåpet', 'I badrummet', 'På dörren', 'I Simons rum'],
     'Nu har de ett städschema som hänger på kylskåpet.', '{掃除当番表|そうじとうばんひょう}は{冷蔵庫|れいぞうこ}に{貼|は}ってあります。'),
  ch('q2', 'detail', 'Vem vattnar blommorna?', ['Elsa', 'Simon', 'Omar', 'Alla tre'],
     'Simon tar disken, Elsa vattnar blommorna och Omar tar soporna.', '{花|はな}に{水|みず}をやるのはエルサです。'),
  tf('q3', 'usage', 'De har veckostädning en gång om året.', False,
     'Varje söndag har de veckostädning.', '「veckostädning」は{毎週|まいしゅう}の{掃除|そうじ}で、{三人|さんにん}は{毎週|まいしゅう}{日曜日|にちようび}にします。{年|ねん}に{一度|いちど}するのは{大掃除|おおそうじ}です。'),
  ch('q4', 'usage', 'Vad gör de när de har storstädning?', ['De putsar fönstren och tvättar allt.', 'De diskar bara.', 'De vattnar blommorna.', 'De handlar mat.'],
     'Då putsar de fönstren och tvättar allt.', '{大掃除|おおそうじ}では{窓|まど}をみがいて、{何|なに}もかも{洗|あら}います。'),
  tf('q5', 'inference', 'Det var mer ordning i lägenheten förut.', False,
     'I början var det ofta smutsigt, och disken stod i köket i flera dagar.', '{最初|さいしょ}はよく{汚|よご}れていて、{洗|あら}い{物|もの}が{何日|なんにち}も{台所|だいどころ}に{置|お}いてありました。{今|いま}のほうが{片付|かたづ}いています。')])
conv = ('Ni pratar om att städa och dela på sysslorna hemma.',
 ['Vilka sysslor gör du hemma varje vecka?', 'Har ni ett städschema hemma eller på jobbet?',
  'När gör man storstädning i Japan? Vad gör man då?', 'Vilken syssla tycker du minst om?'])
vd(74, 'sysslor-och-stadschema', 'Sysslor och städschema', '{家事|かじ}と{掃除当番表|そうじとうばんひょう}',
   'Lär dig berätta vilka sysslor du gör hemma, hur ni delar på dem och vad man gör vid en storstädning.',
   '{家|いえ}でどんな{家事|かじ}をするか、どう{分担|ぶんたん}するか、{大掃除|おおそうじ}で{何|なに}をするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet', 'städning'])
