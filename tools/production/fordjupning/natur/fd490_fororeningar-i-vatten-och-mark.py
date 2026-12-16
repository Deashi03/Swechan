import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.andningsbesvär.1', explanation={
    'sv': 'Andningsbesvär betyder att man har svårt att andas, till exempel att man hostar, att det piper i bröstet eller att man inte får tillräckligt med luft. Ordet används ofta i plural: få andningsbesvär. Människor med sjuka lungor får lättare andningsbesvär när luften är dålig.',
    'ja': '「andningsbesvär」は、{咳|せき}が{出|で}たり、{胸|むね}がゼーゼーしたり、{十分|じゅうぶん}に{息|いき}が{吸|す}えなかったりして、{呼吸|こきゅう}が{苦|くる}しいことです。「få andningsbesvär（{息苦|いきぐる}しくなる）」のように{使|つか}います。{肺|はい}の{病気|びょうき}がある{人|ひと}は、{空気|くうき}が{悪|わる}いと{息苦|いきぐる}しくなりやすいです。'})
fix('s.oljeutsläpp.1', explanation={
    'sv': 'Ett oljeutsläpp händer när olja kommer ut i vatten, till exempel efter en olycka med ett fartyg eller när någon släpper ut olja med flit. Oljan flyter på ytan och kan fastna på fåglar, fiskar och stränder.',
    'ja': '「oljeutsläpp」は、{船|ふね}の{事故|じこ}のあとや、{誰|だれ}かがわざと{流|なが}したときなどに、{石油|せきゆ}が{水|みず}の{中|なか}に{出|で}ることです。{石油|せきゆ}は{水面|すいめん}に{浮|う}き、{鳥|とり}や{魚|さかな}、{海岸|かいがん}にくっつきます。'})
fix('s.markförorening.1', explanation={
    'sv': 'En markförorening är när jorden innehåller farliga ämnen, till exempel tungmetaller, olja eller gifter mot insekter och ogräs. Ofta kommer föroreningen från verksamheter som fanns för länge sedan, som fabriker, bensinstationer eller gruvor. En markförorening syns sällan, men gifterna kan spridas till vatten, växter och djur.',
    'ja': '「markförorening」は、{土|つち}の{中|なか}に{重金属|じゅうきんぞく}や{石油|せきゆ}、{虫|むし}や{雑草|ざっそう}を{殺|ころ}す{薬|くすり}などの{有害|ゆうがい}な{物質|ぶっしつ}が{含|ふく}まれていることです。{多|おお}くの{場合|ばあい}、{昔|むかし}あった{工場|こうじょう}やガソリンスタンド、{鉱山|こうざん}などが{原因|げんいん}です。{目|め}にはほとんど{見|み}えませんが、{毒|どく}が{水|みず}や{植物|しょくぶつ}、{動物|どうぶつ}に{広|ひろ}がることがあります。'})
reading = ('Gifter i vatten och mark', [
 'Föroreningar stannar sällan på ett ställe. Det som släpps ut i luften faller ner med regnet, och det som finns i jorden kan rinna vidare till sjöar och hav. Därför hänger föroreningar i luft, vatten och mark ihop.',
 'Dålig luft påverkar först och främst människors hälsa. Människor med astma eller andra sjukdomar i lungorna får lättare andningsbesvär när det finns mycket avgaser och partiklar i luften. Barn och äldre är särskilt känsliga.',
 'Vattenföroreningar kan komma från städer, industrier och jordbruk. När för mycket näring från åkrar och avlopp når Östersjön, växer alger mycket snabbt. När algerna dör och bryts ner, går syret i vattnet åt. Då kan det bli död botten, där fiskar och andra djur inte kan leva. Ett oljeutsläpp från ett fartyg kan också göra stor skada, särskilt för fåglar.',
 'På sommaren kan det bli badförbud på vissa stränder. Det kan bero på att bakterier från avloppet har kommit ut i vattnet efter mycket regn, eller på att det finns giftiga alger. Kommunen tar prover på vattnet och sätter upp skyltar om det är farligt att bada.',
 'I Sverige finns det tiotusentals platser med markföroreningar. Många kommer från gamla fabriker, sågverk och bensinstationer. Ett gift i marken kan ligga kvar i hundratals år och långsamt läcka ut i grundvattnet. Därför måste förorenad mark ofta grävas bort innan man bygger hus där.'],
 [ch('q1', 'detail', 'Vilka får lättare andningsbesvär när luften är dålig?', ['Människor med astma', 'Människor som badar', 'Fiskar i Östersjön', 'Människor som bor på landet'],
     'Människor med astma eller andra sjukdomar i lungorna får lättare andningsbesvär när det finns mycket avgaser och partiklar i luften.', '{喘息|ぜんそく}など{肺|はい}の{病気|びょうき}がある{人|ひと}は、{排気|はいき}ガスや{粒子|りゅうし}が{多|おお}いと{息苦|いきぐる}しくなりやすいです。'),
  ch('q2', 'inference', 'Varför blir det död botten?', ['Syret i vattnet går åt när döda alger bryts ner', 'Olja flyter på ytan', 'Vattnet blir för kallt', 'Det kommer för lite näring'],
     'När algerna dör och bryts ner, går syret i vattnet åt.', '{藻|も}が{死|し}んで{分解|ぶんかい}されるとき、{水|みず}の{中|なか}の{酸素|さんそ}が{使|つか}われてなくなります。'),
  tf('q3', 'detail', 'Badförbud kan bero på bakterier från avloppet.', True,
     'Det kan bero på att bakterier från avloppet har kommit ut i vattnet efter mycket regn, eller på att det finns giftiga alger.', '{大雨|おおあめ}のあとに{下水|げすい}の{細菌|さいきん}が{水|みず}に{出|で}たことが{原因|げんいん}の{場合|ばあい}があります。'),
  ch('q4', 'usage', 'Vad kan ett gift i marken göra under lång tid?', ['Läcka ut i grundvattnet', 'Försvinna på några dagar', 'Bli till syre', 'Göra luften renare'],
     'Ett gift i marken kan ligga kvar i hundratals år och långsamt läcka ut i grundvattnet.', '{土|つち}の{中|なか}の{毒|どく}は{何百年|なんびゃくねん}も{残|のこ}り、ゆっくりと{地下水|ちかすい}に{漏|も}れ{出|だ}すことがあります。'),
  tf('q5', 'detail', 'I Sverige finns det bara några få platser med förorenad mark.', False,
     'I Sverige finns det tiotusentals platser med markföroreningar.', 'スウェーデンには{土壌汚染|どじょうおせん}のある{場所|ばしょ}が{何万|なんまん}もあります。')])
conv = ('Ni pratar om föroreningar i naturen och i staden.',
 ['Har du varit på en strand där det var badförbud?', 'Vilka föroreningar är det största problemet där du bor?',
  'Vem ska betala för att sanera gammal förorenad mark, tycker du?', 'Vad kan man själv göra för att Östersjön ska må bättre?'])
fd(490, 'fororeningar-i-vatten-och-mark', 'Föroreningar i vatten och mark', '{水|みず}と{土|つち}の{汚染|おせん}',
   'Lär dig förklara hur föroreningar sprids mellan luft, vatten och mark, och vilka följder de får för människor och djur.',
   '{汚染|おせん}が{空気|くうき}、{水|みず}、{土|つち}の{間|あいだ}でどう{広|ひろ}がるか、そして{人|ひと}や{動物|どうぶつ}にどんな{影響|えいきょう}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'föroreningar'])
