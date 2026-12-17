import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','argumentation','källor']

# Strict vocabulary: core words + earlier Studiesvenska modules only (also in the other senses of the headwords).
set_sense('s.källa.2',examples=[{'sv':'Vattnet från källan är kallt och gott.','ja':'{泉|いずみ}の{水|みず}は{冷|つめ}たくておいしいです。'}])
set_sense('s.tillförlitlig.1',examples=[
  {'sv':'Hans berättelse var tydlig och tillförlitlig.','ja':'{彼|かれ}の{話|はなし}ははっきりしていて、{信頼|しんらい}できるものでした。'},
  {'sv':'Siffrorna i den gamla tabellen är inte särskilt tillförlitliga.','ja':'{古|ふる}い{表|ひょう}の{数字|すうじ}は、あまり{信頼|しんらい}できません。'}],
  explanation={'sv':'Tillförlitlig säger något om en uppgift eller en berättelse: stämmer den, och kunde personen verkligen veta det? En person kan vara ärlig och ändå minnas fel. Då är personen ärlig, men berättelsen är inte tillförlitlig. En tillförlitlig källa är en källa som brukar ha rätt.',
    'ja':'「tillförlitlig」は{情報|じょうほう}や{話|はなし}について{使|つか}います。それが{事実|じじつ}と{合|あ}っているか、その{人|ひと}は{本当|ほんとう}にそれを{知|し}ることができたか、ということです。{正直|しょうじき}な{人|ひと}でも、{記憶|きおく}が{間違|まちが}っていることがあります。そのとき、{人|ひと}は{正直|しょうじき}でも、{話|はなし}は「tillförlitlig」ではありません。「en tillförlitlig källa」は、ふだん{正|ただ}しい{情報|じょうほう}を{伝|つた}える{情報源|じょうほうげん}のことです。'})
set_sense('s.belägg.1',explanation={'sv':'Belägg är fakta, siffror eller exempel som visar att det man säger stämmer. Ordet liknar bevis, men ett belägg är ofta inte lika säkert: det visar att något troligen är sant. Med belägg kan man underbygga det man påstår, men man kan sällan bevisa något helt. Det finns inga belägg betyder att ingen har kunnat visa att det stämmer.',
  'ja':'「belägg」は、{言|い}っていることが{正|ただ}しいことを{示|しめ}す{事実|じじつ}、{数字|すうじ}、{例|れい}のことです。「bevis（{証拠|しょうこ}）」に{似|に}ていますが、それほど{確|たし}かではないことが{多|おお}く、{何|なに}かがおそらく{本当|ほんとう}だということを{示|しめ}します。{裏付|うらづ}けがあれば{主張|しゅちょう}を「underbygga（{裏付|うらづ}ける）」ことはできますが、{完全|かんぜん}に「bevisa（{証明|しょうめい}する）」ことはめったにできません。「Det finns inga belägg」は、{誰|だれ}も{正|ただ}しいと{示|しめ}せていないという{意味|いみ}です。'})
set_sense('s.referens.2',explanation={'sv':'I vetenskapliga texter visar man med referenser var man har hittat sina uppgifter. En referens består av en kort uppgift i texten, till exempel (Berg 2020), och en full uppgift i en lista sist i texten. Lärare brukar säga vilket system för referenser man ska använda.',
  'ja':'{学術的|がくじゅつてき}な{文章|ぶんしょう}では、referens によって{情報|じょうほう}をどこで{見|み}つけたかを{示|しめ}します。referens は、{本文|ほんぶん}の{中|なか}の（Berg 2020）のような{短|みじか}い{表示|ひょうじ}と、{文章|ぶんしょう}の{最後|さいご}の{一覧|いちらん}にある{詳|くわ}しい{情報|じょうほう}からなります。どの{書|か}き{方|かた}を{使|つか}うかは、たいてい{先生|せんせい}が{指示|しじ}します。'})
set_sense('s.referens.1',defSv='En person, till exempel en tidigare chef, som kan berätta hur man är på jobbet när man söker ett nytt jobb.',
  defJa='{前|まえ}の{上司|じょうし}など、{新|あたら}しい{仕事|しごと}に{応募|おうぼ}するときに、その{人|ひと}が{職場|しょくば}でどうだったかを{話|はな}せる{人|ひと}。')
set_sense('s.hänvisa.2',explanation={'sv':'Man hänvisar till en källa, en bok eller en artikel. Det betyder att man visar den som läser var en uppgift kommer ifrån eller var man kan läsa mer. I vetenskapliga texter ska man alltid hänvisa till sina källor.',
  'ja':'「hänvisa till（〜を{参照|さんしょう}させる）」の{形|かたち}で、{情報源|じょうほうげん}、{本|ほん}、{記事|きじ}などについて{使|つか}います。{情報|じょうほう}がどこから{来|き}たか、どこでもっと{読|よ}めるかを{読|よ}む{人|ひと}に{示|しめ}すことです。{学術的|がくじゅつてき}な{文章|ぶんしょう}では、いつも{情報源|じょうほうげん}を{示|しめ}さなければなりません。'},
  usageNote={'sv':'När man hänvisar till en källa i en text skriver man en referens. Hänvisa är alltså det man gör, och referensen är det som står i texten.',
    'ja':'{文章|ぶんしょう}の{中|なか}で{情報源|じょうほうげん}を「hänvisa」するときは、referens（{出典|しゅってん}の{表示|ひょうじ}）を{書|か}きます。つまり「hänvisa」はすること、referens は{文章|ぶんしょう}に{書|か}かれたものです。'},
  synonyms=[{'senseId':'s.referera.1','relation':'near'},{'senseId':'s.hänvisning.1','relation':'related'}])
set_sense('s.hänvisa.1',examples=[
  {'sv':'Försäkringskassan hänvisade honom till Skatteverket.','ja':'{社会保険庁|しゃかいほけんちょう}は{彼|かれ}に{税務署|ぜいむしょ}へ{行|い}くよう{案内|あんない}しました。'},
  {'sv':'Hon blev hänvisad till en annan person på kontoret.','ja':'{彼女|かのじょ}は、{事務所|じむしょ}の{別|べつ}の{人|ひと}のところへ{行|い}くように{言|い}われました。'}])
set_sense('s.citat.1',examples=[{'sv':'Boken börjar med ett citat av en känd författare.','ja':'その{本|ほん}は、{有名|ゆうめい}な{作家|さっか}の{言葉|ことば}の{引用|いんよう}で{始|はじ}まります。'}])
set_sense('s.citera.1',defSv='Säga eller skriva exakt samma ord som någon annan har sagt eller skrivit, och säga vem de kommer ifrån.',
  examples=[{'sv':'Hon citerar en forskare i sin text.','ja':'{彼女|かのじょ}は{文章|ぶんしょう}の{中|なか}で、ある{研究者|けんきゅうしゃ}の{言葉|ことば}を{引用|いんよう}しています。'},
            {'sv':'Tidningen citerade politikern fel.','ja':'その{新聞|しんぶん}は{政治家|せいじか}の{言葉|ことば}を{間違|まちが}って{引用|いんよう}しました。'}],
  explanation={'sv':'När man citerar använder man exakt samma ord som källan och sätter dem inom citattecken. Man måste också skriva var citatet kommer ifrån. I en egen text för en kurs ska man inte citera för mycket; det är bättre att berätta om innehållet med egna ord.',
    'ja':'「citera」するときは、{情報源|じょうほうげん}とまったく{同|おな}じ{言葉|ことば}を{使|つか}い、かぎかっこ（citattecken）でくくります。{引用|いんよう}がどこから{来|き}たのかも{書|か}かなければなりません。{授業|じゅぎょう}のために{書|か}く{自分|じぶん}の{文章|ぶんしょう}では、あまり{引用|いんよう}しすぎず、{自分|じぶん}の{言葉|ことば}で{内容|ないよう}を{伝|つた}えるほうがよいです。'})

E=[
v('framgå','4 framgår framgick framgått framgå','B2',
  s('（〜から）{明|あき}らかになる、わかる','Bli tydligt för den som läser eller lyssnar, utan att det sägs rakt ut.','はっきり{言|い}われていなくても、{読|よ}んだり{聞|き}いたりする{人|ひと}にわかる。',
    'Av tabellen framgår det att fler kvinnor än män läser vid universitetet.','{表|ひょう}から、{大学|だいがく}で{学|まな}ぶ{人|ひと}は{男性|だんせい}より{女性|じょせい}のほうが{多|おお}いことがわかります。',
    coll=['det framgår av … att …','framgå tydligt','som framgår av texten'],
    ex2=('Som framgick av hennes mejl var hon inte nöjd.','{彼女|かのじょ}のメールからわかったように、{彼女|かのじょ}は{満足|まんぞく}していませんでした。'),
    expl=('Det som framgår av en text, en tabell eller ett samtal kan man förstå när man läser eller lyssnar, även om ingen säger det rakt ut. Man säger nästan alltid det framgår av … att … eller som framgår av …. Ordet är vanligt i formella och vetenskapliga texter; i vardagen säger man oftare att man ser eller förstår något.',
          '{文章|ぶんしょう}や{表|ひょう}、{会話|かいわ}から「framgå」することは、だれもはっきり{言|い}っていなくても、{読|よ}んだり{聞|き}いたりすればわかることです。ほとんどいつも「det framgår av … att …（〜から…ということがわかる）」や「som framgår av …（〜からわかるように）」の{形|かたち}で{使|つか}います。かたい{文章|ぶんしょう}や{学術的|がくじゅつてき}な{文章|ぶんしょう}によく{出|で}てきます。ふだんは「se（{見|み}る）」や「förstå（わかる）」と{言|い}うことが{多|おお}いです。'),
    note=('Det som framgår är det man förstår, inte personen som läser: man säger det framgår av texten, men inte jag framgår.','「framgå」するのはわかる{内容|ないよう}で、{読|よ}む{人|ひと}ではありません。「det framgår av texten」とは{言|い}いますが、「jag framgår」とは{言|い}いません。')),
  inv='SO'),
]
order=['s.källa.1','s.författare.1','s.tillförlitlig.1','s.belägg.1','s.referens.2','s.hänvisa.2','s.citat.1','s.citera.1','s.ange.1','framgå']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Var kommer siffran ifrån?',[
 'Kenji lämnar in sin text om mobiler och hur länge unga sover. Två dagar senare får han ett mejl från Karin. Hon tycker att texten är intressant, men hon har en viktig fråga: ”Du skriver att unga sover sju timmar per natt. Vilken källa har du för det?”',
 'Kenji har hittat siffran på en sida på nätet. Han vet inte vem författaren är. ”En sida utan namn är ingen tillförlitlig källa”, skriver Karin. ”Du måste ha belägg för det du skriver. Använd hellre ett dokument från en myndighet eller en artikel av en forskare.”',
 'Sara hjälper Kenji på universitetet. De hittar ett dokument från en svensk myndighet. Av en tabell på sidan 12 framgår det hur länge barn och unga sover. – Nu måste du hänvisa till dokumentet i din text, säger Sara.',
 'Kenji skriver om texten. Han citerar en mening ur dokumentet och sätter citatet inom citattecken. Efter citatet anger han myndigheten, året och sidan. Sist i texten skriver han en lista med alla referenser.',
 '”Mycket bättre”, skriver Karin i nästa mejl. ”Nu kan den som läser själv kontrollera det du skriver.” Kenji förstår att en bra text inte bara säger vad man vet. Den visar också hur man vet det.'],
 [ch('q1','detail','Vad frågar Karin i sitt första mejl?',['Vilken källa Kenji har för siffran','Varför texten är så kort','När Kenji ska lämna in texten','Vem som har hjälpt Kenji'],'Vilken källa har du för det?','{数字|すうじ}の{情報源|じょうほうげん}は{何|なに}かと{聞|き}いています。'),
  ch('q2','cause','Varför är sidan på nätet ingen bra källa?',['Man vet inte vem som har skrivit den','Den är för gammal','Den är skriven på japanska','Den har för många siffror'],'Han vet inte vem författaren är. ”En sida utan namn är ingen tillförlitlig källa”, skriver Karin.','{著者|ちょしゃ}がだれかわからないので、{信頼|しんらい}できる{情報源|じょうほうげん}ではありません。'),
  ch('q3','detail','Vad framgår av tabellen på sidan 12?',['Hur länge barn och unga sover','Hur många unga som har en mobil','Vem som har skrivit dokumentet','Hur man skriver en referens'],'Av en tabell på sidan 12 framgår det hur länge barn och unga sover.','{表|ひょう}から、{子|こ}どもや{若者|わかもの}の{睡眠時間|すいみんじかん}がわかります。'),
  tf('q4','detail','Kenji skriver citatet med egna ord.',False,'Han citerar en mening ur dokumentet och sätter citatet inom citattecken.','{引用|いんよう}は{文書|ぶんしょ}の{文|ぶん}をそのまま{使|つか}い、かぎかっこに{入|い}れます。'),
  tf('q5','inference','Med referenserna kan den som läser själv kontrollera det Kenji skriver.',True,'Nu kan den som läser själv kontrollera det du skriver.','{出典|しゅってん}があるので、{読者|どくしゃ}は{自分|じぶん}で{確|たし}かめることができます。')])
conv=('Ni pratar om hur man vet om en källa går att lita på.',
 ['Vilka källor använder du när du vill veta något nytt?','Hur kan man se om en källa är tillförlitlig?','Varför ska man hänvisa till sina källor i en text?','När är det bra att citera, och när är det bättre att skriva med egna ord?'])
module('belagg-och-kallor','SWC-KUL-07-03-02','{根拠|こんきょ}と{情報源|じょうほうげん}',
 'Hur man visar var en uppgift kommer ifrån: att välja källor som går att lita på, att stödja det man skriver med belägg och att citera och hänvisa till andra texter på rätt sätt.',
 '{情報|じょうほう}の{出所|でどころ}の{示|しめ}し{方|かた}を{学|まな}びます。{信頼|しんらい}できる{情報源|じょうほうげん}を{選|えら}ぶこと、{書|か}くことを{根拠|こんきょ}で{裏付|うらづ}けること、そしてほかの{文章|ぶんしょう}を{正|ただ}しく{引用|いんよう}し、{参照|さんしょう}することがわかります。',
 'B1',[prev('m.pasta-och-havda')],words,reading,conv,E,4867+16)
