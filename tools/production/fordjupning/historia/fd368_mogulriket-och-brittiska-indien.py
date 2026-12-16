import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sepoy.1', examples=[
     {'sv': 'Sepoyerna hade röda rockar och vita byxor.', 'ja': 'セポイたちは{赤|あか}い{上着|うわぎ}と{白|しろ}いズボンを{身|み}に{着|つ}けていました。'},
     {'sv': 'De flesta soldaterna i Storbritanniens armé i Indien var sepoyer.', 'ja': 'インドにいたイギリスの{軍隊|ぐんたい}の{兵士|へいし}のほとんどはセポイでした。'}],
    explanation={'sv': 'Ordet sepoy kommer av ett gammalt ord för soldat. Ett handelsföretag från Storbritannien hade en mycket stor armé i Indien, och de flesta soldaterna var sepoyer, medan officerarna oftast kom från Storbritannien. År 1857 gjorde många sepoyer uppror. Upproret kallas därför ofta sepoyupproret, men i Indien talar man hellre om ett stort folkuppror.',
                 'ja': '「sepoy」は、「{兵士|へいし}」を{意味|いみ}する{古|ふる}い{言葉|ことば}から{来|き}ています。イギリスの{貿易会社|ぼうえきがいしゃ}（{東|ひがし}インド{会社|がいしゃ}）はインドにとても{大|おお}きな{軍隊|ぐんたい}を{持|も}ち、{兵士|へいし}の{多|おお}くはセポイで、{士官|しかん}はたいていイギリス{人|じん}でした。1857{年|ねん}に{多|おお}くのセポイが{反乱|はんらん}を{起|お}こしました。そのため「セポイの{反乱|はんらん}」と{呼|よ}ばれますが、インドでは{広|ひろ}い{民衆|みんしゅう}の{反乱|はんらん}として「インド{大反乱|だいはんらん}」とも{呼|よ}ばれます。'})
reading = ('Från stormoguler till vicekungar', [
 'År 1526 kom Babur från Centralasien med en armé. I ett fältslag vid Panipat använde han kanoner mot sultanens krigselefanter och vann. Han blev den första stormogulen, och hans familj styrde Mogulriket i mer än 300 år.',
 'Den mest kända stormogulen var Akbar, som styrde från 1556 till 1605. Akbar visade tolerans mot andra religioner, och många hinduer fick viktiga uppgifter i riket. Vid hovet arbetade målare som gjorde fina miniatyrmålningar med kejsare, djur och trädgårdar. Stormogulen Shah Jahan lät senare bygga Taj Mahal som ett mausoleum för sin fru, som dog 1631.',
 'På 1700-talet blev Mogulriket allt svagare, och ett handelsföretag från Storbritannien tog över mer och mer av Indien. Företaget hade en stor armé, och de flesta soldaterna var sepoyer, alltså indiska soldater. År 1857 gjorde många sepoyer uppror. Efter upproret tog staten i Storbritannien själv över styret.',
 'Från 1858 till 1947 styrdes Brittiska Indien av en vicekung, som var kungens eller drottningens högsta representant i landet. Men inte hela Indien styrdes direkt. Det fanns mer än 500 furstestater, där en maharadja eller en annan indisk kung fick behålla sitt palats och en del makt. I viktiga frågor måste han ändå lyda Storbritannien.',
 'Under tiden då Storbritannien styrde drabbades Indien av flera svåra hungersnöder, och miljoner människor dog. Forskare menar att politiska beslut ofta gjorde dem värre, till exempel när man fortsatte att sälja mat till andra länder.',
 ], [
  ch('q1', 'detail', 'Vad använde Babur mot sultanens krigselefanter?', ['Kanoner', 'Hästar', 'Skepp', 'Höga murar'],
     'I ett fältslag vid Panipat använde han kanoner mot sultanens krigselefanter och vann.', 'パーニーパットの{戦|たたか}いで、バーブルはスルタンの{戦象|せんぞう}に{対|たい}して{大砲|たいほう}を{使|つか}い、{勝|か}ちました。'),
  ch('q2', 'usage', 'Vad är Taj Mahal?', ['Ett mausoleum', 'Ett palats för en vicekung', 'En furstestat', 'En miniatyrmålning'],
     'Stormogulen Shah Jahan lät senare bygga Taj Mahal som ett mausoleum för sin fru, som dog 1631.', 'シャー・ジャハーンは、1631{年|ねん}に{亡|な}くなった{妻|つま}のための{霊廟|れいびょう}としてタージ・マハルを{建|た}てさせました。'),
  tf('q3', 'detail', 'De flesta soldaterna i företagets armé kom från Storbritannien.', False,
     'Företaget hade en stor armé, och de flesta soldaterna var sepoyer, alltså indiska soldater.', 'その{会社|かいしゃ}の{軍隊|ぐんたい}の{兵士|へいし}のほとんどは、インド{人|じん}の{兵士|へいし}であるセポイでした。'),
  ch('q4', 'inference', 'Vad var en maharadjas ställning i en furstestat?', ['Han hade en del makt men måste lyda Storbritannien', 'Han bestämde allt själv', 'Han var vicekung över hela Indien', 'Han hade ingen makt alls'],
     'I viktiga frågor måste han ändå lyda Storbritannien.', '{大事|だいじ}な{問題|もんだい}では、マハラジャもイギリスに{従|したが}わなければなりませんでした。'),
  tf('q5', 'inference', 'Hungersnöderna berodde bara på dåligt väder.', False,
     'Forskare menar att politiska beslut ofta gjorde dem värre, till exempel när man fortsatte att sälja mat till andra länder.', '{研究者|けんきゅうしゃ}は、{政治的|せいじてき}な{決定|けってい}が{飢饉|ききん}をひどくしたことが{多|おお}いと{考|かんが}えています。'),
 ])
conv = ('Ni pratar om Indiens historia från Mogulriket till den brittiska tiden.',
 ['Varför tror du att Akbar visade tolerans mot andra religioner?', 'Vad tror du att det betydde för vanliga människor att en vicekung styrde landet?', 'Har du sett Taj Mahal eller andra stora gravbyggnader? Vad tyckte du?', 'Vad kan ett land göra för att en hungersnöd inte ska hända?'])
fd(368, 'mogulriket-och-brittiska-indien', 'Mogulriket och Brittiska Indien', 'ムガル{帝国|ていこく}とイギリス{領|りょう}インド',
   'Lär dig hur stormogulerna kom till makten och vad de lämnade efter sig, och hur Storbritannien sedan tog över styret av Indien. Du kan också förklara hur makten var delad mellan vicekungen och de indiska kungarna.',
   'ムガル{皇帝|こうてい}たちがどのように{権力|けんりょく}を{握|にぎ}り、{何|なに}を{残|のこ}したか、そしてその{後|あと}イギリスがどのようにインドの{支配|しはい}を{引|ひ}き{継|つ}いだかを{学|まな}びます。また、{副王|ふくおう}とインドの{君主|くんしゅ}たちの{間|あいだ}で{権力|けんりょく}がどう{分|わ}けられていたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'Indien', 'kolonialism'])
