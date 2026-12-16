import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.skidskytte.1', defSv='En sport där man åker längdskidor med ett vapen på ryggen och stannar några gånger för att skjuta på mål.')
fix('s.skjutvall.1', examples=[
 {'sv': 'Publiken på skjutvallen blev helt tyst när hon tog upp geväret.', 'ja': '{彼女|かのじょ}がライフルを{構|かま}えると、{射撃場|しゃげきじょう}の{観客|かんきゃく}はすっかり{静|しず}かになりました。'},
 {'sv': 'Han träffade bara två mål på skjutvallen.', 'ja': '{彼|かれ}は{射撃場|しゃげきじょう}で{的|まと}に2つしか{当|あ}てられませんでした。'}])
fix('s.bomma.1', usageNote={'sv': 'På tv hör man ofta att någon har bommat två skott. Motsatsen är att träffa.',
 'ja': 'テレビではよく「två skott を bomma した（2{発|はつ}{外|はず}した）」と{聞|き}きます。{反対|はんたい}は「träffa（{当|あ}てる）」です。'})
fix('s.bomma.3', defSv='Stänga en dörr, ett fönster eller ett hus ordentligt, ofta med en planka.', defJa='{板|いた}などで、ドアや{窓|まど}や{家|いえ}をしっかり{閉|と}ざす。')
fix('s.skjuta-fullt.1', examples=[
 {'sv': 'Hon sköt fullt alla fyra gångerna och vann.', 'ja': '{彼女|かのじょ}は4{回|かい}の{射撃|しゃげき}すべてで{全弾|ぜんだん}{命中|めいちゅう}させて{優勝|ゆうしょう}しました。'},
 {'sv': 'Har han skjutit fullt i dag?', 'ja': '{彼|かれ}は{今日|きょう}、{全弾|ぜんだん}{命中|めいちゅう}させましたか。'}])
fix('s.straffrunda.1', examples=[{'sv': 'Hon bommade två gånger, och det blev två straffrundor.', 'ja': '{彼女|かのじょ}は2{回|かい}{外|はず}したので、ペナルティループが2{周|しゅう}になりました。'}])

reading = ('Skidskytte i soffan', [
 'En lördag i mars sitter Erik och Aiko i soffan och tittar på skidskytte. – I Japan ser man nästan aldrig skidskytte på tv, säger Aiko. – Här tittar halva Sverige, svarar Erik. Han berättar att VM har hållits i Östersund flera gånger.',
 'Erik förklarar reglerna. Åkarna har ett gevär på ryggen. De åker några varv i spåret och stannar sedan på skjutvallen. Där skjuter de fem skott mot fem små mål femtio meter bort. Först liggande skytte, sedan stående skytte. – De tränar intervaller hela året, så att de orkar åka fort och ändå skjuta lugnt, säger Erik.',
 'När de kommer in på skjutvallen har de hög puls. – Nu gäller koncentration, säger Erik. En svensk åkare skjuter fullt i liggande, och alla fem svarta prickar på måltavlan blir vita. Men i stående bommar hon två gånger och måste åka två straffrundor på 150 meter var.',
 '– I det längsta loppet åker man ingen straffrunda, säger Erik. Där får man en minut extra på sin tid för varje mål som man inte träffar. Hanna Öberg från Sverige har vunnit guld i OS i det loppet.',
 'Dagen efter är det jaktstart. Åkarna startar en och en, med samma tidsavstånd som de hade i mål i det kortare loppet dagen innan. På söndagen kommer också en masstart och en stafett. – Nu förstår jag varför ni sitter i soffan hela helgen, skrattar Aiko.',
 ], [
 ch('q1', 'detail', 'Hur långt bort är målen på skjutvallen?', ['Femtio meter', 'Tio meter', 'Hundra meter', 'Hundrafemtio meter'],
    'Där skjuter de fem skott mot fem små mål femtio meter bort.', '{的|まと}は50メートル{先|さき}にあります。'),
 ch('q2', 'detail', 'Vad händer när åkaren skjuter fullt?', ['Alla fem prickar blir vita', 'Hon får åka straffrunda', 'Hon får en minut extra', 'Hon måste skjuta igen'],
    '… alla fem svarta prickar på måltavlan blir vita.', '5つの{黒|くろ}い{丸|まる}がすべて{白|しろ}くなります。'),
 ch('q3', 'usage', 'Vad får man i det längsta loppet när man bommar?', ['En minut extra på sin tid', 'En straffrunda', 'Ett nytt skott', 'Ingenting'],
    'Där får man en minut extra på sin tid för varje mål som man inte träffar.', '1{発|ぱつ}{外|はず}すごとに1{分|ぷん}が{加算|かさん}されます。'),
 tf('q4', 'detail', 'Den svenska åkaren åker två straffrundor.', True,
    '… i stående bommar hon två gånger och måste åka två straffrundor …', '{立射|りっしゃ}で2{発|はつ}{外|はず}したので、ペナルティループを2{周|しゅう}{滑|すべ}ります。'),
 tf('q5', 'inference', 'Aiko har sett mycket skidskytte på tv i Japan.', False,
    '– I Japan ser man nästan aldrig skidskytte på tv, säger Aiko.', '{日本|にほん}ではバイアスロンをテレビでほとんど{見|み}ないとアイコは{言|い}っています。'),
 ])
conv = ('Ni pratar om skidskytte och om att titta på vintersport på tv.',
 ['Har du sett skidskytte? Vad tycker du om det?', 'Vad är svårast: att åka fort eller att skjuta bra med hög puls?', 'Vilka vintersporter sänds mest på tv i Japan?', 'Vilken vintersport i den här kursen skulle du helst prova?'])
v3(147, 'skidskytte', 'Skidskytte', 'バイアスロン',
   'Att tala om skidskytte, en sport som många i Sverige följer på tv: hur skidåkning och skytte hänger ihop, vad som händer på skjutvallen, vilka straff man får när man inte träffar och hur de olika tävlingsformerna skiljer sig åt.',
   'スウェーデンで{多|おお}くの{人|ひと}がテレビで{見|み}ているスポーツ、バイアスロンについて{話|はな}せるようになります。スキーと{射撃|しゃげき}の{組|く}み{合|あ}わせ、{射撃場|しゃげきじょう}での{出来事|できごと}、{的|まと}を{外|はず}したときの{罰|ばつ}、そしていろいろな{種目|しゅもく}の{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, factSources=[('Hanna Öberg vann OS-guld i distansloppet (15 km) i skidskytte 2018.', 'Sveriges Olympiska Kommitté, sok.se', 'aldrig'), ('VM i skidskytte har hållits i Östersund flera gånger.', 'IBU, biathlonworld.com', 'aldrig')], tags=['sport', 'vintersport', 'fritid'])
