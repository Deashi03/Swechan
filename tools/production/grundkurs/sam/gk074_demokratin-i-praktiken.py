import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.debattartikel.1', defSv='En text i en tidning där någon förklarar vad hen tycker och försöker få andra att hålla med.',
    examples=[{'sv': 'Läkarna skrev en debattartikel om vården.', 'ja': '{医師|いし}たちは{医療|いりょう}について{意見記事|いけんきじ}を{書|か}きました。'},
              {'sv': 'Många läste och diskuterade hennes debattartikel.', 'ja': '{多|おお}くの{人|ひと}が{彼女|かのじょ}の{意見記事|いけんきじ}を{読|よ}んで{議論|ぎろん}しました。'}],
    explanation={'sv': 'En debattartikel skrivs ofta av politiker, forskare eller föreningar som vill att något ska förändras. Den visar tydligt vad den som skriver tycker, och den ger argument för det. Många svenska tidningar har en egen sida för debattartiklar.',
                 'ja': '「debattartikel」は、{何|なに}かを{変|か}えたいと{考|かんが}える{政治家|せいじか}、{研究者|けんきゅうしゃ}、{団体|だんたい}などがよく{書|か}く{記事|きじ}です。{書|か}き{手|て}の{意見|いけん}がはっきり{示|しめ}され、その{根拠|こんきょ}も{書|か}かれています。スウェーデンの{多|おお}くの{新聞|しんぶん}には、{意見記事|いけんきじ}のための{専用|せんよう}ページがあります。'})
fix('s.insändare.1', explanation={
    'sv': 'En insändare är kortare än en debattartikel och skrivs av vanliga läsare. Den handlar ofta om saker nära en själv, till exempel skolan, bussarna eller en park. Insändare finns särskilt i tidningar för en stad eller en kommun.',
    'ja': '「insändare」は{意見記事|いけんきじ}より{短|みじか}く、{一般|いっぱん}の{読者|どくしゃ}が{書|か}くものです。{学校|がっこう}、バス、{公園|こうえん}など、{身近|みぢか}なことについて{書|か}かれることが{多|おお}く、{特|とく}に{町|まち}や{市町村|しちょうそん}の{新聞|しんぶん}によく{載|の}っています。'})
fix('s.intresseorganisation.1', examples=[
    {'sv': 'Flera intresseorganisationer protesterade mot förslaget.', 'ja': 'いくつもの{利益団体|りえきだんたい}がその{提案|ていあん}に{抗議|こうぎ}しました。'},
    {'sv': 'Studenternas intresseorganisation vill ha billigare bostäder för studenter.', 'ja': '{学生|がくせい}の{利益団体|りえきだんたい}は、{学生|がくせい}のためにもっと{安|やす}い{住宅|じゅうたく}を{求|もと}めています。'}],
    explanation={'sv': 'Föreningar för arbetare, för äldre och för miljön är exempel på intresseorganisationer. De försöker påverka beslut, till exempel genom att skriva debattartiklar, träffa politiker och ordna demonstrationer.',
                 'ja': '{労働者|ろうどうしゃ}の{団体|だんたい}、お{年寄|としよ}りの{団体|だんたい}、{環境団体|かんきょうだんたい}などが「intresseorganisation」の{例|れい}です。{意見記事|いけんきじ}を{書|か}いたり、{政治家|せいじか}に{会|あ}ったり、デモを{開|ひら}いたりして、{決定|けってい}に{影響|えいきょう}を{与|あた}えようとします。'})
fix('s.rättsstat.1', explanation={
    'sv': 'I en rättsstat gäller samma lagar för alla, och makthavarna får bara använda sin makt så som lagen säger. Ingen får straffas utan att en oberoende domstol först har tittat noga på saken. Rättsstaten skyddar människor mot maktmissbruk.',
    'ja': '「rättsstat」では、すべての{人|ひと}に{同|おな}じ{法律|ほうりつ}が{適用|てきよう}され、{権力者|けんりょくしゃ}も{法律|ほうりつ}の{定|さだ}める{範囲|はんい}でしか{権力|けんりょく}を{使|つか}えません。{独立|どくりつ}した{裁判所|さいばんしょ}がまずきちんと{審理|しんり}しないかぎり、{誰|だれ}も{罰|ばっ}せられることはありません。{法治国家|ほうちこっか}は{人々|ひとびと}を{権力|けんりょく}の{乱用|らんよう}から{守|まも}ります。'})
fix('s.röstmottagare.1', examples=[
    {'sv': 'Röstmottagaren ville se mitt körkort.', 'ja': '{係員|かかりいん}は{私|わたし}の{運転免許証|うんてんめんきょしょう}を{見|み}たいと{言|い}いました。'},
    {'sv': 'Studenter arbetar ofta som röstmottagare på valdagen.', 'ja': '{学生|がくせい}はよく{投票日|とうひょうび}に{投票所|とうひょうじょ}の{係員|かかりいん}として{働|はたら}きます。'}])

reading = ('Demokratin i praktiken', [
 'En demokrati behöver mer än fria val. Medborgarna måste också kunna framföra vad de tycker mellan valen. Man kan till exempel skriva en insändare i tidningen. En insändare är kort och handlar ofta om något nära, som skolan eller bussarna. En debattartikel är längre och har fler argument.',
 'Många grupper samarbetar i en intresseorganisation, till exempel för studenter, för bönder eller för miljön. Företag och föreningar kan också betala en lobbyist. Lobbyistens arbete är att träffa politiker och försöka påverka deras beslut. En del tycker att lobbyister har för stor makt, andra att de ger politikerna viktig kunskap.',
 'En demokratisk stat måste också vara en rättsstat. Det betyder att alla, också makthavarna, måste följa lagen. De statliga myndigheterna ska behandla alla lika, och domstolarna ska vara oberoende.',
 'Själva valet följer också tydliga regler. I vallokalen tar en röstmottagare emot ens kuvert och lägger det i en valurna. Ingen får öppna valurnan förrän vallokalen har stängt. Sedan räknar röstmottagarna rösterna.',
 'Alla dessa delar hänger ihop. Fria val, fria tidningar och en rättsstat behövs för att folket ska kunna lita på demokratin.'],
 [ch('q1', 'detail', 'Vad är skillnaden mellan en insändare och en debattartikel?', ['En debattartikel är längre och har fler argument', 'En insändare är längre', 'En insändare skrivs bara av politiker', 'En debattartikel handlar alltid om skolan'],
     'En debattartikel är längre och har fler argument.', '{意見記事|いけんきじ}のほうが{長|なが}く、{根拠|こんきょ}も{多|おお}く{書|か}かれています。'),
  ch('q2', 'usage', 'Vilket ord passar? ”En person som får betalt för att påverka politiker är en …”', ['lobbyist', 'röstmottagare', 'insändare', 'rättsstat'],
     'Lobbyistens arbete är att träffa politiker och försöka påverka deras beslut.', '{政治家|せいじか}に{会|あ}って{決定|けってい}に{影響|えいきょう}を{与|あた}えようとするのが「lobbyist（ロビイスト）」の{仕事|しごと}です。'),
  tf('q3', 'detail', 'Röstmottagaren får öppna valurnan när som helst under valdagen.', False,
     'Ingen får öppna valurnan förrän vallokalen har stängt.', '{投票所|とうひょうじょ}が{閉|し}まるまで、だれも{投票箱|とうひょうばこ}を{開|あ}けてはいけません。'),
  ch('q4', 'inference', 'Vad betyder det att också makthavarna måste följa lagen?', ['Ingen står över lagen', 'Makthavarna skriver lagen bara för andra', 'Bara folket måste följa lagen', 'Domstolarna bestämmer över makthavarna i allt'],
     'Det betyder att alla, också makthavarna, måste följa lagen.', '{権力者|けんりょくしゃ}も{含|ふく}めて、だれも{法律|ほうりつ}より{上|うえ}にはいないということです。'),
  tf('q5', 'inference', 'Alla tycker att lobbyister är bra för demokratin.', False,
     'En del tycker att lobbyister har för stor makt, andra att de ger politikerna viktig kunskap.', 'ロビイストの{力|ちから}は{大|おお}きすぎると{考|かんが}える{人|ひと}もいれば、{政治家|せいじか}に{大切|たいせつ}な{知識|ちしき}を{与|あた}えると{考|かんが}える{人|ひと}もいます。')])
conv = ('Ni pratar om hur medborgare kan påverka och om hur ett val går till.',
 ['Har du läst en insändare eller en debattartikel som du höll med om?', 'Vilken intresseorganisation skulle du vilja vara med i?',
  'Ska lobbyister få träffa politiker? Varför eller varför inte?', 'Hur går det till när man röstar i Japan?'])
gk(74, 'demokratin-i-praktiken', 'Demokratin i praktiken', '{実際|じっさい}の{民主主義|みんしゅしゅぎ}',
   'Lär dig hur medborgare och grupper försöker påverka mellan valen, vad en rättsstat är och hur rösterna tas emot på valdagen.',
   '{選挙|せんきょ}と{選挙|せんきょ}の{間|あいだ}に{市民|しみん}や{団体|だんたい}がどのように{影響|えいきょう}を{与|あた}えようとするのか、{法治国家|ほうちこっか}とは{何|なに}か、そして{投票日|とうひょうび}に{票|ひょう}がどのように{受|う}け{取|と}られるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati'],
   factSources=[('I vallokalen lämnar väljaren sina valkuvert till röstmottagaren, som lägger dem i valurnan.', 'Vallagen (2005:837) 7 kap. (riksdagen.se); Valmyndigheten (val.se)', 'årligen'),
                ('Röstmottagarna räknar rösterna i vallokalen när röstningen har avslutats.', 'Vallagen (2005:837) 11 kap. (riksdagen.se); Valmyndigheten (val.se)', 'årligen')])
