import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att veta mer än fienden', [
 'Den som vet var fienden är och vad den tänker göra har ett stort övertag. Därför har arméer i alla tider lagt mycket arbete på att samla in kunskap. Ett enkelt sätt är spaning: soldater, ryttare eller flygplan tittar noga och söker efter fienden.',
 'Innan ett slag brukade officerarna rekognosera, alltså i förväg undersöka området. Var finns floder, skogar och höjder? Var kan man gömma sig? Samtidigt försökte båda sidor kamouflera sina soldater och vapen, så att de såg ut som marken runt omkring och blev svåra att upptäcka från luften.',
 'Under 1900-talet blev signalspaning allt viktigare. Arméerna skickade sina order med radio, och den som kunde lyssna på och läsa fiendens meddelanden fick veta mycket. Under andra världskriget lyckades en svensk forskare på bara några veckor förstå hur Tyskland skickade hemliga meddelanden genom Sverige. På det sättet kunde Sverige läsa många av dem.',
 'Andra uppgifter kom från agenter, personer som i hemlighet arbetade för en underrättelsetjänst. De spionerade på andra länder och skickade hem det de fick veta. All denna kunskap samlades till slut till en lägesbild, en bild av hur allt såg ut just då, för den som skulle fatta beslut.',
 'Den som är mycket svagare än fienden måste ofta slåss på ett annat sätt. Ett sådant krig kallas asymmetriskt. I ett gerillakrig undviker den svaga sidan stora slag och anfaller i stället snabbt och överraskande. Under andra världskriget kämpade partisaner i hemlighet mot de arméer som hade tagit över deras länder. De var ofta beroende av hjälp från befolkningen, som gav dem mat och berättade var fienden fanns.'],
 [ch('q1', 'usage', 'Vad gjorde officerarna när de rekognoserade?', ['De undersökte området i förväg', 'De gömde sina vapen', 'De lyssnade på radio', 'De anföll fienden'],
     'Innan ett slag brukade officerarna rekognosera, alltså i förväg undersöka området.', '{戦|たたか}いの{前|まえ}に、{士官|しかん}たちは{前|まえ}もってその{地域|ちいき}を{調|しら}べる、つまり{偵察|ていさつ}するのが{普通|ふつう}でした。'),
  tf('q2', 'detail', 'Man kamouflerade soldater och vapen så att de blev lättare att se.', False,
     'Samtidigt försökte båda sidor kamouflera sina soldater och vapen, så att de såg ut som marken runt omkring och blev svåra att upptäcka från luften.', '{両方|りょうほう}の{側|がわ}が{兵士|へいし}や{武器|ぶき}を{周|まわ}りの{地面|じめん}のように{見|み}せて、{空|そら}から{見|み}つけにくくしました。'),
  ch('q3', 'detail', 'Vad lyckades en svensk forskare göra under andra världskriget?', ['Förstå hur Tyskland skickade hemliga meddelanden', 'Bygga ett nytt flygplan', 'Bli agent i Tyskland', 'Leda en grupp partisaner'],
     'Under andra världskriget lyckades en svensk forskare på bara några veckor förstå hur Tyskland skickade hemliga meddelanden genom Sverige.', '{第二次世界大戦中|だいにじせかいたいせんちゅう}、あるスウェーデンの{研究者|けんきゅうしゃ}が、ドイツがスウェーデン{経由|けいゆ}で{送|おく}っていた{秘密|ひみつ}の{通信|つうしん}の{仕組|しく}みを、わずか{数週間|すうしゅうかん}で{解|と}き{明|あ}かしました。'),
  ch('q4', 'usage', 'Vad är en lägesbild?', ['En samlad bild av hur allt ser ut just nu', 'Ett fotografi från ett flygplan', 'En karta över floder och skogar', 'Ett hemligt meddelande'],
     'All denna kunskap samlades till slut till en lägesbild, en bild av hur allt såg ut just då, för den som skulle fatta beslut.', 'すべての{情報|じょうほう}は{最後|さいご}に、{決定|けってい}を{下|くだ}す{人|ひと}のための{状況|じょうきょう}の{全体像|ぜんたいぞう}にまとめられました。'),
  tf('q5', 'inference', 'Partisanerna klarade sig ofta utan hjälp från befolkningen.', False,
     'De var ofta beroende av hjälp från befolkningen, som gav dem mat och berättade var fienden fanns.', 'パルチザンは、{食料|しょくりょう}をくれたり{敵|てき}の{居場所|いばしょ}を{教|おし}えてくれたりする{住民|じゅうみん}の{助|たす}けに{頼|たよ}ることが{多|おお}くありました。')])
conv = ('Ni pratar om spaning, spioner och hemliga meddelanden.',
 ['Varför tror du att kunskap om fienden är så viktig i krig?', 'Har du sett en film eller läst en bok om spioner? Vad handlade den om?',
  'Är det rätt att länder spionerar på varandra i fredstid? Varför eller varför inte?', 'Varför tror du att en svag sida kan vinna ett asymmetriskt krig?'])
fd(478, 'underrattelse-och-spaning', 'Underrättelse och spaning', '{情報|じょうほう}と{偵察|ていさつ}',
   'Lär dig förklara hur arméer har samlat kunskap om fienden, från spaning på marken till hemliga meddelanden och agenter. Du kan också beskriva hur en svag sida kan slåss mot en mycket starkare.',
   '{地上|ちじょう}の{偵察|ていさつ}から{秘密|ひみつ}の{通信|つうしん}や{工作員|こうさくいん}まで、{軍隊|ぐんたい}が{敵|てき}についての{情報|じょうほう}をどのように{集|あつ}めてきたかを{説明|せつめい}できるようになります。また、{弱|よわ}い{側|がわ}がはるかに{強|つよ}い{相手|あいて}とどう{戦|たたか}うかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', 'underrättelse'])
