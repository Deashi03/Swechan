import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.betrakta.1', explanation={'sv': 'Betrakta är ett lite formellt ord för att titta på något länge och lugnt, ofta för att man tycker att det är intressant. Man betraktar till exempel en tavla, havet eller människor på ett kafé. Det är lugnare än att titta hårt på någon.',
 'ja': '「betrakta」は、{何|なに}かを{長|なが}く{落|お}ち{着|つ}いて{見|み}ることを{表|あらわ}す{少|すこ}しかたい{言葉|ことば}で、{面白|おもしろ}いと{思|おも}って{見|み}る{場合|ばあい}によく{使|つか}います。{絵|え}や{海|うみ}、カフェにいる{人々|ひとびと}などを「betrakta」します。{人|ひと}をじっと{強|つよ}く{見|み}るよりも{穏|おだ}やかです。'})
fix('s.uttryckslös.1', explanation={'sv': 'Ett uttryckslöst ansikte visar inte om personen är glad, ledsen eller arg. Det kan bero på att man är trött eller mycket rädd, men också på att man vill gömma vad man känner. Motsatsen är uttrycksfull.',
 'ja': '「uttryckslös」な{顔|かお}からは、その{人|ひと}がうれしいのか、{悲|かな}しいのか、{怒|おこ}っているのかがわかりません。{疲|つか}れていたりとても{怖|こわ}がっていたりするせいのこともあれば、{気持|きも}ちを{隠|かく}したいからのこともあります。{反対|はんたい}は「uttrycksfull」です。'})
reading = ('Kort på fredag', [
 'På fredagskvällen spelar Kenji kort med sina vänner Anna, Olle och Saki. Kenji är ny i gruppen, så han sitter mest tyst och betraktar de andra.',
 'Anna är mycket uttrycksfull. Hon har en levande mimik, och man ser direkt när hon har bra kort: hon skiner upp och mungiporna går upp. Olle är tvärtom. Han har ett perfekt pokeransikte och är helt uttryckslös hela kvällen.',
 'Saki har en genomträngande blick. När hon tittar på Kenji känns det som om hon kan se hans kort. Kenji försöker hålla masken, men det är svårt.',
 'Till slut får Kenji fyra ess. Han vill inte visa något, men han drar på munnen lite. Saki ser det direkt. – Nu vet jag att du har bra kort, säger hon och lägger ner sina.',
 'Efteråt skrattar alla. – Du får träna på ditt pokeransikte, säger Olle. Kenji svarar att han nog är för glad för att spela kort. Nästa fredag vill han ändå försöka igen.'],
 [ch('q1', 'detail', 'Vad gör Kenji mest i början av kvällen?', ['Sitter tyst och betraktar de andra', 'Pratar hela tiden', 'Lagar mat', 'Vinner alla spel'],
     'Kenji är ny i gruppen, så han sitter mest tyst och betraktar de andra.', 'ケンジはグループに{入|はい}ったばかりなので、たいてい{黙|だま}ってほかの{人|ひと}たちを{眺|なが}めています。'),
  ch('q2', 'usage', 'Hur ser man att Anna har bra kort?', ['Hon skiner upp och ler.', 'Hon blir tyst.', 'Hon tittar bort.', 'Hon går ut ur rummet.'],
     'Hon har en levande mimik, och man ser direkt när hon har bra kort: hon skiner upp och mungiporna går upp.', 'アンナはいいカードが{来|く}ると、{顔|かお}がぱっと{明|あか}るくなって{口角|こうかく}が{上|あ}がります。'),
  tf('q3', 'detail', 'Olle visar mycket känsla i ansiktet.', False,
     'Han har ett perfekt pokeransikte och är helt uttryckslös hela kvällen.', 'オッレは{完璧|かんぺき}なポーカーフェイスで、{一晩中|ひとばんじゅう}{無表情|むひょうじょう}です。'),
  ch('q4', 'inference', 'Varför lägger Saki ner sina kort?', ['Hon ser att Kenji har bra kort.', 'Hon är trött.', 'Hon har bättre kort än Kenji.', 'Olle ber henne om det.'],
     'Saki ser det direkt.', 'ケンジがかすかに{笑|わら}ったのを{見|み}て、いいカードを{持|も}っているとわかったからです。'),
  tf('q5', 'inference', 'Kenji lyckas hålla masken när han får fyra ess.', False,
     'Han vill inte visa något, men han drar på munnen lite.', 'ケンジは{何|なに}も{顔|かお}に{出|だ}したくなかったのに、{口元|くちもと}が{少|すこ}しゆるんでしまいました。')])
conv = ('Ni pratar om ansiktsuttryck och blickar och vad de säger om vad någon känner.',
 ['Är du uttrycksfull, eller har du ett pokeransikte?', 'När är det svårt för dig att hålla masken?',
  'Visar man känslor i ansiktet på olika sätt i Japan och i Sverige?', 'Hur ser man att någon är glad utan att hen säger något?'])
v3(195, 'mimik-och-blickar', 'Mimik och blickar', '{表情|ひょうじょう}と{視線|しせん}',
   'Lär dig beskriva ansiktsuttryck och blickar och förstå vad de visar om vad någon känner eller försöker gömma.',
   '{表情|ひょうじょう}や{視線|しせん}を{言葉|ことば}で{表|あらわ}し、それが{人|ひと}の{気持|きも}ちや{隠|かく}そうとしていることについて{何|なに}を{示|しめ}すかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'kommunikation', 'ansikte'])
