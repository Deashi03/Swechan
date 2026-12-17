import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('En promenad bland stilar', [
 'Kenji har bott i Stockholm i ett år. En söndag går han en promenad genom staden med Karin, som är arkitekt. – Arkitekturen berättar om sin tid, säger Karin. Varje stil har sina egna stildrag.',
 'De börjar vid Stadshuset, ett landmärke som syns långt över vattnet. Det byggdes i nationalromantik och blev klart 1923. Tornet är verkligen monumentalt. Sedan går de förbi ett sekelskifteshus med mjuka linjer och blommor i stenen. – Det där är jugend, förklarar Karin.',
 'I nästa stadsdel ligger några vita hus med platta tak och stora fönster. – Det här är funkis från 1930-talet, säger Karin. Husen var moderna då och är fortfarande populära. Kenji tycker att de påminner om japanska hus: enkla och ljusa.',
 'Vid ett torg står ett stort hus av grå betong. – Det är brutalism, säger Karin. Byggnaden är omdebatterad: en del vill riva den, andra vill skydda den. Längre ut från centrum ligger bebyggelse från miljonprogrammet, med långa rader av likadana hus.',
 'Sist ser de ett kontorshus med rosa kolonner och ett stort runt fönster. – Postmodernism från 1980-talet, skrattar Karin. Arkitekten var inspirerad av gamla tempel, men gjorde allt lite för stort. Kenji tar många bilder. Nu ser han staden med nya ögon.',
 ],
 [
  ch('q1', 'detail', 'Vilken stil har Stadshuset?', ['Nationalromantik', 'Funkis', 'Brutalism', 'Postmodernism'],
     'Det byggdes i nationalromantik och blev klart 1923.', '{民族|みんぞく}ロマン{主義|しゅぎ}で{建|た}てられ、1923{年|ねん}に{完成|かんせい}しました。'),
  ch('q2', 'detail', 'Hur ser funkishusen ut?', ['Vita, med platta tak och stora fönster', 'Grå och tunga, av betong', 'Rosa, med kolonner', 'Röda, med torn'],
     'I nästa stadsdel ligger några vita hus med platta tak och stora fönster.', '{白|しろ}い{家|いえ}で、{平|たい}らな{屋根|やね}と{大|おお}きな{窓|まど}があります。'),
  ch('q3', 'usage', 'Vad betyder det att byggnaden är omdebatterad?', ['Människor har olika åsikter om den', 'Den är mycket gammal', 'Den ska byggas om', 'Ingen bryr sig om den'],
     'Byggnaden är omdebatterad: en del vill riva den, andra vill skydda den.', '{取|と}り{壊|こわ}したい{人|ひと}も{守|まも}りたい{人|ひと}もいて、{意見|いけん}が{分|わ}かれています。'),
  tf('q4', 'detail', 'Husen från miljonprogrammet ser alla olika ut.', False,
     'Längre ut från centrum ligger bebyggelse från miljonprogrammet, med långa rader av likadana hus.', '{同|おな}じような{建物|たてもの}が{長|なが}く{並|なら}んでいます。'),
  tf('q5', 'inference', 'Karin tycker att det postmoderna huset är lite roligt.', True,
     '– Postmodernism från 1980-talet, skrattar Karin.', 'カリンは{笑|わら}いながら{説明|せつめい}しています。'),
 ])
conv = ('Ni går en promenad i din stad och pratar om husen ni ser.',
 ['Vilken stil tycker du bäst om, och varför?', 'Finns det en omdebatterad byggnad i din stad?', 'Vilket landmärke skulle du visa en vän från Japan?', 'Vilka stildrag känner du igen från japansk arkitektur?'])
fs = [{'text': 'Stockholms stadshus byggdes i nationalromantisk stil och blev klart 1923.', 'source': 'Nationalencyklopedin, Stockholms stadshus', 'checked': '2026-11-27', 'recheck': 'aldrig'}, {'text': 'Funktionalismen (funkis) slog igenom i Sverige med Stockholmsutställningen 1930.', 'source': 'Nationalencyklopedin, funktionalism', 'checked': '2026-11-27', 'recheck': 'aldrig'}, {'text': 'Under miljonprogrammet 1965–1974 byggdes ungefär en miljon bostäder i Sverige.', 'source': 'Boverket, Miljonprogrammet', 'checked': '2026-11-27', 'recheck': 'aldrig'}]
v4(212, 'arkitekturens-stilar', 'Arkitekturens stilar', '{建築|けんちく}の{様式|ようしき}',
   'Att känna igen och beskriva stilar i svensk arkitektur, från sekelskiftets stenhus och funkis till betongens brutalism och postmodernismens lekfulla former, och att tala om byggnader som väcker debatt.',
   'スウェーデン{建築|けんちく}のさまざまな{様式|ようしき}を{見分|みわ}けて{説明|せつめい}できるようになります。1900{年|ねん}ごろの{石造|いしづく}りの{建物|たてもの}やファンキスから、コンクリートのブルータリズム、{遊|あそ}び{心|ごころ}のあるポストモダニズムまでを{学|まな}び、{議論|ぎろん}を{呼|よ}ぶ{建物|たてもの}について{話|はな}します。',
   'B2', reading, conv, tags=['arkitektur', 'design', 'kultur'], factSources=fs)
