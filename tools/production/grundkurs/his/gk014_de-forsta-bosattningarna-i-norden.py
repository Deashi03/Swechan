import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.bosättning.1', examples=[
    {'sv': 'Bosättningen låg nära en flod.', 'ja': 'その{集落|しゅうらく}は{川|かわ}の{近|ちか}くにありました。'},
    {'sv': 'Man har hittat spår av flera bosättningar längs floden.', 'ja': '{川|かわ}{沿|ぞ}いで、いくつもの{集落|しゅうらく}の{跡|あと}が{見|み}つかっています。'}])
fix('s.boplats.1', explanation={
    'sv': 'Boplats är ett ord som man mest använder om stenåldern. En boplats är en plats där en grupp bodde en tid, till exempel varje sommar när det fanns mycket fisk. I dag hittar man spår av boplatser, som eldstäder och verktyg, i marken.',
    'ja': '「boplats」は、{主|おも}に{石器時代|せっきじだい}について{使|つか}う{言葉|ことば}です。たとえば{魚|さかな}がたくさんとれる{毎年|まいとし}の{夏|なつ}など、グループがしばらく{住|す}んでいた{場所|ばしょ}を{指|さ}します。{今|いま}でも{地面|じめん}から、たき{火|び}の{跡|あと}や{道具|どうぐ}など、{住|す}まいの{跡|あと}が{見|み}つかります。'})

fix('s.bofast.1', explanation={
 'sv': 'Den som är bofast bor på samma plats hela tiden. Ordet används ofta som motsats till nomad. När människorna började odla blev de bofasta, eftersom de måste ta hand om det som de odlade. Man kan också säga att någon är bofast i en stad eller ett land.',
 'ja': '「bofast」は、ずっと{同|おな}じ{場所|ばしょ}に{住|す}んでいるという{意味|いみ}です。「nomad（{移動|いどう}しながら{暮|く}らす{人|ひと}）」の{反対|はんたい}として{使|つか}われることがよくあります。{人々|ひとびと}は{作物|さくもつ}を{育|そだ}て{始|はじ}めると、{育|そだ}てているものの{世話|せわ}をするために{定住|ていじゅう}するようになりました。ある{町|まち}や{国|くに}に{定住|ていじゅう}している、という{意味|いみ}でも{使|つか}えます。'})
reading = ('De första bosättningarna i Norden', [
 'När inlandsisen försvann efter istiden kom de första människorna till Norden. De var jägare och samlare och följde djuren. I början var de nomader, men de hade ofta en boplats som de kom tillbaka till varje år. En boplats är en plats där en grupp bodde en tid, kanske bara en del av året.',
 'Man valde gärna en plats vid en vik eller vid en flod. Där fanns fisk, fåglar och dricksvatten, och man kunde resa med båt. I dag hittar man ofta spår av gamla boplatser nära vatten.',
 'Människorna byggde enkla hyddor av grenar, gräs och skinn. Mitt i hyddan låg en härd, där man gjorde upp eld. Vid härden lagade man mat och värmde sig på kvällarna.',
 'Med tiden började vissa grupper bosätta sig på samma plats under längre tid, särskilt där det fanns mycket fisk hela året. De blev bofasta. En bosättning är en plats med flera hus där en grupp har bosatt sig. När fler människor bodde tillsammans, kunde de hjälpas åt med stora arbeten, till exempel att bygga hus.',
 'Befolkningen i Norden var liten, men den växte långsamt. Permanenta bosättningar, där familjer bodde kvar i hundratals år, blev vanligare först när människorna började odla.'],
 [ch('q1', 'detail', 'Var valde man gärna att ha sin boplats?', ['Vid en vik eller en flod', 'Högt uppe på ett berg', 'Mitt i en stor skog', 'Långt från vatten'],
     'Man valde gärna en plats vid en vik eller vid en flod.', '{入|い}り{江|え}や{川|かわ}のそばの{場所|ばしょ}がよく{選|えら}ばれました。'),
  tf('q2', 'detail', 'Härden låg utanför hyddan.', False,
     'Mitt i hyddan låg en härd, där man gjorde upp eld.', '{炉|ろ}は{小屋|こや}の{真|ま}ん{中|なか}にありました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Gruppen flyttade inte längre. Den hade blivit …”', ['bofast', 'ätlig', 'tjock', 'torr'],
     'De blev bofasta.', '{移動|いどう}せずに{同|おな}じ{場所|ばしょ}に{住|す}み{続|つづ}ける{人|ひと}たちは「bofast（{定住|ていじゅう}している）」です。'),
  ch('q4', 'inference', 'Varför var det bra att bo nära vatten?', ['Där fanns mat och vatten att dricka', 'Där var det varmare på vintern', 'Där fanns inga vilda djur', 'Där var det lätt att odla'],
     'Där fanns fisk, fåglar och dricksvatten, och man kunde resa med båt.', '{水辺|みずべ}には{魚|さかな}や{鳥|とり}、{飲|の}み{水|みず}があり、ボートで{移動|いどう}することもできたからです。'),
  tf('q5', 'inference', 'Det blev vanligare att bo kvar på samma plats när människorna började odla.', True,
     'Permanenta bosättningar, där familjer bodde kvar i hundratals år, blev vanligare först när människorna började odla.', '{家族|かぞく}が{何百年|なんびゃくねん}も{住|す}み{続|つづ}ける{集落|しゅうらく}は、{作物|さくもつ}を{育|そだ}て{始|はじ}めてから{増|ふ}えました。')])
conv = ('Ni pratar om var människor väljer att bo, förr och i dag.',
 ['Om du var en jägare efter istiden, var skulle du ha din boplats? Varför?', 'Varför ligger många städer vid en flod, en vik eller en sjö?',
  'Vad är bra med att vara bofast, och vad är bra med att flytta ofta?', 'Har du bott på samma ställe länge, eller har du flyttat mycket?'])
gk(14, 'de-forsta-bosattningarna-i-norden', 'De första bosättningarna i Norden', '{北欧|ほくおう}の{最初|さいしょ}の{集落|しゅうらく}',
   'Lär dig hur de första människorna i Norden valde var de skulle bo, hur de byggde sina hem och hur de med tiden slutade flytta.',
   '{北欧|ほくおう}の{最初|さいしょ}の{人々|ひとびと}がどこに{住|す}むかをどう{選|えら}び、どのように{住|す}まいを{作|つく}り、やがて{移動|いどう}をやめて{定住|ていじゅう}するようになったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'förhistoria'],
   factSources=[('De första människorna kom till Norden när inlandsisen drog sig tillbaka efter den senaste istiden.', 'Statens historiska museer (historiska.se), ”Stenåldern”', 'aldrig'),
                ('Under äldre stenåldern fanns det boplatser vid kuster, sjöar och vattendrag; fasta byar blev vanliga med jordbruket.', 'Nationalencyklopedin, ”stenåldern”', 'aldrig')])
