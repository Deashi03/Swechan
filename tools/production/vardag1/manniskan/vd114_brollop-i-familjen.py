import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.stöttepelare.1', synonyms=[{'senseId': 's.backa-upp.1', 'relation': 'related'}], usageNote={
    'sv': 'En stöttepelare är en person som stöttar länge och mycket, inte bara en gång.',
    'ja': '「stöttepelare」は、{一度|いちど}だけでなく、{長|なが}く、しっかりと{支|ささ}えてくれる{人|ひと}です。'})
fix('s.giftermål.1', synonyms=[{'senseId': 's.förlovning.1', 'relation': 'related'}], usageNote={
    'sv': 'Giftermål är ett formellt substantiv. I vardagen säger man hellre att två personer ska gifta sig eller har gift sig. Vigsel är själva ceremonin.',
    'ja': '「giftermål」は{改|あらた}まった{名詞|めいし}です。ふだんは「ska gifta sig（{結婚|けっこん}する）」や「har gift sig（{結婚|けっこん}した）」と{言|い}うことが{多|おお}いです。「vigsel」は{結婚|けっこん}の{儀式|ぎしき}そのものです。'})
reading = ('Elin och Oskar gifter sig', [
 'Elin och Oskar har varit ihop i sex år. I januari bestämde de sig för att gifta sig. Elins mormor blev mycket glad. – Ett giftermål i familjen! sa hon.',
 'Vigseln var i en liten kyrka nära havet i juni. Brudparet sa ja och fick sina ringar. Längst bak satt Elins bror Albin. I flera år har han varit kär i Oskars syster Lisa, men hans kärlek har varit obesvarad.',
 'På festen höll Oskars pappa ett tal. – För fyrtio år sedan var det min bröllopsdag, sa han. Min hustru Eva har alltid varit min stöttepelare. Sedan tittade han på Elin och Oskar. – Var snälla mot varandra, också när det är svårt.',
 'Han berättade att många av hans vänner har skilt sig. – Det är inte konstigt, sa han. Livet är inte alltid lätt. Men Eva och jag har haft tur.',
 'Dagen efter åkte Elin och Oskar på smekmånad till Japan. Samma kväll skrev Albin ett meddelande till Lisa, och den här gången fick han ett svar. Kanske är hans kärlek inte obesvarad längre.'],
 [ch('q1', 'detail', 'Var var vigseln?', ['I en liten kyrka nära havet', 'I stadshuset', 'Hemma hos mormor', 'På en båt'],
     'Vigseln var i en liten kyrka nära havet i juni.', '{結婚|けっこん}の{儀式|ぎしき}は、6{月|がつ}に{海|うみ}の{近|ちか}くの{小|ちい}さな{教会|きょうかい}で{行|おこな}われました。'),
  ch('q2', 'usage', 'Albins kärlek har varit ”obesvarad”. Vad betyder det?', ['Lisa har inte varit kär i honom', 'Han har inte pratat med Lisa', 'Lisa har inte svarat i telefon', 'Han är inte kär längre'],
     'I flera år har han varit kär i Oskars syster Lisa, men hans kärlek har varit obesvarad.', '「obesvarad kärlek」は{片思|かたおも}いのことです。リサはアルビンを{好|す}きではありませんでした。'),
  tf('q3', 'detail', 'Oskars föräldrar har skilt sig.', False,
     'Men Eva och jag har haft tur.', 'オスカルの{父|ちち}は、{友|とも}だちの{多|おお}くは{離婚|りこん}したけれど、{自分|じぶん}とエヴァは{運|うん}がよかったと{言|い}っています。'),
  ch('q4', 'detail', 'Vart åkte brudparet på smekmånad?', ['Till Japan', 'Till Grekland', 'Till mormor', 'Ingenstans'],
     'Dagen efter åkte Elin och Oskar på smekmånad till Japan.', '{二人|ふたり}は{新婚旅行|しんこんりょこう}で{日本|にほん}へ{行|い}きました。'),
  tf('q5', 'inference', 'Albin och Lisa kanske blir ett par.', True,
     'Kanske är hans kärlek inte obesvarad längre.', 'リサから{返事|へんじ}が{来|き}たので、アルビンの{片思|かたおも}いは{終|お}わるかもしれません。')])
conv = ('Ni pratar om bröllop och äktenskap i Sverige och i Japan.',
 ['Hur ser ett vanligt bröllop ut i Japan?', 'Vem är din stöttepelare i livet?', 'Vart skulle du vilja åka på smekmånad?', 'Är det vanligt att skilja sig i Japan och i Sverige?'])
vd(114, 'brollop-i-familjen', 'Bröllop i familjen', '{家族|かぞく}の{結婚式|けっこんしき}',
   'Lär dig berätta om ett bröllop, från vigseln till talet på festen, och prata om kärlek och äktenskap.',
   '{結婚|けっこん}の{儀式|ぎしき}からパーティーのスピーチまで、{結婚式|けっこんしき}について{話|はな}し、{恋愛|れんあい}や{結婚|けっこん}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['relationer', 'bröllop'])
