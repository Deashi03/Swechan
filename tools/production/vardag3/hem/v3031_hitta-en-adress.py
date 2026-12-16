import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Middag hos Jonas', [
 'Yuki ska äta middag hos sin vän Jonas. Han har skickat ett sms: ”Jag bor på Storgatan 7. Det är tre kvarter från stationen.”',
 'Yuki hittar ingen gatuskylt, så hon frågar en kvinna. – Storgatan börjar vid det gula hörnhuset, säger kvinnan och pekar.',
 'På Storgatan ser Yuki att udda nummer ligger på vänster sida och jämna nummer på höger sida. Nummer 7 är ett stort, grått hus.',
 'Jonas skrev också: ”Jag bor i gårdshuset, på baksidan. Slå koden 4512 vid porten. Gå sedan in på gården. Mitt hus är det röda.”',
 'Yuki slår koden, och porten öppnas. På gården leker några barn. Vid dörren till gårdshuset finns en porttelefon. Yuki ringer på. – Kom upp! Jag bor en trappa upp, säger Jonas.',
 'I hissen står det 0, 1 och 2. Yuki trycker på 1. Jonas öppnar dörren. – Bra att du hittade hit!'],
 [ch('q1', 'detail', 'Hur långt från stationen bor Jonas?', ['Tre kvarter', 'Tre kilometer', 'Ett kvarter', 'Långt bort'],
     'Det är tre kvarter från stationen.', 'ヨナスの{家|いえ}は{駅|えき}から3ブロックです。'),
  ch('q2', 'detail', 'Var börjar Storgatan?', ['Vid det gula hörnhuset', 'Vid stationen', 'Vid porten', 'Vid parken'],
     '– Storgatan börjar vid det gula hörnhuset, säger kvinnan och pekar.', 'ストール{通|どお}りは、{角|かど}の{黄色|きいろ}い{建物|たてもの}から{始|はじ}まります。'),
  tf('q3', 'inference', 'Jonas hus ligger på vänster sida av Storgatan.', True,
     'På Storgatan ser Yuki att udda nummer ligger på vänster sida och jämna nummer på höger sida.', '7は{奇数|きすう}なので、{左側|ひだりがわ}にあります。'),
  ch('q4', 'usage', 'Vad betyder det att Jonas bor i gårdshuset?', ['Hans hus står inne på gården, bakom huset vid gatan.', 'Han bor i ett hus på landet.', 'Han bor i det gula hörnhuset.', 'Han bor på bottenvåningen vid gatan.'],
     '”Jag bor i gårdshuset, på baksidan.', '「gårdshus」は、{通|とお}りに{面|めん}した{建物|たてもの}の{裏|うら}、{中庭|なかにわ}の{中|なか}にある{建物|たてもの}です。'),
  tf('q5', 'detail', 'Yuki ringer på porttelefonen vid porten mot gatan.', False,
     'Vid dörren till gårdshuset finns en porttelefon.', 'インターホンは{通|とお}りの{門|もん}ではなく、{中庭|なかにわ}の{奥|おく}の{建物|たてもの}のドアにあります。{門|もん}ではコードを{押|お}しました。')])
conv = ('Ni förklarar för varandra hur man hittar till era hem: gata, nummer, kod och våning.',
 ['Vilken gata bor du på?', 'Behöver man slå en kod för att komma in hos dig?', 'Bor du en trappa upp eller högre?', 'Hur räknar man våningar i Japan?'])
v3(31, 'hitta-en-adress', 'Hitta en adress', '{住所|じゅうしょ}を{探|さが}す',
   'Lär dig hitta fram till en adress i en svensk stad, med husnummer, portkod och våningar som räknas på svenskt sätt.',
   'スウェーデンの{町|まち}で{住所|じゅうしょ}を{見|み}つける{方法|ほうほう}を{学|まな}びます。{番地|ばんち}、{入|い}り{口|ぐち}のコード、スウェーデン{式|しき}の{階|かい}の{数|かぞ}え{方|かた}もわかります。',
   'B1', reading, conv, tags=['resor', 'vägbeskrivning', 'adress'])
