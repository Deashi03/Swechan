import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['studier','språk']
# Studiesvenska kommer först på universitetsvägen: de flyttade betydelserna skrivs med grundord
set_sense('s.begrepp.1',defSv='En tanke eller idé som ett ord står för.',defJa='ある{言葉|ことば}が{表|あらわ}している{考|かんが}えやイメージ。')
set_sense('s.beskrivning.1',explanation={'sv':'I en beskrivning får man veta hur något ser ut, låter eller känns. En bra beskrivning säger exakt hur saker är, till exempel vilken färg de har och hur de låter.','ja':'「beskrivning」を{読|よ}むと、{何|なに}かの{見|み}た{目|め}や{音|おと}、{感|かん}じがわかります。よい{描写|びょうしゃ}は、たとえばどんな{色|いろ}か、どんな{音|おと}がするかなど、ものがどうなっているかを{正確|せいかく}に{伝|つた}えます。'})
set_sense('s.definiera.1',explanation={'sv':'Att definiera ett ord betyder att man bestämmer exakt vad det står för. I många lagar finns en del i början där viktiga ord definieras. Man kan också definiera ett problem eller ett mål.','ja':'「definiera」は、ある{言葉|ことば}が{何|なに}を{表|あらわ}すかをはっきり{決|き}めることです。{多|おお}くの{法律|ほうりつ}では、{最初|さいしょ}のほうに{大切|たいせつ}な{言葉|ことば}を{定義|ていぎ}する{部分|ぶぶん}があります。{問題|もんだい}や{目標|もくひょう}を「{定義|ていぎ}する」ときにも{使|つか}います。'})
set_sense('s.term.1',examples=[{'sv':'Frihet är en viktig term i många ämnen.','ja':'「{自由|じゆう}」は{多|おお}くの{分野|ぶんや}で{大切|たいせつ}な{用語|ようご}です。'},{'sv':'Läraren förklarade alla nya termer i början av kursen.','ja':'{先生|せんせい}はコースの{初|はじ}めに、{新|あたら}しい{用語|ようご}をすべて{説明|せつめい}しました。'}],
 explanation={'sv':'En term är ett ord som används på ett bestämt sätt inom ett ämne, till exempel inom medicin, biologi eller matematik. I vardagen kan ett ord betyda flera saker, men som term har det bara en betydelse.','ja':'「term」は、{医学|いがく}、{生物学|せいぶつがく}、{数学|すうがく}などの{分野|ぶんや}で{決|き}まった{使|つか}い{方|かた}をする{言葉|ことば}です。ふだんの{生活|せいかつ}ではいくつもの{意味|いみ}を{持|も}つ{言葉|ことば}でも、{用語|ようご}としては{一|ひと}つの{意味|いみ}だけを{持|も}ちます。'})
set_sense('s.kriterium.1',examples=[{'sv':'Vilka kriterier måste gälla för en bra beskrivning?','ja':'よい{記述|きじゅつ}には、どんな{基準|きじゅん}が{必要|ひつよう}でしょうか。'},{'sv':'Hon klarade alla kriterier för jobbet.','ja':'{彼女|かのじょ}はその{仕事|しごと}の{基準|きじゅん}をすべて{満|み}たしていました。'}],
 explanation={'sv':'Ett kriterium är något som man använder för att säga om något är bra nog eller hör till en grupp. Ordet används ofta i plural: kriterier. Man talar om kriterier för ett begrepp, för ett pris eller för ett jobb.','ja':'「kriterium」は、{何|なに}かが{十分|じゅうぶん}よいか、あるグループに{入|はい}るかを{判断|はんだん}するときに{使|つか}うよりどころです。{複数形|ふくすうけい}の「kriterier」でよく{使|つか}います。{概念|がいねん}、{賞|しょう}、{仕事|しごと}などの{基準|きじゅん}について{話|はな}します。'})
E=[
v('innebära','4 innebär innebar inneburit innebär','B1',
 s('〜という{意味|いみ}である','Ha något som betydelse; betyda.','〜という{意味|いみ}を{持|も}つ。','Vad innebär ordet frihet?','「{自由|じゆう}」という{言葉|ことば}は、どういう{意味|いみ}ですか。',lab='betyda',order=1,
   expl=('Man frågar vad något innebär när man vill veta vad det betyder i verkligheten. Ordet är vanligt i frågor om ord, regler och planer.','{何|なに}かが{実際|じっさい}にどういう{意味|いみ}なのかを{知|し}りたいときに「Vad innebär …?」と{聞|き}きます。{言葉|ことば}や{規則|きそく}、{計画|けいかく}について{話|はな}すときによく{使|つか}います。'),
   ex2=('Att vara student innebär att man studerar varje dag.','{学生|がくせい}であるということは、{毎日|まいにち}{勉強|べんきょう}するということです。')),
 s('（{結果|けっか}として）〜をもたらす、〜を{伴|ともな}う','Göra att något annat händer eller måste hända.','そのために{別|べつ}のことが{起|お}こる、または{必要|ひつよう}になる。','Det nya jobbet innebar att familjen måste flytta.','{新|あたら}しい{仕事|しごと}のために、{家族|かぞく}は{引|ひ}っ{越|こ}さなければなりませんでした。',lab='leda till',order=2,lv='B2'),
 inv='SO'),
v('utgöra','4 utgör utgjorde utgjort utgör','B2',
 s('〜を{構成|こうせい}する、〜を{占|し}める','Vara något, eller vara en del av något större.','{何|なに}かである、または{大|おお}きなものの{一部|いちぶ}である。','Kvinnor utgör 60 procent av studenterna.','{学生|がくせい}の60パーセントを{女性|じょせい}が{占|し}めています。',
   coll=['utgöra en del av','utgöra ett problem','utgöra en grund för'],
   expl=('Utgöra är ett formellt ord för vara, när man säger vad något är eller hur stor del det är. Man skriver till exempel att något utgör ett problem eller att en grupp utgör en del av alla. Utgöra används mycket i texter, sällan i tal, och man säger inte utgöra om en person som gör något.','「utgöra」は「vara（〜である）」のかたい{言|い}い{方|かた}で、{何|なに}かが{何|なん}であるか、どのくらいの{部分|ぶぶん}を{占|し}めるかを{言|い}うときに{使|つか}います。たとえば「utgöra ett problem（{問題|もんだい}となる）」「utgöra en del av（〜の{一部|いちぶ}をなす）」のように{書|か}きます。{書|か}き{言葉|ことば}でよく{使|つか}い、{話|はな}し{言葉|ことば}ではあまり{使|つか}いません。また、{人|ひと}が{何|なに}かを「する」という{意味|いみ}では{使|つか}いません。'),
   ex2=('Bristen på tid utgjorde det största problemet.','{時間|じかん}が{足|た}りないことが、いちばん{大|おお}きな{問題|もんだい}でした。')),
 inv='SO'),
v('avse','4 avser avsåg avsett avse','B2',
 s('〜を{指|さ}す、〜に{関|かん}する','Gälla något bestämt.','ある{決|き}まったものについてである、ある{決|き}まったものを{指|さ}す。','Med frihet avses här rätten att välja själv.','ここでは「{自由|じゆう}」とは、{自分|じぶん}で{選|えら}ぶ{権利|けんり}のことを{指|さ}します。',lab='gälla',order=1,
   coll=['med X avses','avse något','det avser'],
   expl=('Avse används när man säger exakt vad ett ord eller en text gäller. I texter är formen med X avses vanlig: med begreppet avses alltså en bestämd sak. Ordet är formellt; i tal säger man hellre mena eller gälla.','「avse」は、ある{言葉|ことば}や{文章|ぶんしょう}が{正確|せいかく}に{何|なに}を{指|さ}すのかを{言|い}うときに{使|つか}います。{文章|ぶんしょう}では「med X avses（Xとは〜を{指|さ}す）」という{形|かたち}がよく{使|つか}われます。かたい{言葉|ことば}で、{話|はな}すときには「mena」や「gälla」のほうがふつうです。'),
   ex2=('Frågan avser bara den första delen av texten.','この{質問|しつもん}は、{文章|ぶんしょう}の{最初|さいしょ}の{部分|ぶぶん}だけに{関|かん}するものです。')),
 s('〜するつもりである','Tänka göra något; ha som plan.','{何|なに}かをするつもりでいる、{計画|けいかく}している。','Vi avser att börja i augusti.','{私|わたし}たちは8{月|がつ}に{始|はじ}めるつもりです。',lab='tänka göra',order=2,lv='B2',reg='formal'),
 inv='SO'),
x('så kallad','phrase','B1',
 s('いわゆる','Som har det namnet; som man kallar så.','そういう{名前|なまえ}で{呼|よ}ばれている。','Vi pratade om en så kallad term.','いわゆる「{用語|ようご}」について{話|はな}しました。',
   expl=('Så kallad står före ett ord som är nytt, speciellt eller som andra har valt: en så kallad term, ett så kallat begrepp, de så kallade reglerna. Ordet kallad följer det andra ordet, så det heter så kallat och så kallade. Ibland visar så kallad också att man inte tycker att namnet är riktigt rätt.','「så kallad」は、{新|あたら}しい{言葉|ことば}、{特別|とくべつ}な{言葉|ことば}、{他|ほか}の{人|ひと}がつけた{名前|なまえ}の{前|まえ}に{置|お}きます：「en så kallad term」「ett så kallat begrepp」「de så kallade reglerna」。「kallad」の{部分|ぶぶん}は{後|うし}ろの{名詞|めいし}に{合|あ}わせて{形|かたち}が{変|か}わります。また、その{名前|なまえ}があまり{正|ただ}しくないと{思|おも}っていることを{表|あらわ}す{場合|ばあい}もあります。'),
   note=('I texter skriver man ofta förkortningen s.k.','{文章|ぶんしょう}では{略語|りゃくご}「s.k.」もよく{使|つか}います。'),
   ex2=('Hon har ett så kallat sommarjobb i en affär.','{彼女|かのじょ}はお{店|みせ}で、いわゆる「{夏|なつ}のアルバイト」をしています。')),
 inv='SO'),
x('det vill säga','phrase','B1',
 s('すなわち、つまり','Används när man säger samma sak med andra ord, för att göra det tydligare.','{同|おな}じことを{別|べつ}の{言葉|ことば}でもっとわかりやすく{言|い}うときに{使|つか}う。','Kursen börjar i höst, det vill säga i september.','コースは{秋|あき}、つまり9{月|がつ}に{始|はじ}まります。',
   expl=('Det vill säga visar att det som kommer efter förklarar det som kom före: ett svårt ord, en tid eller en grupp. I texter skriver man ofta förkortningen d.v.s. Till skillnad från till exempel ger det vill säga inte ett exempel utan säger samma sak exakt.','「det vill säga」は、{後|あと}に{続|つづ}く{部分|ぶぶん}が、{前|まえ}の{難|むずか}しい{言葉|ことば}や{時|とき}、グループを{説明|せつめい}していることを{示|しめ}します。{文章|ぶんしょう}では{略語|りゃくご}「d.v.s.」をよく{使|つか}います。「till exempel（たとえば）」と{違|ちが}って、{例|れい}を{一|ひと}つ{挙|あ}げるのではなく、{同|おな}じことを{正確|せいかく}に{言|い}い{換|か}えます。'),
   ex2=('Alla barn, det vill säga alla under 18 år, får gratis mat.','すべての{子|こ}ども、つまり18{歳|さい}{未満|みまん}の{人|ひと}は{全員|ぜんいん}、{無料|むりょう}で{食事|しょくじ}ができます。')),
 inv='SO'),
]
order=['s.begrepp.1','s.beskrivning.1','innebära','s.definiera.1','s.term.1','så kallad','det vill säga','s.kriterium.1','utgöra','avse']
passive={'avse'}
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Vad är en vän?',[
 'Kenji studerar vid universitetet i Uppsala. På kursens första dag skriver läraren Karin ett enda ord på skärmen: frihet. – Vad innebär det här ordet? frågar hon. Alla i gruppen vet vad frihet är, men ingen kan säga det exakt.',
 '– Frihet är ett begrepp, säger Karin. När vi definierar ett begrepp, säger vi exakt vad det står för. Inom ett ämne har många ord en bestämd betydelse. Ett sådant ord kallas en term. I den här kursen avser ordet frihet rätten att välja själv.',
 'Kenji undrar varför Karin skrev ”en så kallad term” i ett mejl. – Jag skriver så kallad när ordet är nytt för er, svarar Karin. Sara undrar hur man vet om något hör till ett begrepp. – Då behöver man kriterier, det vill säga saker som måste gälla, säger Karin.',
 'Hon ger ett exempel: – Vad är ett djur? Ett djur lever, äter och kan röra sig. Om något klarar alla tre kriterierna, hör det till begreppet djur. Ali skrattar: – Då är min katt ett djur, men inte min dator.',
 'Till sist ska alla skriva en kort beskrivning av ett begrepp. Kenji väljer ordet vän. Han skriver att vänner utgör en viktig del av livet, men att det är svårt att definiera vad en vän är.'],
 [ch('q1','detail','Vilket ord skriver Karin på skärmen?',['Frihet','Vän','Djur','Term'],'Karin skriver ett enda ord på skärmen: frihet.','カリンは「{自由|じゆう}」という{言葉|ことば}を{書|か}きます。'),
  ch('q2','usage','Vad gör man när man definierar ett begrepp?',['Man säger exakt vad det står för','Man skriver det på skärmen','Man översätter det till japanska','Man ger det ett nytt namn'],'När vi definierar ett begrepp, säger vi exakt vad det står för.','{概念|がいねん}が{何|なに}を{表|あらわ}すかを{正確|せいかく}に{言|い}います。'),
  ch('q3','usage','Vad är kriterier, enligt Karin?',['Saker som måste gälla','Ord som har ett eget namn','Exempel från vardagen','Frågor till läraren'],'Då behöver man kriterier, det vill säga saker som måste gälla.','「{満|み}たさなければならないこと」だと{説明|せつめい}しています。'),
  tf('q4','inference','Alis dator hör till begreppet djur.',False,'Då är min katt ett djur, men inte min dator.','コンピューターは{動物|どうぶつ}の{基準|きじゅん}を{満|み}たしません。'),
  tf('q5','detail','Kenji skriver om ordet vän.',True,'Kenji väljer ordet vän.','ケンジは「{友|とも}だち」という{言葉|ことば}を{選|えら}びます。')])
conv=('Ni försöker säga exakt vad ett vanligt ord betyder.',
 ['Vad innebär ordet vän för dig?','Vilka kriterier måste gälla för att något ska vara en bra kurs?','Känner du till en term från ditt eget ämne? Vad betyder den?','Vilket ord är svårast att definiera, tycker du?'])
module('definiera-och-beskriva','SWC-KUL-07-01-01','{定義|ていぎ}と{記述|きじゅつ}',
 'Hur man säger exakt vad ett ord eller ett begrepp betyder i en akademisk text: definiera, beskriva, ange kriterier och förklara med andra ord.',
 '{学術的|がくじゅつてき}な{文章|ぶんしょう}で、{言葉|ことば}や{概念|がいねん}の{意味|いみ}を{正確|せいかく}に{述|の}べる{方法|ほうほう}を{学|まな}びます：{定義|ていぎ}する、{記述|きじゅつ}する、{基準|きじゅん}を{示|しめ}す、{別|べつ}の{言葉|ことば}で{説明|せつめい}する。',
 'B1',['m.ordklasser-och-satsdelar'],words,reading,conv,E,4868)
