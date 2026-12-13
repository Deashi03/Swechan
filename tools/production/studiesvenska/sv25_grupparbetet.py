import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','undervisning']

# Senses moved forward to Studiesvenska: rewritten only where the strict vocabulary check stopped them (same meaning).
set_sense('s.ansvara.1',defSv='Vara den som ska se till att något blir gjort.',defJa='あることがきちんと{行|おこな}われるようにする{役目|やくめ}を{持|も}つ。',
  examples=[{'sv':'Vem ansvarar för maten på festen?','ja':'パーティーの{食事|しょくじ}はだれが{担当|たんとう}していますか。'}])
set_sense('s.samordna.1',
  examples=[{'sv':'Sara samordnar arbetet i gruppen.','ja':'サラはグループの{作業|さぎょう}を{調整|ちょうせい}しています。'},
            {'sv':'Kommunen samordnar arbetet med att hjälpa de äldre.','ja':'{市|し}は、{高齢者|こうれいしゃ}を{支援|しえん}する{取|と}り{組|く}みを{調整|ちょうせい}しています。'}],
  explanation={'sv':'Att samordna betyder att se till att flera personer eller grupper arbetar mot samma mål, utan att två gör samma sak eller att något glöms bort. Ordet används mycket på jobbet: man samordnar ett projekt, en resa eller hjälpen när många behöver den.',
    'ja':'「samordna」は、{複数|ふくすう}の{人|ひと}やグループが、{同|おな}じことを{二重|にじゅう}にしたり{何|なに}かを{忘|わす}れたりせずに、{同|おな}じ{目標|もくひょう}に{向|む}かうようにすることです。{仕事|しごと}でもよく{使|つか}い、プロジェクト、{旅行|りょこう}、{多|おお}くの{人|ひと}が{必要|ひつよう}としているときの{支援|しえん}などを「samordna」します。'},
  frame={'subject':'Hon','complement':'arbetet'})
set_sense('s.sammanställa.1',
  examples=[{'sv':'Han sammanställer svaren från alla grupperna.','ja':'{彼|かれ}はすべてのグループの{答|こた}えをまとめます。'},
            {'sv':'Resultaten sammanställdes i en tabell.','ja':'{結果|けっか}は{表|ひょう}にまとめられました。'}],
  explanation={'sv':'Att sammanställa betyder att man samlar information från flera ställen och sätter ihop den på ett ordnat sätt, till exempel i en lista eller en tabell. Det är inte samma sak som att göra en lång text kort: när man sammanställer samlar man många delar till en.',
    'ja':'「sammanställa」は、いくつかのところから{情報|じょうほう}を{集|あつ}めて、リストや{表|ひょう}などに{整理|せいり}してまとめることです。{長|なが}い{文章|ぶんしょう}を{短|みじか}くすることとは{違|ちが}います。「sammanställa」はたくさんの{部分|ぶぶん}をひとつに{集|あつ}めることです。'})
set_sense('s.organisation.2',
  examples=[{'sv':'Festen blev bra tack vare god organisation.','ja':'しっかりした{段取|だんど}りのおかげで、パーティーはうまくいきました。'},
            {'sv':'Gruppens organisation var dålig, så ingen visste vad hen skulle göra.','ja':'グループの{段取|だんど}りが{悪|わる}かったので、だれも{自分|じぶん}が{何|なに}をすればいいかわかりませんでした。'}],
  collocations=['god organisation','dålig organisation','sköta organisationen'],
  explanation={'sv':'Organisation betyder här hur ett arbete är planerat och ordnat: vem som gör vad och när. Med god organisation går arbetet lätt. I den andra betydelsen är en organisation en grupp som arbetar för samma mål.',
    'ja':'ここでの「organisation」は、{仕事|しごと}がどう{計画|けいかく}され、{整|ととの}えられているか、つまりだれがいつ{何|なに}をするかのことです。{段取|だんど}りがよければ{作業|さぎょう}はうまく{進|すす}みます。もう{一|ひと}つの{意味|いみ}では、{同|おな}じ{目標|もくひょう}に{向|む}かって{活動|かつどう}する{団体|だんたい}のことです。'})

E=[
v('hantera','1 hanterar hanterade hanterat hantera pp=hanterad','B1',
  s('{対処|たいしょ}する、うまく{扱|あつか}う','Ta hand om ett problem eller en svår situation på ett bra sätt.','{問題|もんだい}や{難|むずか}しい{状況|じょうきょう}に、うまく{対応|たいおう}する。',
    'Hur ska vi hantera problemet?','この{問題|もんだい}にどう{対処|たいしょ}すればいいでしょうか。',
    order=1,lab='klara av',frame='Hon|problemet',coll=['hantera ett problem','hantera en situation','hantera kritik'],
    ex2=('Han har svårt att hantera kritik.','{彼|かれ}は{批判|ひはん}にうまく{対応|たいおう}するのが{苦手|にがて}です。'),
    expl=('Den som hanterar ett problem gör något åt det, så att det inte blir värre. Man kan hantera en situation, ett bråk eller sina egna känslor. Med saker betyder hantera i stället att man använder dem eller tar i dem.',
          '{問題|もんだい}を「hantera」する{人|ひと}は、それ{以上|いじょう}{悪|わる}くならないように{何|なに}か{手|て}を{打|う}ちます。{状況|じょうきょう}やけんか、{自分|じぶん}の{気持|きも}ちなどに{使|つか}えます。{物|もの}について{言|い}うときは、{使|つか}ったり{手|て}で{扱|あつか}ったりするという{意味|いみ}になります。')),
  s('{扱|あつか}う、{取|と}り{扱|あつか}う','Använda, ta i eller göra något med en sak, till exempel ett verktyg eller information.','{道具|どうぐ}や{情報|じょうほう}などを{使|つか}ったり、{手|て}で{扱|あつか}ったりする。',
    'Dina personuppgifter hanteras enligt lagen.','あなたの{個人情報|こじんじょうほう}は{法律|ほうりつ}に{従|したが}って{取|と}り{扱|あつか}われます。',
    order=2,lab='använda, ta i',
    ex2=('Han lärde sig snabbt att hantera verktygen.','{彼|かれ}はすぐに{道具|どうぐ}の{扱|あつか}い{方|かた}を{覚|おぼ}えました。')),
  inv=('SO',1)),
n('delmoment','ett delmomentet delmoment delmomenten','B2',
  s('（{作業|さぎょう}や{講座|こうざ}の）{一部分|いちぶぶん}、{段階|だんかい}','En av de mindre delar som ett större arbete eller en kurs är delad i.','{大|おお}きな{作業|さぎょう}や{講座|こうざ}を{分|わ}けた、{小|ちい}さな{部分|ぶぶん}の{一|ひと}つ。',
    'Grupparbetet har tre delmoment.','そのグループワークには{三|みっ}つの{段階|だんかい}があります。',
    coll=['dela upp i delmoment','det första delmomentet','klara ett delmoment'],
    ex2=('Varje delmoment ska vara klart före fredag.','どの{段階|だんかい}も{金曜日|きんようび}までに{終|お}わらせなければなりません。'),
    expl=('Ett delmoment är en del av ett större arbete, som man gör för sig. På universitetet är en kurs ofta delad i delmoment, och man kan få klart ett delmoment i taget. Avsnitt är i stället en del av en text eller en föreläsning.',
          '「delmoment」は、{大|おお}きな{作業|さぎょう}の{一部|いちぶ}で、それだけで{行|おこな}う{部分|ぶぶん}です。{大学|だいがく}では{講座|こうざ}がよくいくつかの「delmoment」に{分|わ}けられていて、{一|ひと}つずつ{終|お}わらせることができます。「avsnitt」は、{文章|ぶんしょう}や{講義|こうぎ}の{一部分|いちぶぶん}を{指|さ}します。')),
  inv='SO'),
]
order=['s.grupparbete.1','s.samarbete.1','s.tidsplan.1','delmoment','s.ansvara.1','s.samordna.1','s.överenskommelse.1','s.organisation.2','hantera','s.sammanställa.1']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Fyra personer och en uppgift',[
 'Kenji, Sara, Ali och Maja har fått ett grupparbete. De ska göra en liten undersökning om hur studenter i Uppsala tar sig till universitetet. Arbetet ska vara klart om tre veckor.',
 'På det första mötet gör de en tidsplan. De delar upp arbetet i fyra delmoment: frågor, svar, analys och text. Varje person ansvarar för ett delmoment. Sara samordnar arbetet och ser till att alla vet vad de ska göra.',
 'De gör också en överenskommelse: alla ska svara på mejl inom en dag, och man säger till direkt om man inte hinner. – Bra organisation gör ett samarbete lättare, säger Ali.',
 'Efter en vecka blir Maja sjuk. Hur ska de hantera det? De bestämmer att Kenji och Ali tar hennes del tillsammans.',
 'Till slut sammanställer Kenji alla svar i ett diagram, och Sara skriver texten. Gruppen är klar en dag innan arbetet ska lämnas in.'],
 [ch('q1','detail','Vad gör gruppen på det första mötet?',['En tidsplan','Ett diagram','En undersökning i stan','En lista med böcker'],'På det första mötet gör de en tidsplan.','{最初|さいしょ}の{会議|かいぎ}でスケジュールを{作|つく}ります。'),
  ch('q2','usage','Vad gör Sara när hon samordnar arbetet?',['Hon ser till att alla vet vad de ska göra','Hon gör hela arbetet själv','Hon skriver alla frågor','Hon pratar med läraren'],'Sara samordnar arbetet och ser till att alla vet vad de ska göra.','サラは、{全員|ぜんいん}が{自分|じぶん}のすることをわかっているように{調整|ちょうせい}します。'),
  ch('q3','detail','Vad är gruppens överenskommelse?',['Alla ska svara på mejl inom en dag','Alla ska träffas varje dag','Kenji ska skriva hela texten','Alla ska arbeta hemma'],'… alla ska svara på mejl inom en dag, och man säger till direkt om man inte hinner.','{全員|ぜんいん}が1{日|にち}{以内|いない}にメールに{返事|へんじ}をすると{決|き}めました。'),
  tf('q4','detail','När Maja blir sjuk tar Kenji och Ali hennes del.',True,'De bestämmer att Kenji och Ali tar hennes del tillsammans.','ケンジとアリがいっしょにマヤの{分|ぶん}を{引|ひ}き{受|う}けます。'),
  tf('q5','inference','Gruppen blir klar för sent.',False,'Gruppen är klar en dag innan arbetet ska lämnas in.','{提出|ていしゅつ}の1{日|にち}{前|まえ}に{終|お}わっています。')])
conv=('Ni pratar om hur det är att arbeta i grupp.',
 ['Vad är svårt med ett grupparbete?','Vill du hellre samordna arbetet eller ansvara för ett delmoment?','Vilken överenskommelse är bra att göra i en grupp?','Hur kan en grupp hantera det om någon inte gör sin del?'])
module('grupparbetet','SWC-KUL-07-04-04','グループワーク',
 'Hur man planerar och genomför ett grupparbete: hur man delar upp arbetet, bestämmer vem som gör vad och när, kommer överens om regler, löser problem som dyker upp och sätter ihop allt till slut.',
 'グループワークを{計画|けいかく}し{実行|じっこう}する{方法|ほうほう}を{学|まな}びます。{作業|さぎょう}の{分|わ}け{方|かた}、だれがいつ{何|なに}をするかの{決|き}め{方|かた}、ルールの{取|と}り{決|き}め、{途中|とちゅう}で{起|お}きた{問題|もんだい}への{対処|たいしょ}、そして{最後|さいご}にすべてをまとめる{言|い}い{方|かた}がわかります。',
 'B1',[prev('m.seminariet')],words,reading,conv,E,4867+25)
