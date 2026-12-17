import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.form-följer-funktion.1', examples=[
  {'sv': 'Arkitekterna på 1930-talet trodde på principen form följer funktion.', 'ja': '1930{年代|ねんだい}の{建築家|けんちくか}たちは、「{形態|けいたい}は{機能|きのう}に{従|したが}う」という{原則|げんそく}を{信|しん}じていました。'},
  {'sv': 'Kniven är ett bra exempel på form följer funktion: varje del har ett syfte.', 'ja': 'ナイフは「{形態|けいたい}は{機能|きのう}に{従|したが}う」のよい{例|れい}です。どの{部分|ぶぶん}にも{目的|もくてき}があります。'}],
  explanation={'sv': 'Uttrycket kommer från en arkitekt i USA på 1890-talet och blev en viktig idé för funktionalismen. Det betyder att man inte ska lägga till detaljer bara för att de är vackra. I dag diskuterar många formgivare om idén stämmer, eftersom människor också vill ha saker som är roliga och vackra.',
   'ja': 'この{言葉|ことば}は1890{年代|ねんだい}のアメリカの{建築家|けんちくか}から{来|き}ていて、{機能主義|きのうしゅぎ}の{大切|たいせつ}な{考|かんが}えになりました。{美|うつく}しいからというだけで{飾|かざ}りを{付|つ}け{加|くわ}えるべきではない、という{意味|いみ}です。{今|いま}では、{人|ひと}は{楽|たの}しくて{美|うつく}しい{物|もの}もほしいので、この{考|かんが}えが{正|ただ}しいかどうか{議論|ぎろん}するデザイナーも{多|おお}くいます。'})
fix('s.dekorativ.1', explanation={'sv': 'Dekorativ beskriver saker som gör ett rum finare: ett fat på väggen, mönster på en vas eller kuddar i soffan. Ordet kan vara positivt, men ibland betyder det att saken inte har någon funktion. Stilren är nästan motsatsen: en stilren sak har inga onödiga detaljer.',
   'ja': '「dekorativ」は、{壁|かべ}に{掛|か}けた{皿|さら}、{花瓶|かびん}の{模様|もよう}、ソファのクッションのように、{部屋|へや}を{美|うつく}しくする{物|もの}を{表|あらわ}します。{肯定的|こうていてき}な{意味|いみ}のこともありますが、{役|やく}に{立|た}たないという{意味|いみ}になることもあります。「stilren」はほぼ{反対|はんたい}の{意味|いみ}で、すっきりした{物|もの}には{余計|よけい}な{細部|さいぶ}がありません。'})

reading = ('Stadsvandring i Göteborg', [
 'Johan har bjudit med Karin på en stadsvandring i Göteborg. Guiden Lena börjar vid ett stort stenhus från början av 1900-talet. – Titta på alla detaljer, säger hon.',
 'Huset har ett burspråk på varje våning, så att rummen får ljus från tre håll. Högst upp sitter en frontespis med ett runt fönster, och på taket finns flera takkupor. Balkongerna har svarta smidesräcken med blommor och blad. – Allt är mycket dekorativt, säger Karin.',
 'Sedan går gruppen till ett hus från 1930-talet. Det är vitt och stilrent, med raka linjer och stora fönster. Man går in till lägenheterna från en loftgång längs fasaden. – Arkitekterna på den tiden tänkte form följer funktion, förklarar Lena. Ett hus skulle vara enkelt och praktiskt, utan saker som bara var vackra.',
 'Johan tycker bäst om det enkla huset. – Man ser att det är byggt för människor som ska bo där, säger han. Karin håller inte med. – Men det gamla huset har materialkänsla. Man ser stenen, träet och järnet.',
 'Efteråt fikar de på ett kafé. – Kanske är det bästa något mitt emellan, säger Karin. Inte för enkelt och inte för mycket. – Lagom, alltså, skrattar Johan. Det är ju ett väldigt svenskt ord.',
 ],
 [
  ch('q1', 'detail', 'Varför har stenhuset burspråk?', ['Så att rummen får ljus från tre håll', 'Så att huset blir billigare', 'Så att man kan gå in från gatan', 'Så att taket blir högre'],
     'Huset har ett burspråk på varje våning, så att rummen får ljus från tre håll.', '{各階|かくかい}に{張|は}り{出|だ}し{窓|まど}があるので、{部屋|へや}には{三方向|さんほうこう}から{光|ひかり}が{入|はい}ります。'),
  tf('q2', 'detail', 'Man går in till lägenheterna i huset från 1930-talet från en loftgång.', True,
     'Man går in till lägenheterna från en loftgång längs fasaden.', '1930{年代|ねんだい}の{建物|たてもの}では、{外壁|がいへき}に{沿|そ}った{外廊下|そとろうか}から{部屋|へや}に{入|はい}ります。'),
  ch('q3', 'usage', 'Vad menar Karin när hon säger att stenhuset är ”dekorativt”?', ['Det har många detaljer som gör det vackert', 'Det är mycket gammalt', 'Det är lätt att bo i', 'Det har stora fönster'],
     '– Allt är mycket dekorativt, säger Karin.', '{窓|まど}や{手|て}すりなどに{美|うつく}しい{飾|かざ}りがたくさんあるので、「{装飾的|そうしょくてき}」と{言|い}っています。'),
  tf('q4', 'inference', 'Johan tycker att ett hus framför allt ska vara bra att bo i.', True,
     '– Man ser att det är byggt för människor som ska bo där, säger han.', 'ジョハンは、{住|す}む{人|ひと}のことを{考|かんが}えて{建|た}てられた{家|いえ}がいちばんいいと{思|おも}っています。'),
  ch('q5', 'usage', 'Vad betyder ”lagom” i texten?', ['Inte för lite och inte för mycket', 'Mycket stort', 'Gammalt och fint', 'Billigt och enkelt'],
     'Inte för enkelt och inte för mycket.', '「lagom」は「ちょうどいい」という{意味|いみ}で、{簡素|かんそ}すぎず、{多|おお}すぎもしないことです。'),
 ])
conv = ('Ni pratar om hus och om vad som gör en byggnad eller en sak fin.',
 ['Vilket hus i din stad tycker du är vackrast? Varför?', 'Tycker du bäst om stilrena eller dekorativa hus?', 'Håller du med om att form följer funktion?', 'Vad betyder lagom för dig? Finns det ett liknande ord på japanska?'])
fs = [('Loftgångshus, där man går in till lägenheterna från en öppen gång längs fasaden, byggdes i Sverige särskilt från 1930-talet.', 'Nationalencyklopedin, uppslaget ”loftgångshus”', 'aldrig'), ('Uttrycket ”form följer funktion” (form follows function) kommer från den amerikanske arkitekten Louis Sullivan (1896).', 'Encyclopædia Britannica, uppslaget ”Louis Sullivan”', 'aldrig')]
v4(203, 'funktion-och-estetik', 'Stilrent eller dekorativt', 'すっきりか、{装飾的|そうしょくてき}か',
   'Lär dig beskriva husfasader och deras detaljer och diskutera om ett hus eller en sak ska vara enkel eller dekorativ.',
   '{建物|たてもの}の{外観|がいかん}とその{細部|さいぶ}を{説明|せつめい}し、{家|いえ}や{物|もの}はシンプルであるべきか{装飾的|そうしょくてき}であるべきかを{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['design', 'estetik', 'kultur'], factSources=fs)
