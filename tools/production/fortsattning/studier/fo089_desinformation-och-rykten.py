import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.desinformation.1', defSv='Falska uppgifter som någon sprider medvetet för att lura eller påverka människor.',
    examples=[{'sv': 'Under kriget spreds mycket desinformation.', 'ja': 'その{戦争|せんそう}の{間|あいだ}、たくさんの{偽情報|にせじょうほう}が{広|ひろ}められました。'},
              {'sv': 'Myndigheten bad alla att se upp för desinformation inför valet.', 'ja': '{当局|とうきょく}は{選挙|せんきょ}を{前|まえ}に{偽情報|にせじょうほう}への{注意|ちゅうい}を{呼|よ}びかけました。'}],
    explanation={'sv': 'Desinformation är falsk information som sprids medvetet. Den som står bakom vet att uppgifterna inte stämmer, men vill att människor ska tro på dem. Om uppgifter som är fel sprids av misstag, kallas det i stället felinformation.',
                 'ja': '「desinformation」は、わざと{広|ひろ}められる{偽|にせ}の{情報|じょうほう}です。{背後|はいご}にいる{人|ひと}は{内容|ないよう}が{正|ただ}しくないと{知|し}っていながら、{人々|ひとびと}に{信|しん}じさせようとします。{間違|まちが}った{情報|じょうほう}がうっかり{広|ひろ}まる{場合|ばあい}は、「felinformation（{誤情報|ごじょうほう}）」と{言|い}います。'})
fix('s.felinformation.1', defSv='Uppgifter som är fel och som sprids av människor som inte vet att de är fel.',
    explanation={'sv': 'Felinformation är uppgifter som är fel, men som sprids av misstag. Den som delar dem tror själv att de är sanna. Felinformation kan ändå göra stor skada. Jämför desinformation, som sprids medvetet.',
                 'ja': '「felinformation」は、{間違|まちが}っているのに、うっかり{広|ひろ}められる{情報|じょうほう}です。{共有|きょうゆう}する{人|ひと}は{本当|ほんとう}だと{思|おも}っています。それでも{大|おお}きな{害|がい}になることがあります。わざと{広|ひろ}められる「desinformation（{偽情報|にせじょうほう}）」と{比|くら}べてみましょう。'})
fix('s.påverkanskampanj.1', examples=[
    {'sv': 'Myndigheten bad alla att se upp för en påverkanskampanj inför valet.', 'ja': 'その{機関|きかん}は、{選挙|せんきょ}を{前|まえ}にした{影響工作|えいきょうこうさく}に{注意|ちゅうい}するよう{呼|よ}びかけました。'},
    {'sv': 'Bakom de falska kontona låg en påverkanskampanj från ett annat land.', 'ja': 'その{偽|にせ}のアカウントの{背後|はいご}には、{外国|がいこく}からの{影響工作|えいきょうこうさく}がありました。'}],
    explanation={'sv': 'Någon har planerat en påverkanskampanj noga, och den pågår ofta länge. Den kan använda desinformation, falska konton i sociala medier och halvsanningar. Målet kan vara att människor ska sluta lita på varandra, på medierna eller på demokratin. I Sverige finns en myndighet som arbetar mot sådan påverkan.',
                 'ja': '「påverkanskampanj」は{計画的|けいかくてき}に{行|おこな}われ、{長|なが}く{続|つづ}くことが{多|おお}いものです。{偽情報|にせじょうほう}、ソーシャルメディアの{偽|にせ}アカウント、{一部|いちぶ}だけ{本当|ほんとう}の{話|はなし}などが{使|つか}われます。{目的|もくてき}は、{人々|ひとびと}がお{互|たが}いやメディア、{民主主義|みんしゅしゅぎ}を{信|しん}じなくなるようにすることかもしれません。スウェーデンには、このような{影響|えいきょう}に{対抗|たいこう}する{行政機関|ぎょうせいきかん}があります。'})
fix('s.halvsanning.1', defSv='Något som delvis är sant, men där viktiga delar saknas, så att man får en bild som inte stämmer.')
fix('s.vilseledande.1', defSv='Som ger en bild av något som inte stämmer, så att man tror något som är fel.')
reading = ('Falska uppgifter och påverkan', [
 'I nyheter står det ibland att något har hänt enligt uppgift. Det betyder att någon har lämnat uppgiften, men att journalisten inte har kunnat kontrollera den helt. En uppgift som ingen säker källa har bekräftat kallas obekräftad. Läsaren ska då förstå att det inte är säkert ännu.',
 'Alla uppgifter som är fel är inte av samma slag. Desinformation är falska uppgifter som någon sprider medvetet för att lura eller påverka människor. Felinformation är också fel, men den som sprider den tror själv att den är sann. Felinformation kan ändå göra stor skada, till exempel efter en stor olycka eller när en sjukdom sprids snabbt.',
 'Ofta är det inte en direkt lögn som är problemet, utan en halvsanning. Den är delvis sann, men viktiga delar saknas. Därför kan den vara mycket vilseledande. Läsaren får en bild som inte stämmer, fast varje mening för sig är sann.',
 'Propaganda är budskap som en stat eller en grupp sprider för att människor ska tänka på ett visst sätt. När en stat under lång tid försöker påverka vad människor i ett annat land tycker, talar man om en påverkanskampanj. Då används ofta falska konton i sociala medier. I Sverige finns en särskild myndighet som arbetar mot sådan påverkan.',
 'Sociala medier gör att ett rykte kan få stor spridning på några timmar. Därför är det bra att försöka spåra en bild eller en nyhet bakåt, till den som först lade ut den, innan man delar den vidare.'],
 [ch('q1', 'detail', 'Vad betyder det när det står enligt uppgift i en nyhet?', ['Journalisten har inte kunnat kontrollera uppgiften helt', 'Uppgiften är helt säker', 'Uppgiften är en lögn', 'Journalisten har själv sett det'],
     'Det betyder att någon har lämnat uppgiften, men att journalisten inte har kunnat kontrollera den helt.', '{誰|だれ}かが{情報|じょうほう}を{伝|つた}えたものの、{記者|きしゃ}がそれを{完全|かんぜん}には{確|たし}かめられていないという{意味|いみ}です。'),
  tf('q2', 'detail', 'Den som sprider felinformation tror själv att den är sann.', True,
     'Felinformation är också fel, men den som sprider den tror själv att den är sann.', '{誤情報|ごじょうほう}を{広|ひろ}める{人|ひと}は、それが{本当|ほんとう}だと{思|おも}っています。'),
  ch('q3', 'usage', 'Vilket ord passar? Något som är delvis sant men där viktiga delar saknas är en …', ['halvsanning', 'spridning', 'påverkanskampanj', 'uppgift'],
     'Den är delvis sann, men viktiga delar saknas.', '{一部|いちぶ}は{本当|ほんとう}でも{大事|だいじ}な{部分|ぶぶん}が{抜|ぬ}けているものは「halvsanning」です。'),
  tf('q4', 'inference', 'Felinformation är aldrig farlig, eftersom ingen vill lura någon.', False,
     'Felinformation kan ändå göra stor skada, till exempel efter en stor olycka eller när en sjukdom sprids snabbt.', 'だますつもりがなくても、{誤情報|ごじょうほう}は{大|おお}きな{害|がい}になることがあります。'),
  ch('q5', 'inference', 'Vad är bra att göra innan man delar en bild på nätet?', ['Spåra den bakåt till den som först lade ut den', 'Dela den så snabbt som möjligt', 'Skriva fler värdeord om den', 'Vänta tills den har fått stor spridning'],
     'Därför är det bra att försöka spåra en bild eller en nyhet bakåt, till den som först lade ut den, innan man delar den vidare.', '{共有|きょうゆう}する{前|まえ}に、{最初|さいしょ}に{投稿|とうこう}した{人|ひと}までさかのぼって{出所|でどころ}を{確|たし}かめるとよいでしょう。')])
conv = ('Ni pratar om falska nyheter och rykten på nätet.',
 ['Har du sett ett rykte på nätet som visade sig vara fel?', 'Vad är farligast, desinformation eller felinformation? Varför?',
  'Hur kan man lära barn att se upp med halvsanningar?', 'Finns det propaganda i dag? Ge ett exempel.'])
fo(89, 'desinformation-och-rykten', 'Desinformation och rykten', '{偽情報|にせじょうほう}とうわさ',
   'Lär dig känna igen olika sorters falska och osäkra uppgifter och förstå hur de sprids och hur man kan kontrollera dem.',
   'いろいろな{種類|しゅるい}の{偽|にせ}の{情報|じょうほう}や{不確|ふたし}かな{情報|じょうほう}を{見分|みわ}け、それがどのように{広|ひろ}まり、どう{確|たし}かめられるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['medier', 'källkritik'])
