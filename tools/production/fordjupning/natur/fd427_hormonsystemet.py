import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.hormonsystem.1', defSv='Alla delar av kroppen som gör hormoner, och hormonerna som styr kroppen.',
 defJa='ホルモンをつくる{体|からだ}の{部分|ぶぶん}すべてと、{体|からだ}を{調節|ちょうせつ}するそのホルモンのしくみ。',
 explanation={'sv': 'Hormonsystemet är kroppens andra stora signalsystem, bredvid nervsystemet. Små organ släpper ut hormoner i blodet, och blodet för dem till hela kroppen. Därför verkar hormoner långsammare än nervimpulser, men effekten varar ofta längre. Hormonsystemet styr till exempel blodsockret, tillväxten, puberteten och dygnsrytmen.',
  'ja': '「hormonsystem」は、{神経系|しんけいけい}とならぶ、{体|からだ}のもう{一|ひと}つの{大|おお}きな{情報|じょうほう}のしくみです。{小|ちい}さな{器官|きかん}がホルモンを{血液|けつえき}の{中|なか}に{出|だ}し、{血液|けつえき}がそれを{全身|ぜんしん}に{運|はこ}びます。そのため{神経|しんけい}インパルスより{働|はたら}きはゆっくりですが、{効果|こうか}は{長|なが}く{続|つづ}くことが{多|おお}いです。{血糖|けっとう}、{成長|せいちょう}、{思春期|ししゅんき}、{体内時計|たいないどけい}などを{調節|ちょうせつ}します。'})
fix('s.utsöndra.1', examples=[
 {'sv': 'Kroppen utsöndrar adrenalin när vi blir rädda.', 'ja': '{怖|こわ}いと{感|かん}じると、{体|からだ}はアドレナリンを{分泌|ぶんぴつ}します。'},
 {'sv': 'Insulin utsöndras av bukspottkörteln efter en måltid.', 'ja': 'インスリンは{食事|しょくじ}の{後|あと}に{膵臓|すいぞう}から{分泌|ぶんぴつ}されます。'}])
fix('s.hypofys.1', explanation={'sv': 'Hypofysen sitter mitt i huvudet, på undersidan av hjärnan. Den är mycket liten men kallas ibland hormonsystemets chef, eftersom den skickar ut hormoner som säger åt andra körtlar vad de ska göra, till exempel sköldkörteln. Hypofysen gör också tillväxthormon.',
  'ja': '「hypofys」は{頭|あたま}の{中|なか}の、{脳|のう}の{下側|したがわ}にあります。とても{小|ちい}さいのですが、{甲状腺|こうじょうせん}などほかの{腺|せん}に{指示|しじ}を{出|だ}すホルモンを{送|おく}るので、「ホルモン{系|けい}の{司令塔|しれいとう}」と{呼|よ}ばれることもあります。{成長|せいちょう}ホルモンもつくっています。'})
reading = ('Kroppens två signalsystem', [
 'Kroppen har två system för att skicka signaler. Nervsystemet är snabbt. Nervimpulser går från ögon, öron och hud till hjärnan och vidare ut till musklerna på en bråkdel av en sekund. Tiden från att man ser något till att man reagerar kallas reaktionstid. Hos en vuxen är den oftast ungefär en kvarts sekund, men den blir längre om man är trött. Om man sitter konstigt länge kan nerverna i benet få för lite blod, och då kan benet domna bort en stund.',
 'Det andra systemet är hormonsystemet. Det består av körtlar, små organ som gör hormoner. Körtlarna utsöndrar hormonerna i blodet, och blodet för dem till hela kroppen. Därför verkar hormoner långsammare än nervimpulser, men effekten varar ofta längre.',
 'Under hjärnan sitter hypofysen, som inte är större än en ärta. Den kallas ibland hormonsystemets chef, eftersom den skickar ut hormoner som säger åt andra körtlar vad de ska göra. Hypofysen gör också tillväxthormon, som får barn att växa. Det mesta görs på natten, när man sover djupt.',
 'Sköldkörteln sitter framtill på halsen. Den bestämmer hur snabbt kroppen arbetar. Om den gör för lite hormon blir man trött och frusen. Ovanpå njurarna sitter två binjurar. De gör adrenalin, som gör kroppen redo att springa eller slåss när man blir rädd: hjärtat slår snabbare och man andas fortare.',
 'Två hormoner från bukspottkörteln håller blodsockret jämnt. Insulin sänker blodsockret efter en måltid. Glukagon gör tvärtom: när man inte har ätit på länge, får det levern att släppa ut socker i blodet.'],
 [ch('q1', 'detail', 'Hur lång är reaktionstiden oftast hos en vuxen?', ['Ungefär en kvarts sekund', 'Ungefär en sekund', 'Flera sekunder', 'En minut'],
     'Hos en vuxen är den oftast ungefär en kvarts sekund, men den blir längre om man är trött.', '{大人|おとな}の{反応時間|はんのうじかん}はたいてい{約|やく}0.25{秒|びょう}です。'),
  tf('q2', 'inference', 'Hormoner verkar snabbare än nervimpulser.', False,
     'Därför verkar hormoner långsammare än nervimpulser, men effekten varar ofta längre.', 'ホルモンは{血液|けつえき}で{運|はこ}ばれるので、{神経|しんけい}インパルスより{働|はたら}きがゆっくりです。'),
  ch('q3', 'detail', 'Var sitter binjurarna?', ['Ovanpå njurarna', 'Framtill på halsen', 'Under hjärnan', 'Bredvid hjärtat'],
     'Ovanpå njurarna sitter två binjurar.', '{副腎|ふくじん}は{腎臓|じんぞう}の{上|うえ}にあります。'),
  ch('q4', 'usage', 'Vilket hormon höjer blodsockret?', ['Glukagon', 'Insulin', 'Adrenalin', 'Tillväxthormon'],
     'Glukagon gör tvärtom: när man inte har ätit på länge, får det levern att släppa ut socker i blodet.', 'グルカゴンは、{肝臓|かんぞう}から{血液|けつえき}に{糖|とう}を{出|だ}させて{血糖|けっとう}を{上|あ}げます。'),
  tf('q5', 'detail', 'Det mesta tillväxthormonet görs på natten.', True,
     'Det mesta görs på natten, när man sover djupt.', '{成長|せいちょう}ホルモンのほとんどは、{夜|よる}の{深|ふか}い{眠|ねむ}りの{間|あいだ}につくられます。')])
conv = ('Ni pratar om kroppen och hur den reagerar.',
 ['När har du märkt att kroppen gör adrenalin, till exempel när du var rädd eller nervös?', 'Vad gör du när benet har domnat bort?',
  'Varför tror du att reaktionstiden blir längre när man är trött?', 'Finns det ett japanskt ordspråk om att barn växer när de sover?'])
fd(427, 'hormonsystemet', 'Hormonsystemet', '{内分泌系|ないぶんぴつけい}',
   'Lär dig förklara hur kroppen skickar signaler med nerver och hormoner, och vad några viktiga körtlar gör.',
   '{体|からだ}が{神経|しんけい}とホルモンでどのように{信号|しんごう}を{送|おく}るか、そしていくつかの{大切|たいせつ}な{腺|せん}が{何|なに}をしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'kroppen'])
