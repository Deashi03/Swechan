import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','undervisning']
def textplan(*ids):
    # textord (kvalitetskontraktet K1, etapp 5): ingen bild, förklaring + två exempel
    p=D+'images/visualPlan.json'; vp=json.load(open(p))
    for i in ids: vp['plan'][i]={'kind':'text','by':'manual'}
    open(p,'w').write(json.dumps(vp,ensure_ascii=False,separators=(',',':')).replace('},"','},\n"').replace('{"_comment"','{\n"_comment"',1)+'\n')
textplan('s.angående.1','s.beträffande.1','s.vänliga-hälsningar.1')

# Senses moved forward to Studiesvenska: rewritten only where the strict vocabulary check stopped them (same meaning).
set_sense('s.inlämning.1',explanation={'sv':'Inlämning är när man lämnar in något, till exempel en uppgift i skolan. Man pratar ofta om sista dag för inlämning.',
  'ja':'「inlämning」は、{学校|がっこう}の{課題|かだい}などを{提出|ていしゅつ}することです。「{提出|ていしゅつ}の{締|し}め{切|き}り」としてよく{話題|わだい}になります。'})
set_sense('s.bifoga.1',defSv='Skicka med något, till exempel ett papper, tillsammans med ett brev eller ett mejl.',defJa='{手紙|てがみ}やメールといっしょに、{書類|しょるい}などを{送|おく}る。',
  explanation={'sv':'Man bifogar något när man skickar det tillsammans med något annat. I ett mejl bifogar man till exempel en text eller en bild, och i ett brev kan man bifoga en kopia.',
    'ja':'ほかのものといっしょに{送|おく}るとき、「bifoga」と{言|い}います。メールでは{文章|ぶんしょう}や{画像|がぞう}などを{添付|てんぷ}し、{手紙|てがみ}ではコピーを{同封|どうふう}することができます。'})
set_sense('s.bekräftelse.1',
  examples=[{'sv':'Du får en bekräftelse i telefonen.','ja':'{電話|でんわ}に{確認|かくにん}の{連絡|れんらく}が{届|とど}きます。'},
            {'sv':'Har du fått någon bekräftelse på mejlen?','ja':'メールで{確認|かくにん}の{連絡|れんらく}は{来|き}ましたか。'}],
  explanation={'sv':'En bekräftelse är ett meddelande, ofta ett mejl, som visar att något är bokat, köpt eller klart. Man ska spara bekräftelsen om något skulle bli fel.',
    'ja':'「bekräftelse」は、{予約|よやく}・{購入|こうにゅう}・{手続|てつづ}きなどが{完了|かんりょう}したことを{示|しめ}す、よくメールで{届|とど}くお{知|し}らせです。{何|なに}か{問題|もんだい}があったときのために{取|と}っておくべきです。'},
  synonyms=[{'senseId':'s.sms.1','relation':'related'}])
set_sense('s.frånvaro.1',
  explanation={'sv':'Frånvaro är när man inte är där man ska vara, till exempel på en lektion. På universitetet måste man ofta göra en extra uppgift om man har frånvaro från en viktig lektion.',
    'ja':'「frånvaro」は、いるべき{場所|ばしょ}、たとえば{授業|じゅぎょう}にいないことです。{大学|だいがく}では、{大切|たいせつ}な{授業|じゅぎょう}を{欠席|けっせき}すると{追加|ついか}の{課題|かだい}をしなければならないことがよくあります。'},
  usageNote={'sv':'Man säger frånvaro från något, till exempel frånvaro från skolan.',
    'ja':'「frånvaro från ～（～の{欠席|けっせき}）」と{言|い}います。たとえば「frånvaro från skolan（{学校|がっこう}の{欠席|けっせき}）」です。'})
set_sense('s.komplettering.1',defSv='Det som man lägger till eftersom något saknades, till exempel ett papper.',defJa='{足|た}りなかったために{加|くわ}えるもの。たとえば{足|た}りなかった{書類|しょるい}。',
  explanation={'sv':'Om något saknas i en uppgift eller i papper som man har skickat, får man göra en komplettering. Det betyder att man skickar in det som saknas. På universitetet kan läraren be om en komplettering när en uppgift inte är helt klar.',
    'ja':'{課題|かだい}や{送|おく}った{書類|しょるい}に{足|た}りないものがあるとき、「komplettering（{補足|ほそく}）」をすることになります。{足|た}りないものを{送|おく}るということです。{大学|だいがく}では、{課題|かだい}が{完全|かんぜん}でないとき、{先生|せんせい}が{補足|ほそく}を{求|もと}めることがあります。'})
set_sense('s.återkoppling.1',explanation={'sv':'Återkoppling betyder att man berättar för någon hur deras arbete har varit. God återkoppling säger både vad som var bra och vad som kan bli bättre, och den ges på ett snällt och tydligt sätt. Ordet används mycket i skolan och på jobbet.',
  'ja':'「återkoppling」は「feedback（フィードバック）」のスウェーデン{語|ご}で、{相手|あいて}の{仕事|しごと}がどうだったかを{伝|つた}えることです。よいフィードバックは、よかった{点|てん}ともっとよくできる{点|てん}の{両方|りょうほう}を、やさしくはっきり{伝|つた}えます。{学校|がっこう}や{職場|しょくば}でよく{使|つか}われる{言葉|ことば}です。'})

E=[
n('förlängning','en förlängningen förlängningar förlängningarna','B1',
  s('（{期限|きげん}の）{延長|えんちょう}','Mer tid för något än man först hade fått, till exempel för att lämna in en uppgift.','{課題|かだい}の{提出|ていしゅつ}などのために、{最初|さいしょ}に{決|き}められたより{多|おお}くの{時間|じかん}をもらうこと。',
    'Kan jag få förlängning på uppgiften?','{課題|かだい}の{期限|きげん}を{延|の}ばしてもらえますか。',
    order=1,lab='mer tid',coll=['få förlängning','be om förlängning','en veckas förlängning'],
    ex2=('Hon fick en veckas förlängning eftersom hon hade varit sjuk.','{彼女|かのじょ}は{病気|びょうき}だったので、{期限|きげん}を1{週間|しゅうかん}{延|の}ばしてもらいました。'),
    expl=('Den som får förlängning får mer tid, så att det man ska göra blir klart senare än det var bestämt. På universitetet kan man be om förlängning om man har varit sjuk. Man kan också få förlängning när man har lånat en bok och behöver den längre.',
          '「förlängning」をもらうと、{時間|じかん}が{増|ふ}えて、{決|き}められていたより{遅|おそ}く{終|お}わらせてよくなります。{大学|だいがく}では、{病気|びょうき}だったときなどに{延長|えんちょう}を{頼|たの}むことができます。{借|か}りた{本|ほん}がもっと{長|なが}く{必要|ひつよう}なときの{貸|か}し{出|だ}しの{延長|えんちょう}にも{使|つか}います。')),
  s('（スポーツの）{延長戦|えんちょうせん}','Extra tid i en match när det står lika när tiden är slut.','{試合|しあい}の{時間|じかん}が{終|お}わったときに{同点|どうてん}だった{場合|ばあい}の、{追加|ついか}の{時間|じかん}。',
    'Matchen gick till förlängning.','{試合|しあい}は{延長戦|えんちょうせん}にもつれこみました。',
    order=2,lab='i en match'),
  s('{延長|えんちょう}（{部分|ぶぶん}）','Det som gör något längre, till exempel en väg.','{道|みち}など、あるものを{長|なが}くする{部分|ぶぶん}。',
    'Den nya vägen är en förlängning av den gamla.','{新|あたら}しい{道|みち}は{古|ふる}い{道|みち}を{延長|えんちょう}したものです。',
    order=3,lab='gör längre',lv='B2'),
  inv='SO'),
x('angående','preposition','B2',
  s('〜について、〜に{関|かん}して','Om, när det gäller. Används mest i mejl, brev och andra formella texter.','「〜について」「〜に{関|かん}して」。おもにメールや{手紙|てがみ}など、{改|あらた}まった{文章|ぶんしょう}で{使|つか}う。',
    'Jag skriver angående min uppgift.','{私|わたし}の{課題|かだい}についてご{連絡|れんらく}しています。',
    coll=['angående något','Angående: … (i ämnesraden)'],
    ex2=('Har du några frågor angående kursen?','{講座|こうざ}について{何|なに}か{質問|しつもん}はありますか。'),
    expl=('Angående säger vad ett mejl eller en fråga gäller. Det står ofta i början av ett mejl: Jag skriver angående seminariet på fredag. Angående är mer formellt än om och betyder ungefär samma sak som när det gäller.',
          '「angående」は、メールや{質問|しつもん}が{何|なに}に{関|かん}するものかを{示|しめ}します。メールの{始|はじ}めによく{使|つか}います：「Jag skriver angående seminariet på fredag（{金曜日|きんようび}のゼミについてご{連絡|れんらく}しています）」。「om（〜について）」より{改|あらた}まっていて、「när det gäller」とほぼ{同|おな}じ{意味|いみ}です。')),
  inv='SO'),
x('beträffande','preposition','B2',
  s('〜に{関|かん}しては、〜については','När det gäller. Ett formellt ord som ofta står först i en mening och säger vad den gäller.','「〜に{関|かん}しては」。{文|ぶん}の{始|はじ}めによく{置|お}いて、{何|なに}についての{文|ぶん}かを{示|しめ}す、{改|あらた}まった{言葉|ことば}。',
    'Beträffande din fråga om förlängning kan jag svara ja.','{延長|えんちょう}についてのご{質問|しつもん}に{関|かん}しては、お{受|う}けできます。',
    coll=['beträffande något'],
    ex2=('Jag har några frågor beträffande inlämningen.','{提出|ていしゅつ}に{関|かん}して、いくつか{質問|しつもん}があります。'),
    expl=('Beträffande betyder samma sak som angående och när det gäller, men det låter mer formellt. Det passar när man i ett mejl går över till en ny sak: Beträffande min frånvaro i tisdags … I ett vanligt samtal säger man hellre om eller när det gäller.',
          '「beträffande」は「angående」や「när det gäller」と{同|おな}じ{意味|いみ}ですが、より{改|あらた}まって{聞|き}こえます。メールで{次|つぎ}の{話題|わだい}に{移|うつ}るときに{合|あ}います：「Beträffande min frånvaro i tisdags …（{火曜日|かようび}の{欠席|けっせき}に{関|かん}しては…）」。ふだんの{会話|かいわ}では「om」や「när det gäller」のほうがよく{使|つか}われます。')),
  inv='SO'),
x('vänliga hälsningar','phrase','B1',
  s('よろしくお{願|ねが}いします（メールや{手紙|てがみ}の{結|むす}び）','Skrivs sist i ett mejl eller ett brev, före ens namn.','メールや{手紙|てがみ}の{最後|さいご}、{自分|じぶん}の{名前|なまえ}の{前|まえ}に{書|か}く{言葉|ことば}。',
    'Tack för hjälpen! Vänliga hälsningar, Sara','{手伝|てつだ}ってくれてありがとう。よろしくお{願|ねが}いします。サラ',
    ex2=('Jag ser fram emot ditt svar. Vänliga hälsningar, Kenji','お{返事|へんじ}をお{待|ま}ちしています。よろしくお{願|ねが}いします。ケンジ'),
    expl=('Vänliga hälsningar är ett vanligt sätt att sluta ett mejl till en lärare eller någon man inte känner så väl. Det låter trevligt men inte för personligt. Till en vän skriver man ofta något kortare, och i mycket formella brev något ännu mer formellt.',
          '「Vänliga hälsningar」は、{先生|せんせい}やあまりよく{知|し}らない{人|ひと}へのメールを{終|お}えるときによく{使|つか}う{言|い}い{方|かた}です。{感|かん}じがよく、それでいて{親|した}しすぎません。{友|とも}だちにはもっと{短|みじか}い{言|い}い{方|かた}をよく{使|つか}い、とても{改|あらた}まった{手紙|てがみ}ではさらにかたい{言|い}い{方|かた}を{使|つか}います。')),
  key='vänliga-hälsningar',inv='SO'),
]
order=['s.inlämning.1','s.bifoga.1','s.bekräftelse.1','s.frånvaro.1','förlängning','s.komplettering.1','s.återkoppling.1','angående','beträffande','vänliga hälsningar']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Ett mejl till Karin',[
 'Kenji har varit sjuk i en vecka och har inte kunnat göra sin uppgift. Han vet att sista dag för inlämning är på fredag. Sara säger att han ska mejla Karin. Så här skriver han:',
 '”Hej Karin! Jag skriver angående uppgiften om språk och samhälle. Jag har varit sjuk sedan i måndags och har inte kunnat arbeta. Jag bifogar ett papper från läkaren. Kan jag få en veckas förlängning? Beträffande min frånvaro på seminariet i tisdags undrar jag om jag kan göra en komplettering, till exempel en kort text. Vänliga hälsningar, Kenji”',
 'Samma dag får Kenji svar. Karin ger honom förlängning till nästa fredag. Som komplettering ska han skriva en sida om artikeln från seminariet. Kenji skickar en kort bekräftelse: ”Tack, det gör jag!”',
 'Två veckor senare får han återkoppling på uppgiften. Karin tycker att texten är bra, men hon vill att han ska ge fler exempel.'],
 [ch('q1','cause','Varför skriver Kenji till Karin?',['Han har varit sjuk och inte kunnat göra uppgiften','Han vill byta grupp','Han har inte förstått uppgiften','Han vill ha en ny bok'],'Kenji har varit sjuk i en vecka och har inte kunnat göra sin uppgift.','{病気|びょうき}で{課題|かだい}ができなかったからです。'),
  ch('q2','detail','Vad bifogar Kenji i mejlet?',['Ett papper från läkaren','Sin uppgift','En artikel','En bild'],'Jag bifogar ett papper från läkaren.','{医者|いしゃ}の{書類|しょるい}を{添付|てんぷ}しています。'),
  ch('q3','usage','Vad betyder ”beträffande min frånvaro” i mejlet?',['När det gäller min frånvaro','Efter min frånvaro','Utan min frånvaro','Före min frånvaro'],'Beträffande min frånvaro på seminariet i tisdags undrar jag om jag kan göra en komplettering …','「{欠席|けっせき}に{関|かん}しては」という{意味|いみ}です。'),
  tf('q4','detail','Kenji måste lämna in uppgiften på fredag samma vecka.',False,'Karin ger honom förlängning till nästa fredag.','カリンは{次|つぎ}の{金曜日|きんようび}まで{期限|きげん}を{延|の}ばしてくれます。'),
  tf('q5','inference','Karin tycker att Kenjis text kan bli ännu bättre.',True,'Karin tycker att texten är bra, men hon vill att han ska ge fler exempel.','よい{文章|ぶんしょう}ですが、もっと{例|れい}を{挙|あ}げてほしいと{思|おも}っています。')])
conv=('Ni pratar om hur man skriver ett mejl till en lärare.',
 ['Hur börjar och slutar du ett mejl till en lärare?','När är det rätt att be om förlängning?','Vad skriver du om du inte kan komma till ett seminarium?','Hur vill du helst få återkoppling på det du har skrivit?'])
module('mejla-lararen','SWC-KUL-07-04-07','{先生|せんせい}にメールを{書|か}く',
 'Hur man skriver ett kort och artigt mejl till en lärare: hur man säger vad mejlet handlar om, ber om mer tid, förklarar att man inte kunde vara med, skickar med något, svarar på ett besked och avslutar mejlet.',
 '{先生|せんせい}に{短|みじか}く{丁寧|ていねい}なメールを{書|か}く{方法|ほうほう}を{学|まな}びます。{用件|ようけん}の{示|しめ}し{方|かた}、{期限|きげん}の{延長|えんちょう}の{頼|たの}み{方|かた}、{欠席|けっせき}の{説明|せつめい}、{添付|てんぷ}、{返事|へんじ}への{答|こた}え{方|かた}、そしてメールの{結|むす}び{方|かた}がわかります。',
 'B2',[prev('m.kunskap-och-formaga')],words,reading,conv,E,4867+28)
