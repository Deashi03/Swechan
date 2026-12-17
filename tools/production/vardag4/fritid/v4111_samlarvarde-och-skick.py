import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.äkthetsintyg.1', explanation={
    'sv': 'Dyra samlarobjekt, till exempel autografer, tavlor och gamla klockor, säljs ofta med ett äkthetsintyg. Där står vad saken är, vem som har kontrollerat den och när. Intyget gör det lättare att sälja saken senare. Men också ett intyg kan vara en förfalskning, så det är viktigt att veta vem som har skrivit det.',
    'ja': 'サイン、{絵|え}、{古|ふる}い{時計|とけい}などの{高価|こうか}なコレクターズアイテムは、「äkthetsintyg」をつけて{売|う}られることがよくあります。そこには、{品|しな}が{何|なに}であるか、{誰|だれ}がいつ{確|たし}かめたかが{書|か}いてあります。{証明書|しょうめいしょ}があると、あとで{売|う}りやすくなります。しかし{証明書|しょうめいしょ}{自体|じたい}が{偽物|にせもの}のこともあるので、{誰|だれ}が{書|か}いたのかを{知|し}ることが{大切|たいせつ}です。'})
fix('s.stiga-i-värde.1', explanation={
    'sv': 'Om en sak var värd 100 kronor förra året och 300 kronor i dag har den stigit i värde. Det händer när fler vill ha saken eller när det finns färre exemplar kvar. Uttrycket används om samlarobjekt, tavlor, hus och aktier.',
    'ja': '{去年|きょねん}100クローナだったものが{今|いま}300クローナなら、それは「stigit i värde」したことになります。{欲|ほ}しい{人|ひと}が{増|ふ}えたり、{残|のこ}っている{数|かず}が{減|へ}ったりすると、{価値|かち}が{上|あ}がります。コレクターズアイテム、{絵|え}、{家|いえ}、{株|かぶ}について{使|つか}う{表現|ひょうげん}です。'})
reading = ('Vad är roboten värd?', [
 'På vinden hittar Erik en låda med sina gamla leksaker. Överst ligger en robot från 1980-talet, kvar i sin originalförpackning. Erik lekte nästan aldrig med den, så den är i nyskick.',
 'Erik undrar vad roboten är värd. Han tar med den till Hiroshi, som har en butik för samlarobjekt. Många av sakerna i butiken har Hiroshi köpt från dödsbon. Hiroshi tittar länge på roboten. Först kontrollerar han att den är äkta. Det finns många förfalskningar, och ett original är värt mycket mer.',
 '– Den här är mycket välbevarad, säger Hiroshi. Skicket är nästan lika viktigt som åldern. En sliten robot utan låda har inte alls samma samlarvärde. Det är som med porslin: en kantstött kopp vill nästan ingen samlare ha.',
 'Hiroshi värderar roboten till 4 000 kronor. Just den här modellen är eftertraktad, och sådana leksaker har stigit i värde de senaste åren. Om Erik vill sälja kan Hiroshi skriva ett äkthetsintyg.',
 'Erik tänker efter. Roboten fick han av sin farfar när han fyllde åtta år. För honom har den ett affektionsvärde som är större än priset. Han tackar Hiroshi, tar med sig roboten hem och ställer den på hyllan i arbetsrummet.'],
 [ch('q1', 'detail', 'Varför är roboten i nyskick?', ['Erik lekte nästan aldrig med den', 'Erik har restaurerat den', 'Den är en förfalskning', 'Hiroshi har lagat den'],
     'Erik lekte nästan aldrig med den, så den är i nyskick.', 'エリックがほとんど{遊|あそ}ばなかったので、{新品同様|しんぴんどうよう}の{状態|じょうたい}です。'),
  ch('q2', 'detail', 'Vad kontrollerar Hiroshi först?', ['Att roboten är äkta', 'Vad roboten kostade som ny', 'Hur gammal Erik är', 'Att lådan går att öppna'],
     'Först kontrollerar han att den är äkta.', 'ヒロシはまず、ロボットが{本物|ほんもの}かどうかを{確|たし}かめます。'),
  ch('q3', 'usage', 'Vad menar Hiroshi när han säger att roboten är välbevarad?', ['Att den är i bra skick fast den är gammal', 'Att den är helt ny', 'Att den är mycket sällsynt', 'Att den är sliten'],
     '– Den här är mycket välbevarad, säger Hiroshi.', '「välbevarad」は、{古|ふる}いのに{状態|じょうたい}がよいという{意味|いみ}です。'),
  tf('q4', 'detail', 'Hiroshi värderar roboten till 4 000 kronor.', True,
     'Hiroshi värderar roboten till 4 000 kronor.', 'ヒロシはロボットを4000クローナと{査定|さてい}しました。'),
  tf('q5', 'inference', 'Erik säljer roboten till Hiroshi.', False,
     'Han tackar Hiroshi, tar med sig roboten hem och ställer den på hyllan i arbetsrummet.', 'エリックはロボットを{売|う}らずに{家|いえ}に{持|も}ち{帰|かえ}りました。{思|おも}い{出|で}の{価値|かち}のほうが{大|おお}きかったからです。')])
conv = ('Ni pratar om vad som gör en sak värdefull för samlare och för en själv.',
 ['Har du någon sak med stort affektionsvärde?', 'Sparar du originalförpackningen när du köper något nytt? Varför?', 'Vilka saker från din barndom tror du har samlarvärde i dag?', 'Hur kan man veta om en sak är äkta eller en förfalskning?'])
v4(111, 'samlarvarde-och-skick', 'Samlarvärde och skick', 'コレクター{価値|かち}と{状態|じょうたい}',
   'Du lär dig att tala om vad en sak är värd för samlare: att beskriva skicket, att skilja ett original från en förfalskning, att låta värdera något och att förklara skillnaden mellan samlarvärde och affektionsvärde.',
   'ある{品|しな}が{収集家|しゅうしゅうか}にとってどのくらいの{価値|かち}があるかを{話|はな}せるようになります。{状態|じょうたい}を{説明|せつめい}すること、{本物|ほんもの}と{偽物|にせもの}を{区別|くべつ}すること、{査定|さてい}してもらうこと、コレクター{価値|かち}と{思|おも}い{出|で}の{価値|かち}の{違|ちが}いを{説明|せつめい}することを{学|まな}びます。',
   'B2', reading, conv, tags=['hobby', 'samlande', 'värde'])
