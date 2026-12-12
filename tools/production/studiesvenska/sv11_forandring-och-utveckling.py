import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import set_sense
TAGS[:]=['studiesvenska','förändring']
def textplan(*ids):
    # textord (kvalitetskontraktet K1, etapp 5): ingen bild, förklaring + två exempel
    p=D+'images/visualPlan.json'; vp=json.load(open(p))
    for i in ids: vp['plan'][i]={'kind':'text','by':'manual'}
    open(p,'w').write(json.dumps(vp,ensure_ascii=False,separators=(',',':')).replace('},"','},\n"').replace('{"_comment"','{\n"_comment"',1)+'\n')
textplan('s.successivt.1')
# Betydelser som lärs ut först här (kvalitetskontraktet K5–K6 gäller i den här modulen)
set_sense('s.tendens.2', level='B2', collocations=['en tendens till','det finns en tendens','en tydlig tendens'],
  examples=[{'sv':'Det finns en tendens till högre priser.','ja':'{値段|ねだん}が{上|あ}がる{傾向|けいこう}があります。'},
            {'sv':'Han har en tendens att komma för sent.','ja':'{彼|かれ}には{遅刻|ちこく}しがちな{傾向|けいこう}があります。'}],
  explanation={'sv':'En tendens är att något ofta går åt ett visst håll, utan att det alltid är så: Det finns en tendens till högre priser. En person kan också ha en tendens att göra något, till exempel att komma för sent. En trend är oftast större och varar längre, medan en tendens kan vara svagare och gälla en enda person eller grupp.',
               'ja':'「tendens」は、いつもではないけれど、{物事|ものごと}がよくある{方向|ほうこう}に{向|む}かうことです：「{値段|ねだん}が{上|あ}がる{傾向|けいこう}がある」。{人|ひと}について「〜しがちだ」と{言|い}うときにも{使|つか}います（en tendens att komma för sent）。「trend」はたいていもっと{大|おお}きく、{長|なが}く{続|つづ}く{動|うご}きですが、「tendens」はもっと{弱|よわ}いこともあり、{一人|ひとり}の{人|ひと}や{一|ひと}つのグループだけについても{使|つか}えます。'})
E=[
n('utveckling','en utvecklingen utvecklingar utvecklingarna','A2',
  s('{発展|はってん}、{発達|はったつ}、{成長|せいちょう}','När något eller någon successivt blir större eller bättre, eller kan mer.','{物事|ものごと}や{人|ひと}が、{少|すこ}しずつ{大|おお}きく、よくなっていくこと。または、より{多|おお}くのことができるようになること。',
    'Barnets utveckling går snabbt det första året.','{子|こ}どもの{発達|はったつ}は、{最初|さいしょ}の{一年|いちねん}はとても{速|はや}く{進|すす}みます。',
    ex2=('Forskarna studerar stadens utveckling under hundra år.','{研究者|けんきゅうしゃ}たちは、100{年間|ねんかん}のその{町|まち}の{発展|はってん}を{研究|けんきゅう}しています。'),
    coll=['en positiv utveckling','utvecklingen går mot','teknisk utveckling'],
    expl=('Utveckling är när något förändras steg för steg och ofta blir bättre eller mer avancerat: barnets utveckling, teknikens utveckling. En förändring kan gå åt vilket håll som helst och kan ske på en gång, men en utveckling tar tid och har en riktning.',
          '「utveckling」は、{物事|ものごと}が{一歩|いっぽ}ずつ{変|か}わり、たいていよりよく、または{高度|こうど}になっていくことです：「{子|こ}どもの{発達|はったつ}」「{技術|ぎじゅつ}の{発展|はってん}」。「förändring（{変化|へんか}）」はどんな{方向|ほうこう}にも{起|お}こり、{一度|いちど}に{起|お}こることもありますが、「utveckling」は{時間|じかん}がかかり、{方向|ほうこう}があります。'),
    lab='bli bättre',lv='B1',order=1),
  s('{開発|かいはつ}','När man arbetar fram något nytt, till exempel en ny maskin, ett program eller en medicin.','{新|あたら}しい{機械|きかい}、プログラム、{薬|くすり}などを{作|つく}り{出|だ}すこと。',
    'Utvecklingen av en ny medicin tar många år.','{新|あたら}しい{薬|くすり}の{開発|かいはつ}には{何年|なんねん}もかかります。',
    lab='göra något nytt',lv='B1',order=2),
  s('{成|な}り{行|ゆ}き、{展開|てんかい}','Hur en situation förändras och går under en tid.','ある{期間|きかん}に、{状況|じょうきょう}がどう{変|か}わり、どう{進|すす}んでいくか。',
    'Polisen följer utvecklingen noga.','{警察|けいさつ}は{成|な}り{行|ゆ}きを{注意深|ちゅういぶか}く{見守|みまも}っています。',
    lab='hur det går',lv='B2',order=3),
  inv=('SO',1)),
v('utvecklas','1 utvecklas utvecklades utvecklats utvecklas','A2',
  s('{発展|はってん}する、{成長|せいちょう}する','Successivt bli större eller bättre, eller kunna mer.','{少|すこ}しずつ{大|おお}きく、よくなる。または、より{多|おお}くのことができるようになる。',
    'Barn utvecklas mycket under de första åren.','{子|こ}どもは{最初|さいしょ}の{数年|すうねん}で{大|おお}きく{成長|せいちょう}します。',
    ex2=('Staden har utvecklats från en liten by.','その{町|まち}は{小|ちい}さな{村|むら}から{発展|はってん}しました。'),
    coll=['utvecklas snabbt','utvecklas till','utvecklas som person'],
    syn=[('s.växa.3','related')],
    expl=('Det som utvecklas blir successivt större, bättre eller mer avancerat: Hennes svenska har utvecklats mycket. Man kan säga att något utvecklas till något annat: Byn utvecklades till en stad. Växa används om människor på ungefär samma sätt, men utvecklas kan också användas om saker, idéer och länder.',
          '「utvecklas」は、{少|すこ}しずつ{大|おお}きく、よく、または{高度|こうど}になることです：「{彼女|かのじょ}のスウェーデン{語|ご}はとても{上達|じょうたつ}した」。「utvecklas till 〜（〜に{発展|はってん}する）」とも{言|い}います：「{村|むら}は{町|まち}に{発展|はってん}した」。{人|ひと}については「växa（{成長|せいちょう}する）」もほぼ{同|おな}じように{使|つか}いますが、「utvecklas」は{物|もの}や{考|かんが}え、{国|くに}などにも{使|つか}えます。'),
    lab='bli bättre',frame='Barnet|',lv='B1',order=1),
  s('{開発|かいはつ}される','Bli gjord eller framtagen av någon, till exempel en ny maskin eller ett nytt program.','{新|あたら}しい{機械|きかい}やプログラムなどが、{誰|だれ}かによって{作|つく}り{出|だ}される。',
    'Appen utvecklas av ett litet företag i Uppsala.','そのアプリは、ウプサラの{小|ちい}さな{会社|かいしゃ}によって{開発|かいはつ}されています。',
    lab='göras',lv='B2',order=2),
  inv=('SO',1)),
v('ske','3 sker skedde skett ske','B2',
  s('{起|お}こる、{行|おこな}われる','Hända eller äga rum.','{起|お}こる、または{行|おこな}われる。',
    'Olyckan skedde sent på kvällen.','{事故|じこ}は{夜遅|よるおそ}くに{起|お}こりました。',
    ex2=('Anmälan till kursen sker på nätet.','{授業|じゅぎょう}への{申|もう}し{込|こ}みはインターネットで{行|おこな}われます。'),
    coll=['ske snabbt','ske på nätet','det som har skett'],
    reg='formal',
    expl=('Ske är ett formellt ord för hända: Förändringen sker successivt. Ordet är vanligt i texter, nyheter och regler, till exempel när man skriver hur något går till: Betalningen sker i förväg. Uppstå betyder att något börjar finnas, men ske säger bara att något händer.',
          '「ske」は「hända（{起|お}こる）」の{改|あらた}まった{言|い}い{方|かた}です：「{変化|へんか}は{少|すこ}しずつ{起|お}こる」。{文章|ぶんしょう}やニュース、{規則|きそく}でよく{使|つか}われ、{物事|ものごと}がどのように{行|おこな}われるかを{書|か}くときにも{使|つか}います：「{支払|しはら}いは{前払|まえばら}いで{行|おこな}われます」。「uppstå」は{何|なに}かが{生|しょう}じることですが、「ske」は{何|なに}かが{起|お}こることだけを{言|い}います。'),
    frame='Det|'),
  inv='SO'),
x('successivt','adverb','B2',
  s('{次第|しだい}に、{少|すこ}しずつ','Lite i taget, steg för steg.','{一度|いちど}にではなく、{一歩|いっぽ}ずつ。',
    'Temperaturen sjönk successivt under natten.','{夜|よる}の{間|あいだ}に、{気温|きおん}は{次第|しだい}に{下|さ}がりました。',
    ex2=('Kursen blir successivt svårare.','その{授業|じゅぎょう}は{少|すこ}しずつ{難|むずか}しくなります。'),
    note=('Står oftast nära verbet: blir successivt svårare, ökar successivt.','たいてい{動詞|どうし}の{近|ちか}くに{置|お}かれます：「blir successivt svårare（{次第|しだい}に{難|むずか}しくなる）」「ökar successivt（{少|すこ}しずつ{増|ふ}える）」。'),
    reg='formal',
    expl=('Successivt säger att en förändring sker lite i taget och inte på en gång: Snön smälte successivt. Det är ett formellt ord som är vanligt i texter. I vardagen säger man oftare steg för steg eller lite i taget. Plötsligt är motsatsen.',
          '「successivt」は、{変化|へんか}が{一度|いちど}にではなく、{少|すこ}しずつ{起|お}こることを{表|あらわ}します：「{雪|ゆき}は{少|すこ}しずつ{溶|と}けた」。{文章|ぶんしょう}でよく{使|つか}われる{改|あらた}まった{言葉|ことば}で、ふだんは「steg för steg」や「lite i taget」とよく{言|い}います。{反対|はんたい}は「plötsligt（{突然|とつぜん}）」です。')),
  inv='SO'),
]
words=['s.förändring.1','s.successivt.1','s.ske.1','s.process.1','s.övergång.1','s.tendens.2','s.trend.2','s.utvecklas.1','s.utveckling.1','s.växa.3']
reading=('Från gymnasiet till universitetet',
 ['Karin håller en föreläsning om övergången från gymnasiet till universitetet. – För de flesta är det en stor förändring, säger hon. Men förändringen sker inte på en dag. Det är en process som tar tid.',
  'Hon visar ett diagram över hur nya studenter mår under det första året. I början känner sig många osäkra och ensamma. Sedan blir de successivt tryggare. Den här tendensen finns i nästan alla grupper som hon har studerat.',
  'Karin berättar också om en trend. Allt fler börjar studera senare i livet, efter några år på en arbetsplats. De har ofta lättare att planera sin tid, men det kan vara svårare för dem att börja läsa och skriva igen.',
  'Kenji känner igen sig. Under hösten har han utvecklats mycket, både i svenska och som person. Han vågar prata på seminarierna och har fått nya vänner. – Jag har vuxit under det här året, säger han till Sara efter föreläsningen.',
  '– Det är en fin utveckling, svarar Sara. Jag var också osäker i början, men nu känns allt mycket lättare.'],
 [ch('q1','detail','Vad handlar Karins föreläsning om?',['Övergången från gymnasiet till universitetet','Hur man skriver en uppsats','Livet i Japan','Hur man hittar en bostad'],'Karin håller en föreläsning om övergången från gymnasiet till universitetet.','カリンの{講義|こうぎ}は、{高校|こうこう}から{大学|だいがく}への{移行|いこう}についてです。'),
  ch('q2','usage','Vad betyder det att studenterna blir successivt tryggare?',['De blir tryggare lite i taget','De blir tryggare på en dag','De blir mindre trygga','De är trygga redan från början'],'Successivt betyder lite i taget. Sedan blir de successivt tryggare.','「successivt」は「{少|すこ}しずつ」という{意味|いみ}です。{学生|がくせい}たちは{少|すこ}しずつ{安心|あんしん}していきます。'),
  ch('q3','detail','Vilken trend berättar Karin om?',['Allt fler börjar studera senare i livet','Allt fler studerar i Japan','Allt färre går på föreläsningar','Allt fler bor hemma'],'Allt fler börjar studera senare i livet, efter några år på en arbetsplats.','{社会|しゃかい}で{数年|すうねん}{働|はたら}いてから、{人生|じんせい}の{後|あと}のほうで{大学|だいがく}に{入|はい}る{人|ひと}が{増|ふ}えています。'),
  tf('q4','inference','Förändringen från gymnasiet till universitetet går snabbt för de flesta.',False,'Men förändringen sker inte på en dag. Det är en process som tar tid.','その{変化|へんか}は{一日|いちにち}で{起|お}こるものではなく、{時間|じかん}のかかるプロセスです。'),
  tf('q5','detail','Kenji tycker att han har växt som person under året.',True,'– Jag har vuxit under det här året, säger han till Sara efter föreläsningen.','ケンジは、この{一年|いちねん}で{自分|じぶん}が{成長|せいちょう}したと{感|かん}じています。')])
conv=('Ni pratar om förändringar under studietiden.',
 ['Vilken var den största förändringen för dig när du började studera?','Hur har din svenska utvecklats det senaste året?','Vilka trender ser du bland studenter i dag?','Vad har fått dig att växa som person?'])
module('forandring-och-utveckling','SWC-KUL-07-02-04','{変化|へんか}と{発展|はってん}',
 'Du lär dig att beskriva hur saker förändras över tid, steg för steg eller åt ett visst håll, så att du kan förstå och förklara förändringar i en föreläsning eller ett diagram.',
 '{物事|ものごと}が{時間|じかん}とともに、{少|すこ}しずつ、あるいはある{方向|ほうこう}に{変|か}わっていくようすを{表|あらわ}す{言葉|ことば}を{学|まな}びます。{講義|こうぎ}やグラフで{示|しめ}される{変化|へんか}を{理解|りかい}し、{説明|せつめい}できるようになります。',
 'B1',[prev('m.jamfora-och-skilja')],words,reading,conv,E,4867+11)
