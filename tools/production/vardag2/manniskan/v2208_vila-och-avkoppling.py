import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.rofylld.1', synonyms=[{'senseId': 's.rekreation.1', 'relation': 'near'}], usageNote={'sv': 'Rofylld är ett adjektiv som beskriver en plats eller en stund. Stillhet är när det är tyst och inget rör sig, och avkoppling är det man själv gör när man vilar.',
 'ja': 'rofylld は{場所|ばしょ}や{時間|じかん}を{表|あらわ}す{形容詞|けいようし}です。stillhet は{静|しず}かで{何|なに}も{動|うご}かない{状態|じょうたい}、avkoppling は{自分|じぶん}が{休|やす}んでくつろぐことです。'})
fix('s.ladda-batterierna.1', synonyms=[{'senseId': 's.återhämtningstid.1', 'relation': 'near'}, {'senseId': 's.rekreation.1', 'relation': 'near'}], usageNote={'sv': 'Ladda batterierna är vardagligt och beskriver vad man gör. Avkoppling är ett substantiv för nästan samma sak: att vila och slappna av.',
 'ja': 'ladda batterierna は{日常的|にちじょうてき}な{表現|ひょうげん}で、{自分|じぶん}がすることを{表|あらわ}します。avkoppling はほぼ{同|おな}じことを{表|あらわ}す{名詞|めいし}で、{休|やす}んでくつろぐことです。'})
fix('s.skamsen.1', synonyms=[{'senseId': 's.generad.1', 'relation': 'near'}], usageNote={'sv': 'Skamsen beskriver hur det syns att någon skäms. Pinsam beskriver situationen, och sjunka genom jorden och skämmas ögonen ur sig är vardagliga uttryck för när man skäms mycket.',
 'ja': '「skamsen」は{恥|は}ずかしく{思|おも}っているのが{表|おもて}に{出|で}ている{様子|ようす}を{表|あらわ}します。「pinsam」は{状況|じょうきょう}を{表|あらわ}し、「sjunka genom jorden」と「skämmas ögonen ur sig」はとても{恥|は}ずかしいときのくだけた{言|い}い{方|かた}です。'})

reading = ('En långhelg i stugan', [
 'Jonas och Yuki har en långhelg i maj. De åker till Jonas föräldrars sommarstuga vid en sjö. De behöver avkoppling efter en stressig vår.',
 'Stugan ligger i skogen, och det är rofyllt där. Yuki älskar stillheten. Hon säger att hon kan ladda batterierna här.',
 'De bestämmer sig för att koppla bort jobbet helt. Mobilerna ligger i en låda. Första dagen vill de bara göra ingenting. Jonas ligger i hängmattan hela eftermiddagen. – Du är en riktig latmask, säger Yuki och skrattar.',
 'På kvällen bastar de och badar i sjön. Vattnet är kallt, men efteråt känns kroppen varm och lätt.',
 'På söndagen känner de sig utvilade. Då tittar Jonas skamset på Yuki. – Jag har faktiskt läst mina mejl i smyg en gång, säger han. Yuki skrattar. – Det gjorde jag också!'],
 [ch('q1', 'detail', 'Vart åker Jonas och Yuki?', ['Till en sommarstuga vid en sjö', 'Till en stad', 'Till Japan', 'Till ett hotell'],
     'De åker till Jonas föräldrars sommarstuga vid en sjö.', 'ヨーナスの{両親|りょうしん}の、{湖|みずうみ}のそばにある{夏|なつ}の{別荘|べっそう}に{行|い}きます。'),
  tf('q2', 'usage', 'När de kopplar bort jobbet tänker de inte på jobbet.', True,
     'De bestämmer sig för att koppla bort jobbet helt.', '「koppla bort jobbet」は、{仕事|しごと}のことを{頭|あたま}から{切|き}り{離|はな}すという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vad gör Jonas första dagen?', ['Han ligger i hängmattan', 'Han städar stugan', 'Han lagar mat', 'Han springer'],
     'Jonas ligger i hängmattan hela eftermiddagen.', 'ヨーナスは{午後|ごご}ずっとハンモックに{寝|ね}そべっています。'),
  ch('q4', 'detail', 'Vad gör de på kvällen?', ['De bastar och badar i sjön', 'De ser på tv', 'De går på restaurang', 'De läser mejl'],
     'På kvällen bastar de och badar i sjön.', '{夜|よる}はサウナに{入|はい}って{湖|みずうみ}で{泳|およ}ぎます。'),
  tf('q5', 'inference', 'Jonas skäms lite för att han har läst sina mejl.', True,
     'Då tittar Jonas skamset på Yuki.', 'ヨーナスは、こっそりメールを{読|よ}んだことを{恥|は}ずかしく{思|おも}っています。'),
 ])
conv = ('Ni pratar om vila och avkoppling.',
 ['Vad gör du för att ladda batterierna?', 'Är det lätt för dig att koppla bort jobbet eller skolan?',
  'Har du någon gång bastat? Hur var det?', 'Hur brukar du använda en långhelg?'])
v2(208, 'en-langhelg-med-avkoppling', 'Vila och avkoppling', '{休息|きゅうそく}とくつろぎ',
   'Lär dig berätta hur du vilar och kopplar av, till exempel under en långhelg på landet.',
   '{田舎|いなか}で{過|す}ごす{連休|れんきゅう}など、どのように{休|やす}んでくつろぐかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'vila', 'natur'])
