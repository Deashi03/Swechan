import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.förstoppning.1', explanation={
    'sv': 'Förstoppning betyder att det är svårt att bajsa, alltså att tömma tarmen, och att det tar längre tid än vanligt mellan gångerna. Det kan komma av att man äter för lite fibrer, dricker för lite vatten eller rör sig för lite. Det är vanligt på resor. På svenska pratar man ganska öppet om det med läkare och sköterskor.',
    'ja': '「förstoppning」は、{便|べん}を{出|だ}すのが{難|むずか}しく、{次|つぎ}までの{間隔|かんかく}がいつもより{長|なが}くなることです。{食物繊維|しょくもつせんい}や{水分|すいぶん}が{足|た}りない、{運動|うんどう}{不足|ぶそく}などが{原因|げんいん}になります。{旅行中|りょこうちゅう}によく{起|お}こります。スウェーデンでは{医者|いしゃ}や{看護師|かんごし}とわりと{率直|そっちょく}に{話|はな}します。'})
reading = ('Nils får svar på proverna', [
 'Nils sitter i väntrummet på vårdcentralen. Han har på sig en ny tröja av ull som är varm men stickig, och han kliar sig hela tiden på halsen.',
 'För två veckor sedan tog han blodprov, och nu ska läkaren berätta vad proverna visade. – Dina levervärden är lite höga, säger hon. Vi gjorde också en undersökning av bukhålan med ultraljud, och den visar att du har fettlever.',
 'Nils blir orolig. – Är det farligt? – Inte om du gör något åt det nu, svarar läkaren. Ät mindre socker, drick mindre alkohol och rör på dig mer. Om levern skadas under många år kan man få skrumplever, och det vill vi inte.',
 'Sedan tittar hon på hans ögonvitor. – De är inte gula, så du har ingen gulsot. Nils berättar att han också har haft förstoppning en tid. Läkaren säger att mer fibrer och vatten hjälper mot det också.',
 'Hemma sitter hans dotter och pluggar biologi. – Visste du att ögongloben bara är lika stor som en vindruva, pappa? Och att den ligger skyddad i ögonhålan? Nils skrattar. – I dag har jag lärt mig nog om kroppen.'],
 [ch('q1', 'detail', 'Varför kliar sig Nils i väntrummet?', ['Hans nya tröja är stickig.', 'Han har gulsot.', 'Han är nervös för proverna.', 'Han har förstoppning.'],
     'Han har på sig en ny tröja av ull som är varm men stickig, och han kliar sig hela tiden på halsen.', 'ウールの{新|あたら}しいセーターがチクチクするので、{首|くび}をかいています。'),
  tf('q2', 'detail', 'Undersökningen visar att Nils har fettlever.', True,
     'Vi gjorde också en undersökning av bukhålan med ultraljud, och den visar att du har fettlever.', '{超音波|ちょうおんぱ}{検査|けんさ}で、ニルスは{脂肪肝|しぼうかん}だと{分|わ}かりました。'),
  ch('q3', 'inference', 'Vad kan hända om Nils inte ändrar något?', ['Han kan få skrumplever.', 'Han kan få stickig hud.', 'Hans ögon blir mindre.', 'Han kan få förstoppning av vatten.'],
     'Om levern skadas under många år kan man få skrumplever, och det vill vi inte.', '{肝臓|かんぞう}が{何年|なんねん}も{傷|きず}つくと、{肝硬変|かんこうへん}になることがあります。'),
  ch('q4', 'usage', 'Varför tittar läkaren på Nils ögonvitor?', ['För att se om han har gulsot.', 'För att se om han är trött.', 'För att mäta ögongloben.', 'För att se om han behöver glasögon.'],
     '– De är inte gula, så du har ingen gulsot.', '{黄疸|おうだん}になると{白目|しろめ}が{黄色|きいろ}くなるので、{医者|いしゃ}は{白目|しろめ}を{見|み}ます。'),
  tf('q5', 'detail', 'Ögongloben är ungefär lika stor som ett äpple.', False,
     '– Visste du att ögongloben bara är lika stor som en vindruva, pappa?', '{眼球|がんきゅう}はブドウの{粒|つぶ}くらいの{大|おお}きさです。')])
conv = ('Ni pratar om att ta prover och om hur man tar hand om kroppen.',
 ['Hur ofta tar du blodprov?', 'Vad gör du för att magen ska må bra?',
  'Vad tycker du om kläder som är stickiga?', 'Är det lätt att prata med en läkare om magen och tarmen?'])
v4(155, 'levern-magen-och-ogonen', 'Levern, magen och ögonen', '{肝臓|かんぞう}、お{腹|なか}、{目|め}',
   'Lär dig förstå vad läkaren säger om blodprov och om vanliga problem med levern och magen.',
   '{血液検査|けつえきけんさ}や、{肝臓|かんぞう}・お{腹|なか}によくある{問題|もんだい}について、{医者|いしゃ}の{説明|せつめい}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'kroppen'])
