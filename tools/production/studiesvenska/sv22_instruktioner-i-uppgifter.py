import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','undervisning']

# Senses moved forward to Studiesvenska: rewritten only where the strict vocabulary check stopped them (same meaning).
set_sense('s.besvara.2',examples=[{'sv':'Han sa att han älskade henne, men hon besvarade inte hans kärlek.','ja':'{彼|かれ}は{彼女|かのじょ}を{愛|あい}していると{言|い}いましたが、{彼女|かのじょ}はその{愛|あい}に{応|こた}えませんでした。'}])
set_sense('s.formulera.1',examples=[{'sv':'Hon formulerade frågan på ett enkelt sätt.','ja':'{彼女|かのじょ}はその{質問|しつもん}をわかりやすい{言葉|ことば}で{表現|ひょうげん}しました。'}])
set_sense('s.redogöra.1',
  examples=[{'sv':'I början av texten redogör hon för sina källor.','ja':'{文章|ぶんしょう}の{始|はじ}めで、{彼女|かのじょ}は{使|つか}った{資料|しりょう}について{説明|せつめい}しています。'},
            {'sv':'Redogör kort för orsakerna till kriget.','ja':'{戦争|せんそう}の{原因|げんいん}について{簡単|かんたん}に{説明|せつめい}しなさい。'}],
  explanation={'sv':'Man redogör alltid för något: för det som hände, för sina källor eller för ett resultat. Ordet är formellt och vanligt i skolan och på jobbet. Att redogöra är mer än att räkna upp; man ska förklara så att det blir tydligt.',
               'ja':'「redogöra」は、いつも「för」といっしょに{使|つか}います：{出来事|できごと}、{資料|しりょう}、{結果|けっか}などについて{説明|せつめい}します。かたい{言葉|ことば}で、{学校|がっこう}や{仕事|しごと}でよく{使|つか}われます。ただ{並|なら}べるだけでなく、はっきりわかるように{説明|せつめい}することが{求|もと}められます。'})
set_sense('s.motivera.2',explanation={'sv':'Den som motiverar ett beslut eller ett val förklarar varför. I skolan får man ofta frågan: Kan du motivera ditt svar?',
  'ja':'{決定|けってい}や{選択|せんたく}の{理由|りゆう}を{説明|せつめい}することです。{学校|がっこう}ではよく「{答|こた}えの{理由|りゆう}を{説明|せつめい}できますか」と{聞|き}かれます。'})
set_sense('s.utgå-från.1',defSv='Använda något som grund när man tänker, arbetar eller planerar, och börja där.',
  examples=[{'sv':'En bra tolkning utgår från texten.','ja':'よい{解釈|かいしゃく}はテキストに{基|もと}づいています。'},
            {'sv':'Kursen utgick från studenternas egna frågor.','ja':'その{講座|こうざ}は、{学生|がくせい}{自身|じしん}の{質問|しつもん}を{出発点|しゅっぱつてん}にしていました。'}])
set_sense('s.utförlig.1',defSv='Som berättar mycket och tar med även små saker.',defJa='{小|ちい}さなことまで{含|ふく}めて、たくさん{述|の}べている。',
  explanation={'sv':'Utförlig betyder att något förklarar mycket och inte hoppar över något. En utförlig beskrivning svarar på de flesta frågor som man kan ha.',
               'ja':'「utförlig」は、たくさん{説明|せつめい}していて、{何|なに}も{飛|と}ばしていないという{意味|いみ}です。{詳|くわ}しい{説明|せつめい}なら、{持|も}ちそうな{疑問|ぎもん}のほとんどに{答|こた}えてくれます。'},
  usageNote={'sv':'Utförlig säger hur mycket en text berättar. Motsatsen är en kort text som bara säger det viktigaste.',
             'ja':'「utförlig」は、{文章|ぶんしょう}がどれだけ{詳|くわ}しく{述|の}べているかを{表|あらわ}します。{反対|はんたい}は、{大事|だいじ}なことだけを{述|の}べる{短|みじか}い{文章|ぶんしょう}です。'},
  synonyms=[{'senseId':'s.produktbeskrivning.1','relation':'related'}])
set_sense('s.kortfattad.1',explanation={'sv':'Den som är kortfattad säger eller skriver det viktigaste med få ord. Det är bra när man ringer 112, där varje sekund är viktig. Man kan också skriva en kortfattad text.',
  'ja':'「kortfattad」な{人|ひと}は、{大事|だいじ}なことを{少|すく}ない{言葉|ことば}で{話|はな}したり{書|か}いたりします。1{秒|びょう}1{秒|びょう}が{大切|たいせつ}な112{番|ばん}への{通報|つうほう}では、それがよいことです。「en kortfattad text（{簡潔|かんけつ}な{文章|ぶんしょう}）」のようにも{使|つか}います。'})

E=[
n('uppgift','en uppgiften uppgifter uppgifterna','A2',
  s('{課題|かだい}、{仕事|しごと}','Något som man ska göra, till exempel i skolan eller på jobbet.','{学校|がっこう}や{職場|しょくば}などで、しなければならないこと。',
    'Läraren ger oss en ny uppgift varje vecka.','{先生|せんせい}は{毎週|まいしゅう}、{私|わたし}たちに{新|あたら}しい{課題|かだい}を{出|だ}します。',
    lab='något man ska göra',order=1,coll=['få en uppgift','lämna in en uppgift','uppgiften är att …'],
    ex2=('Uppgiften är att skriva en text om din stad.','{課題|かだい}は、{自分|じぶん}の{町|まち}について{文章|ぶんしょう}を{書|か}くことです。'),
    expl=('En uppgift är något som man ska göra och ofta lämna in. I en kurs får man uppgifter av läraren, och på jobbet har man sina uppgifter. I plural kan ordet också betyda saker som man vet om något, till exempel namn och adress.',
          '「uppgift」は、しなければならないことで、{提出|ていしゅつ}することもよくあります。{講座|こうざ}では{先生|せんせい}から{課題|かだい}が{出|で}ますし、{職場|しょくば}では{自分|じぶん}の{仕事|しごと}があります。{複数形|ふくすうけい}では、{名前|なまえ}や{住所|じゅうしょ}など、あることについての{情報|じょうほう}という{意味|いみ}にもなります。')),
  s('{情報|じょうほう}、データ','Något som någon säger eller skriver om hur det är, till exempel ett namn eller en siffra.','{名前|なまえ}や{数字|すうじ}など、ものごとがどうなっているかについて、だれかが{言|い}ったり{書|か}いたりしたこと。',
    'Skriv dina uppgifter här: namn, adress och telefonnummer.','ここにあなたの{情報|じょうほう}を{書|か}いてください。{名前|なまえ}、{住所|じゅうしょ}、{電話番号|でんわばんごう}です。',
    lab='information',order=2,
    ex2=('Enligt uppgifter i tidningen blir det inget möte.','{新聞|しんぶん}の{情報|じょうほう}によると、{会議|かいぎ}は{行|おこな}われません。')),
  inv=('SO',1)),
v('exemplifiera','1 exemplifierar exemplifierade exemplifierat exemplifiera','B2',
  s('{例|れい}を{挙|あ}げて{示|しめ}す','Visa vad man menar genom att ge ett eller flera exempel.','{一|ひと}つまたはいくつかの{例|れい}を{挙|あ}げて、{言|い}いたいことを{示|しめ}す。',
    'Hon exemplifierar sin tanke med något som hände i skolan.','{彼女|かのじょ}は{学校|がっこう}での{出来事|できごと}を{例|れい}に{挙|あ}げて、{自分|じぶん}の{考|かんが}えを{示|しめ}しています。',
    frame='Hon|',coll=['exemplifiera med något','exemplifiera något'],
    ex2=('Exemplifiera gärna med två texter från kursen.','できれば{講座|こうざ}の{二|ふた}つの{文章|ぶんしょう}を{例|れい}に{挙|あ}げてください。'),
    expl=('Den som exemplifierar visar med ett exempel vad en regel eller en tanke betyder i verkligheten. Det står ofta i uppgifter: Exemplifiera med två fall från texten. Ordet betyder samma sak som att ge exempel, men det är mer formellt och hörs mest i studier och texter.',
          '「exemplifiera」する{人|ひと}は、{規則|きそく}や{考|かんが}えが{実際|じっさい}に{何|なに}を{意味|いみ}するかを{例|れい}で{示|しめ}します。{課題|かだい}によく{書|か}かれています：「Exemplifiera med två fall från texten（{文章|ぶんしょう}から{二|ふた}つの{例|れい}を{挙|あ}げて{示|しめ}しなさい）」。「ge exempel（{例|れい}を{挙|あ}げる）」と{同|おな}じ{意味|いみ}ですが、よりかたい{言葉|ことば}で、おもに{勉強|べんきょう}や{文章|ぶんしょう}で{使|つか}われます。')),
  inv='SO'),
n('omfång','ett omfånget omfång omfången','B2',
  s('{分量|ぶんりょう}、{規模|きぼ}','Hur stort något är, till exempel hur lång en text är eller hur mycket ett arbete innehåller.','たとえば{文章|ぶんしょう}の{長|なが}さや{仕事|しごと}の{量|りょう}など、あるものがどのくらい{大|おお}きいか。',
    'Texten ska ha ett omfång på högst fem sidor.','{文章|ぶんしょう}の{分量|ぶんりょう}は{最大|さいだい}5ページです。',
    coll=['ett omfång på …','textens omfång','till sitt omfång'],
    ex2=('Ingen visste hur stort omfång problemet hade.','その{問題|もんだい}がどのくらいの{規模|きぼ}なのか、だれも{知|し}りませんでした。'),
    expl=('Omfång säger hur stort något är. I en uppgift står omfånget ofta i sidor eller ord: Omfång: 3–4 sidor. Man kan också tala om omfånget av ett problem, alltså hur stort det är. Utsträckning används mer om hur långt något går, omfång om hur mycket det är.',
          '「omfång」は、あるものがどのくらい{大|おお}きいかを{表|あらわ}します。{課題|かだい}の{指示|しじ}では、{分量|ぶんりょう}がページ{数|すう}や{語数|ごすう}でよく{書|か}かれています：「Omfång: 3–4 sidor（{分量|ぶんりょう}：3～4ページ）」。{問題|もんだい}の「omfång」、つまり{問題|もんだい}の{大|おお}きさについても{言|い}えます。「utsträckning」はどこまで{及|およ}ぶかに、「omfång」はどのくらいの{量|りょう}かによく{使|つか}われます。')),
  inv='SO'),
]
order=['uppgift','s.besvara.1','s.formulera.1','s.redogöra.1','s.motivera.2','s.utgå-från.1','exemplifiera','s.utförlig.1','s.kortfattad.1','omfång']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Vad ska jag göra?',[
 'Kenji har fått sin första stora uppgift på kursen. Karin har skrivit en kort text om vad studenterna ska göra. Kenji läser den två gånger, för orden är svåra.',
 'Först står det: ”Redogör för två teorier om hur barn lär sig språk.” Sara förklarar att han ska berätta om teorierna i ordning och så tydligt att andra förstår dem. Sedan står det: ”Motivera vilken teori du tycker är bäst.” – Då räcker det inte att säga vad du tycker, säger Sara. Du måste ge skäl.',
 'I nästa del ska Kenji besvara tre frågor. Han ska utgå från en artikel som de har läst på kursen och exemplifiera med två saker som händer i den.',
 'Kenji frågar Karin hur lång texten ska vara. – Omfånget är högst fyra sidor, svarar hon. Svaren på frågorna ska vara utförliga, men början av texten ska vara kortfattad. Och formulera dig med egna ord. Skriv inte av artikeln!',
 'På kvällen gör Kenji en lista över allt som ska vara med. Nu vet han vad han ska göra, och han kan börja skriva.'],
 [ch('q1','usage','Vad ska Kenji göra när han ska redogöra för två teorier?',['Berätta om dem i ordning så att andra förstår dem','Säga vilken teori som är bäst','Skriva av teorierna från boken','Hitta två nya teorier'],'Sara förklarar att han ska berätta om teorierna i ordning och så tydligt att andra förstår dem.','{二|ふた}つの{理論|りろん}について、ほかの{人|ひと}にわかるように{順序|じゅんじょ}よく{説明|せつめい}するということです。'),
  ch('q2','usage','Vad måste Kenji göra när han motiverar vilken teori som är bäst?',['Ge skäl','Skriva kort','Fråga Karin','Läsa artikeln igen'],'– Då räcker det inte att säga vad du tycker, säger Sara. Du måste ge skäl.','{自分|じぶん}の{考|かんが}えを{言|い}うだけでなく、{理由|りゆう}を{挙|あ}げなければなりません。'),
  ch('q3','detail','Vad ska Kenji utgå från när han besvarar frågorna?',['En artikel som de har läst på kursen','Sina egna minnen','En bok som Sara har','Saras svar'],'Han ska utgå från en artikel som de har läst på kursen …','{講座|こうざ}で{読|よ}んだ{記事|きじ}を{出発点|しゅっぱつてん}にします。'),
  tf('q4','detail','Texten får vara längre än fyra sidor.',False,'– Omfånget är högst fyra sidor, svarar hon.','{分量|ぶんりょう}は{最大|さいだい}4ページです。'),
  tf('q5','inference','Början av texten ska vara kort, men svaren på frågorna ska berätta mycket.',True,'Svaren på frågorna ska vara utförliga, men början av texten ska vara kortfattad.','{質問|しつもん}への{答|こた}えは{詳|くわ}しく、{文章|ぶんしょう}の{始|はじ}めは{簡潔|かんけつ}にします。')])
conv=('Ni pratar om hur man förstår vad en uppgift kräver.',
 ['Vilka ord i en uppgift tycker du är svåra att förstå?','Vad är skillnaden mellan att redogöra för något och att motivera något?','Skriver du hellre kortfattat eller utförligt?','Hur kan man exemplifiera en tanke i en text?'])
module('instruktioner-i-uppgifter','SWC-KUL-07-04-01','{課題|かだい}の{指示|しじ}',
 'Hur man förstår instruktionerna i en skriftlig uppgift: vad läraren vill när man ska berätta om något i ordning, ge skäl för ett val, svara på frågor och ge exempel, och hur lång och hur noggrann texten ska vara.',
 '{書|か}く{課題|かだい}の{指示|しじ}を{理解|りかい}する{方法|ほうほう}を{学|まな}びます。{順序|じゅんじょ}よく{説明|せつめい}する、{選|えら}んだ{理由|りゆう}を{示|しめ}す、{質問|しつもん}に{答|こた}える、{例|れい}を{挙|あ}げるときに{先生|せんせい}が{何|なに}を{求|もと}めているか、そして{文章|ぶんしょう}の{長|なが}さや{詳|くわ}しさがわかります。',
 'B2',[prev('m.vardera-och-bedoma')],words,reading,conv,E,4867+22)
