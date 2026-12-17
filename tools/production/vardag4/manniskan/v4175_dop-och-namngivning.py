import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.gudförälder.1', examples=[{'sv': 'Idas bror blev Elsas gudförälder.', 'ja': 'イーダの{兄弟|きょうだい}がエルサの{代父|だいふ}になりました。'}])
reading = ('Två sätt att välkomna ett barn', [
 'I våras fick både Sara och hennes kusin Maja barn. Båda familjerna hade långa listor med namnförslag, och namngivningen tog tid. Till slut fick Saras dotter heta Elin och Majas son Albin.',
 'Sara och hennes man ville döpa Elin i kyrkan. En söndag i juni stod de vid den gamla dopfunten av sten. Elin hade samma vita dopklänning som Sara själv hade haft, och prästen hällde lite vatten på hennes huvud.',
 'Saras bästa vän Karin blev gudförälder. – Nu är du mitt gudbarn, viskade hon till Elin. Hon gav henne en sked av silver i dopgåva.',
 'Efter kyrkan var det dopfest hemma hos Saras föräldrar, med smörgåstårta och kaffe i trädgården.',
 'Maja och hennes sambo är inte medlemmar i kyrkan. De hade i stället en namnceremoni på en äng nära sjön. Majas pappa läste en dikt, och sedan berättade föräldrarna varför de hade valt namnet Albin. – Det var lika fint som ett dop, tyckte Sara.'],
 [ch('q1', 'detail', 'Vad heter Saras dotter?', ['Elin', 'Maja', 'Albin', 'Karin'],
     'Till slut fick Saras dotter heta Elin och Majas son Albin.', 'サラの{娘|むすめ}の{名前|なまえ}はエリンです。'),
  tf('q2', 'detail', 'Elin hade en ny dopklänning.', False,
     'Elin hade samma vita dopklänning som Sara själv hade haft, och prästen hällde lite vatten på hennes huvud.', 'エリンは、サラ{自身|じしん}が{着|き}たのと{同|おな}じ{洗礼服|せんれいふく}を{着|き}ていました。'),
  ch('q3', 'usage', 'Vem är Karin för Elin?', ['Hennes gudförälder', 'Hennes mormor', 'Hennes präst', 'Hennes kusin'],
     'Saras bästa vän Karin blev gudförälder.', 'カリンはエリンの{代母|だいぼ}になったので、エリンはカリンの{代子|だいし}です。'),
  ch('q4', 'detail', 'Vad fick Elin i dopgåva?', ['En sked av silver', 'En dopklänning', 'En dikt', 'En smörgåstårta'],
     'Hon gav henne en sked av silver i dopgåva.', 'カリンは{洗礼|せんれい}の{贈|おく}り{物|もの}として{銀|ぎん}のスプーンを{贈|おく}りました。'),
  tf('q5', 'inference', 'Albin döptes inte i kyrkan.', True,
     'De hade i stället en namnceremoni på en äng nära sjön.', 'マヤたちは{教会|きょうかい}の{洗礼|せんれい}の{代|か}わりに、{命名式|めいめいしき}をしました。')])
conv = ('Ni pratar om hur man välkomnar ett nytt barn och väljer namn.',
 ['Hur väljer man namn till ett barn i Japan?', 'Vad tycker du är viktigt när man väljer ett namn?',
  'Har du varit på ett dop eller en namnceremoni? Hur var det?', 'Vilken present skulle du ge till ett nyfött barn?'])
v4(175, 'dop-och-namngivning', 'Dop och namngivning', '{洗礼|せんれい}と{命名|めいめい}',
   'Lär dig berätta om hur svenska familjer välkomnar ett nytt barn, med dop i kyrkan eller med en namnceremoni.',
   'スウェーデンの{家族|かぞく}が、{教会|きょうかい}での{洗礼|せんれい}や{命名式|めいめいしき}で{新|あたら}しい{子|こ}どもをどう{迎|むか}えるかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'fest', 'familj'])
