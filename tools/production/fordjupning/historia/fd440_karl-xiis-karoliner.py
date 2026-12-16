import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Karolinerna och indelningsverket', [
 'Soldaterna under kungarna Karl XI och Karl XII kallas karoliner. De levde i slutet av 1600-talet och början av 1700-talet, när Sverige var en stormakt runt Östersjön. För att alltid ha en armé redo byggde Karl XI upp ett nytt system, som kallas indelningsverket.',
 'I indelningsverket skulle bönderna själva hålla soldater. Några gårdar bildade tillsammans en rote, och varje rote skulle ge armén en soldat. Bönderna gav honom ett soldattorp, ett litet hus med lite mark, där han bodde med sin familj. I fredstid arbetade han på sin mark, och några veckor om året övade han med sitt regemente. En vanlig soldat kallades ofta knekt.',
 'Armén hade både infanteri och kavalleri. Dragonerna red till striden men kunde också slåss till fots. Med varje regemente följde en fältskär, som tog hand om de skadade. Han kunde inte mycket om sjukdomar, och många soldater dog av sina sår eller av sjukdomar i lägret.',
 'Under de första åren av det stora nordiska kriget var Karl XII mycket segerrik. År 1700 vann karolinerna i Estland över en armé från Ryssland som var mycket större. Men krigslyckan vände. Efter en mycket kall vinter förlorade armén slaget vid Poltava 1709. De soldater som hade klarat sig försökte omgruppera vid en flod några dagar senare, men de var för trötta och för få, och de gav upp.',
 'Tusentals karoliner blev krigsfångar i Ryssland, en del långt bort i Sibirien. Många dog där, och vissa kom hem först efter tretton år, när kriget tog slut 1721. Karl XII själv dog redan 1718 i Norge.'],
 [ch('q1', 'detail', 'Vad skulle en rote ge armén?', ['En soldat', 'En häst', 'Ett regemente', 'En fältskär'],
     'Några gårdar bildade tillsammans en rote, och varje rote skulle ge armén en soldat.', 'いくつかの{農家|のうか}がまとまって{一|ひと}つの{組|くみ}（rote）を{作|つく}り、それぞれの{組|くみ}が{軍|ぐん}に{兵士|へいし}を{一人|ひとり}{出|だ}しました。'),
  tf('q2', 'detail', 'Soldaten i indelningsverket var med i armén hela året även i fredstid.', False,
     'I fredstid arbetade han på sin mark, och några veckor om året övade han med sitt regemente.', '{平時|へいじ}には{兵士|へいし}は{自分|じぶん}の{土地|とち}で{働|はたら}き、{年|ねん}に{数週間|すうしゅうかん}だけ{連隊|れんたい}で{訓練|くんれん}しました。'),
  ch('q3', 'usage', 'Vad betyder det att krigslyckan vände?', ['Det började gå dåligt i kriget', 'Kungen blev sjuk', 'Armén fick fler soldater', 'Kriget tog slut'],
     'Men krigslyckan vände.', '「{武運|ぶうん}が{変|か}わった」とは、{戦争|せんそう}がうまくいかなくなり{始|はじ}めたということです。'),
  ch('q4', 'inference', 'Varför gick det inte att omgruppera efter Poltava?', ['Soldaterna var för trötta och för få', 'Kungen förbjöd det', 'Floden var för bred', 'Fienden hade gett upp'],
     'De soldater som hade klarat sig försökte omgruppera vid en flod några dagar senare, men de var för trötta och för få, och de gav upp.', '{逃|に}げのびた{兵士|へいし}たちは{数日後|すうじつご}に{川|かわ}のほとりで{態勢|たいせい}を{立|た}て{直|なお}そうとしましたが、{疲|つか}れすぎていて{人数|にんずう}も{少|すく}なく、{降伏|こうふく}しました。'),
  tf('q5', 'inference', 'En del krigsfångar var borta från Sverige i mer än tio år.', True,
     'Många dog där, och vissa kom hem först efter tretton år, när kriget tog slut 1721.', '{一部|いちぶ}の{捕虜|ほりょ}は、1721{年|ねん}に{戦争|せんそう}が{終|お}わって13{年|ねん}{後|ご}にやっと{帰国|きこく}しました。')])
conv = ('Ni pratar om karolinerna och livet som soldat på 1700-talet.',
 ['Vad tycker du om indelningsverket? Var det ett bra system för bönderna?', 'Hur tror du att det var att vara krigsfånge långt borta i Sibirien?',
  'Varför tror du att många soldater dog av sjukdomar och inte i strid?', 'Hur skaffade man soldater i Japan under Edoperioden?'])
fd(440, 'karl-xiis-karoliner', 'Karl XII:s karoliner', 'カール12{世|せい}のカロリン{兵|へい}',
   'Lär dig förklara hur Sverige fick soldater genom indelningsverket och hur en soldat levde i fred och krig. Du kan också berätta hur det gick för karolinerna i det stora nordiska kriget.',
   'スウェーデンが{割当制度|わりあてせいど}でどのように{兵士|へいし}を{集|あつ}め、{兵士|へいし}が{平時|へいじ}と{戦時|せんじ}にどう{暮|く}らしたかを{説明|せつめい}できるようになります。また、{大北方戦争|だいほっぽうせんそう}でカロリン{兵|へい}がどうなったかも{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'krig', 'stormaktstiden'])
