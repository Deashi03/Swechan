import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','undervisning']

# Senses moved forward to Studiesvenska: rewritten only where the strict vocabulary check stopped them (same meaning).
set_sense('s.litteratur.1',defSv='Böcker och andra texter som författare skriver för att berätta något, inte för att ge fakta.',
  defJa='{事実|じじつ}を{伝|つた}えるためではなく、{何|なに}かを{語|かた}るために{作家|さっか}が{書|か}く{本|ほん}やその{他|た}の{文章|ぶんしょう}。')
set_sense('s.litteratur.2',examples=[{'sv':'Det finns mycket litteratur om svensk historia.','ja':'スウェーデンの{歴史|れきし}については、たくさんの{文献|ぶんけん}があります。'}])
set_sense('s.tidskrift.1',defSv='En tidning som kommer ut några gånger per år och ofta har ett visst ämne.',
  usageNote={'sv':'En tidskrift är själva tidningen som kommer ut flera gånger per år. En artikel är en av texterna i den.',
    'ja':'「tidskrift」は{年|ねん}に{何度|なんど}か{出|で}る{雑誌|ざっし}そのものです。「artikel」はその{中|なか}の{一|ひと}つひとつの{文章|ぶんしょう}です。'},
  synonyms=[{'senseId':'s.publikation.1','relation':'related'}])
set_sense('s.upplaga.1',defSv='Hur många av en tidning eller en bok som trycks varje gång.',
  examples=[{'sv':'Tidningens upplaga har blivit mindre varje år.','ja':'その{新聞|しんぶん}の{発行部数|はっこうぶすう}は{毎年|まいとし}{減|へ}っています。'},
            {'sv':'Tidningen trycks i en upplaga på 20 000.','ja':'その{新聞|しんぶん}は2{万部|まんぶ}{印刷|いんさつ}されています。'}])
set_sense('s.upplaga.2',defSv='Alla böcker som trycks på samma gång. En ny upplaga kan vara lite ändrad.',
  examples=[{'sv':'Boken kom ut i en ny upplaga med fler bilder.','ja':'その{本|ほん}は{写真|しゃしん}を{増|ふ}やした{新版|しんぱん}で{出|で}ました。'},
            {'sv':'På kursen läser vi den fjärde upplagan från 2023.','ja':'この{講座|こうざ}では2023{年|ねん}の{第|だい}4{版|はん}を{読|よ}みます。'}],
  explanation={'sv':'En upplaga av en bok är alla böcker som trycks på samma gång. När en bok kommer i en ny upplaga kan sidorna och kapitlen vara ändrade. Därför står det ofta på kursens lista vilken upplaga man ska läsa.',
    'ja':'{本|ほん}の「upplaga」は、{同|おな}じときに{印刷|いんさつ}された{本|ほん}のすべてです。{新|あたら}しい{版|はん}が{出|で}ると、ページや{章|しょう}が{変|か}わっていることがあります。そのため、{講座|こうざ}の{文献|ぶんけん}リストには、どの{版|はん}を{読|よ}むかがよく{書|か}かれています。'})
set_sense('s.sammanfattning.1',explanation={'sv':'En sammanfattning är en kort text som säger det viktigaste från en längre text. I en artikel av forskare står den ofta i början.',
  'ja':'「sammanfattning」は、{長|なが}い{文章|ぶんしょう}から{大切|たいせつ}なことだけを{述|の}べる{短|みじか}い{文章|ぶんしょう}です。{研究者|けんきゅうしゃ}の{論文|ろんぶん}では、たいてい{始|はじ}めにあります。'},
  synonyms=[{'senseId':'s.sammanfatta.1','relation':'related'}])
set_sense('s.nyckelord.1',defSv='Ett av de viktigaste orden i en text, som visar vilket ämne texten har.')
set_sense('s.skumma.1',defSv='Bilda många små bubblor.',examples=[{'sv':'Tvålen skummar mycket.','ja':'その{石|せっ}けんはよく{泡立|あわだ}ちます。'}])
set_sense('s.skumma.2',
  examples=[{'sv':'Jag hann bara skumma artikeln.','ja':'その{記事|きじ}はざっと{目|め}を{通|とお}す{時間|じかん}しかありませんでした。'},
            {'sv':'Skumma först texten och läs den sedan noga.','ja':'まず{文章|ぶんしょう}にざっと{目|め}を{通|とお}し、それから{丁寧|ていねい}に{読|よ}みなさい。'}],
  collocations=['skumma en text','skumma igenom något'],
  explanation={'sv':'Den som skummar en text läser den snabbt, hoppar över mycket och tittar mest efter de viktiga orden. Man skummar för att se om texten är viktig eller för att hitta något i den. Motsatsen är att läsa noga.',
    'ja':'{文章|ぶんしょう}を「skumma」する{人|ひと}は、たくさん{飛|と}ばしながら{速|はや}く{読|よ}み、おもに{大切|たいせつ}な{言葉|ことば}を{探|さが}します。その{文章|ぶんしょう}が{大切|たいせつ}かどうかを{見|み}るため、または{中|なか}から{何|なに}かを{見|み}つけるためにざっと{読|よ}みます。{反対|はんたい}は{丁寧|ていねい}に{読|よ}むことです。'})
set_sense('s.fördjupa.1',explanation={'sv':'Att fördjupa betyder att gå djupare in i ett ämne. Man fördjupar sina kunskaper eller ett arbete. Formen fördjupa sig i betyder att man lägger mycket tid på något och lär sig det ordentligt: Han fördjupade sig i japansk historia.',
  'ja':'「fördjupa」は、あるテーマをより{深|ふか}く{学|まな}ぶことです。{知識|ちしき}や{作品|さくひん}などを{深|ふか}めるときに{使|つか}います。「fördjupa sig i」の{形|かたち}は、{何|なに}かに{時間|じかん}をかけてしっかり{学|まな}ぶという{意味|いみ}です：Han fördjupade sig i japansk historia（{彼|かれ}は{日本|にほん}の{歴史|れきし}を{深|ふか}く{学|まな}んだ）。'})

E=[
n('artikel','en artikeln artiklar artiklarna','A2',
  s('{記事|きじ}、{論文|ろんぶん}','En text om ett visst ämne i en tidning eller på nätet.','{新聞|しんぶん}やネットなどに{載|の}っている、あるテーマについての{文章|ぶんしょう}。',
    'Jag läste en intressant artikel om hur man sover bättre.','よく{眠|ねむ}る{方法|ほうほう}についての{面白|おもしろ}い{記事|きじ}を{読|よ}みました。',
    order=1,lab='text',coll=['skriva en artikel','en artikel om något','en vetenskaplig artikel'],
    ex2=('Forskarna skrev en artikel om sina resultat.','{研究者|けんきゅうしゃ}たちは{自分|じぶん}たちの{結果|けっか}について{論文|ろんぶん}を{書|か}きました。'),
    expl=('En artikel är en text om ett ämne. I tidningen läser man artiklar om nyheter, och på universitetet läser man vetenskapliga artiklar där forskare berättar om sina studier. En sådan artikel börjar ofta med en kort text som säger det viktigaste.',
          '「artikel」は、あるテーマについての{文章|ぶんしょう}です。{新聞|しんぶん}ではニュースの{記事|きじ}を{読|よ}み、{大学|だいがく}では{研究者|けんきゅうしゃ}が{自分|じぶん}の{研究|けんきゅう}について{書|か}いた{学術論文|がくじゅつろんぶん}を{読|よ}みます。そのような{論文|ろんぶん}は、たいてい{大事|だいじ}なことをまとめた{短|みじか}い{文章|ぶんしょう}で{始|はじ}まります。')),
  s('{商品|しょうひん}、{品物|しなもの}','En sak som man kan köpa i en affär.','{店|みせ}で{買|か}える{物|もの}。',
    'Affären säljer artiklar för hemmet.','その{店|みせ}は{家庭用品|かていようひん}を{売|う}っています。',
    order=2,lab='sak att köpa',lv='B2'),
  s('（{文法|ぶんぽう}の）{冠詞|かんし}','Ett litet ord som en eller ett, som står före ett ord för en sak eller en person.','「en」や「ett」のように、{物|もの}や{人|ひと}を{表|あらわ}す{語|ご}の{前|まえ}に{置|お}く{短|みじか}い{語|ご}。',
    'Japanska har ingen artikel, men svenska har en och ett.','{日本語|にほんご}には{冠詞|かんし}がありませんが、スウェーデン{語|ご}には「en」と「ett」があります。',
    order=3,lab='grammatik',lv='B1'),
  inv=('SO',1)),
a('översiktlig','översiktligt översiktliga översiktliga','B2',
  s('{概略|がいりゃく}の、{大|おお}まかな','Som tar upp det viktigaste av allt, utan att gå in på små saker.','{細|こま}かいことには{触|ふ}れずに、{全体|ぜんたい}の{大事|だいじ}なことを{取|と}り{上|あ}げる。',
    'Boken ger en översiktlig bild av ämnet.','その{本|ほん}は、このテーマの{全体像|ぜんたいぞう}を{大|おお}まかに{示|しめ}しています。',
    order=1,lab='bara det viktigaste',coll=['en översiktlig bild','översiktligt beskriva','en översiktlig genomgång'],
    ex2=('Läraren förklarade översiktligt hur forskningen har gått till.','{先生|せんせい}は、{研究|けんきゅう}がどのように{行|おこな}われてきたかを{大|おお}まかに{説明|せつめい}しました。'),
    expl=('En översiktlig text visar hela ämnet men går inte djupt in i det. Den är bra att läsa först, innan man fördjupar sig. Översikt är substantivet: en översiktlig bok ger en översikt. Motsatsen är en utförlig text, som tar med mycket.',
          '「översiktlig」な{文章|ぶんしょう}は、テーマ{全体|ぜんたい}を{示|しめ}しますが、{深|ふか}く{立|た}ち{入|い}りません。{深|ふか}く{学|まな}ぶ{前|まえ}に、まず{読|よ}むのに{向|む}いています。{名詞|めいし}は「översikt」で、「översiktlig」な{本|ほん}は{概要|がいよう}を{示|しめ}します。{反対|はんたい}は、たくさんのことを{含|ふく}む「utförlig（{詳|くわ}しい）」な{文章|ぶんしょう}です。')),
  s('{見|み}やすい、わかりやすく{整理|せいり}された','Som är ordnat så att man snabbt ser allt.','すぐに{全体|ぜんたい}が{見|み}えるように{整理|せいり}されている。',
    'Tabellen är tydlig och översiktlig.','その{表|ひょう}ははっきりしていて{見|み}やすいです。',
    order=2,lab='lätt att se'),
  inv='SO'),
]
order=['s.litteratur.2','artikel','s.tidskrift.1','s.kapitel.1','s.upplaga.2','s.sammanfattning.1','s.nyckelord.1','s.skumma.2','översiktlig','s.fördjupa.1']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('En lång lista',[
 'Kenjis kurs har en lång lista med litteratur: två böcker, fem artiklar och några kapitel ur andra böcker. Han blir lite rädd. Hur ska han hinna läsa allt?',
 'Karin ger honom några råd. – Läs först sammanfattningen i början av varje artikel, och titta på nyckelorden. Då vet du snabbt vad texten tar upp.',
 '– Alla texter behöver du inte läsa noga, säger hon. Några kan du skumma. Men den här artikeln ska du läsa mycket noga. Den kom ut i en känd tidskrift och är viktig för kursen.',
 'Kenji köper en av böckerna. Sedan ser han att kursen ska använda den nya upplagan, inte den gamla. Den nya har ett kapitel till. Som tur är kan han byta boken.',
 'Den första boken är översiktlig: den visar hela ämnet utan att gå djupt in i det. I slutet av kursen ska studenterna välja en egen fråga och fördjupa sig i den.'],
 [ch('q1','detail','Vad finns på kursens lista?',['Böcker, artiklar och kapitel ur andra böcker','Bara två böcker','Bara artiklar från nätet','Filmer och böcker'],'… två böcker, fem artiklar och några kapitel ur andra böcker.','{本|ほん}が2{冊|さつ}、{論文|ろんぶん}が5{本|ほん}、そしてほかの{本|ほん}のいくつかの{章|しょう}です。'),
  ch('q2','usage','Vad betyder det att skumma en text?',['Att läsa den snabbt utan att läsa allt','Att läsa den mycket noga','Att skriva en sammanfattning av den','Att läsa den högt'],'– Alla texter behöver du inte läsa noga, säger hon. Några kan du skumma.','すべてを{読|よ}まずに、ざっと{読|よ}むことです。'),
  ch('q3','cause','Varför byter Kenji boken?',['Kursen ska använda den nya upplagan','Boken var för dyr','Han hade redan läst den','Den nya boken saknar ett kapitel'],'Sedan ser han att kursen ska använda den nya upplagan, inte den gamla.','{講座|こうざ}では{古|ふる}い{版|はん}ではなく{新|あたら}しい{版|はん}を{使|つか}うからです。'),
  tf('q4','detail','Karin säger att man kan läsa sammanfattningen först.',True,'– Läs först sammanfattningen i början av varje artikel, och titta på nyckelorden.','カリンは、まず{各論文|かくろんぶん}の{始|はじ}めにある{要約|ようやく}を{読|よ}むように{言|い}っています。'),
  tf('q5','inference','Den första boken går djupt in i några små delar av ämnet.',False,'Den första boken är översiktlig: den visar hela ämnet utan att gå djupt in i det.','その{本|ほん}はテーマ{全体|ぜんたい}を{大|おお}まかに{示|しめ}していて、{深|ふか}くは{立|た}ち{入|い}りません。')])
conv=('Ni pratar om hur man läser mycket text på kort tid.',
 ['Hur gör du när du har mycket att läsa?','När räcker det att skumma en text, och när måste man läsa noga?','Läser du sammanfattningen först eller sist?','Vilket ämne skulle du vilja fördjupa dig i?'])
module('lasa-kurslitteratur','SWC-KUL-07-04-05','{講座|こうざ}の{文献|ぶんけん}を{読|よ}む',
 'Hur man tar sig igenom litteraturen på en kurs: vilka sorters texter som finns, hur man snabbt ser vad en text handlar om, när man kan läsa snabbt och när man måste läsa noga, och hur man går djupare in i ett ämne.',
 '{講座|こうざ}の{文献|ぶんけん}の{読|よ}み{方|かた}を{学|まな}びます。どんな{種類|しゅるい}の{文章|ぶんしょう}があるか、{文章|ぶんしょう}の{内容|ないよう}をすばやくつかむ{方法|ほうほう}、ざっと{読|よ}んでよいときと{丁寧|ていねい}に{読|よ}むべきとき、そしてテーマを{深|ふか}く{学|まな}ぶ{方法|ほうほう}がわかります。',
 'B2',[prev('m.grupparbetet')],words,reading,conv,E,4867+26)
