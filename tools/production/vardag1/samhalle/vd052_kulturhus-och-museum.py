import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kulturhus.1', defSv='Ett stort hus där det finns till exempel ett folkbibliotek, en teater och kurser, och där människor kan träffas.',
    defJa='{公共図書館|こうきょうとしょかん}、{劇場|げきじょう}、{講座|こうざ}などがあり、{人々|ひとびと}が{集|あつ}まれる{大|おお}きな{建物|たてもの}。')
fix('s.museum.1', defSv='Ett hus där man kan titta på gamla eller viktiga saker, till exempel bilder eller saker från historien.',
    defJa='{絵|え}や{歴史的|れきしてき}な{物|もの}など、{古|ふる}い{物|もの}や{大切|たいせつ}な{物|もの}を{見|み}ることができる{建物|たてもの}。')
fix('s.utställning.1', defSv='När man visar bilder eller andra saker under en viss tid, så att alla som vill kan komma och titta.')
fix('s.konsthall.1', defSv='Ett hus där man visar utställningar med bilder och liknande, oftast bara under några veckor eller månader.',
    usageNote={'sv': 'Ett museum har egna saker som det visar år efter år. En konsthall har oftast inga egna saker, utan visar nya utställningar hela tiden.',
               'ja': '{博物館|はくぶつかん}や{美術館|びじゅつかん}は{自分|じぶん}の{所蔵品|しょぞうひん}を{何年|なんねん}も{展示|てんじ}します。「konsthall」はふつう{所蔵品|しょぞうひん}を{持|も}たず、{次々|つぎつぎ}に{新|あたら}しい{展覧会|てんらんかい}を{開|ひら}きます。'})
fix('s.konstverk.1', defSv='Något som en konstnär har gjort, till exempel en målning.')
fix('s.monter.1', examples=[{'sv': 'Gamla kläder ligger i en monter av glas.', 'ja': '{古|ふる}い{服|ふく}がガラスのショーケースに{入|はい}っています。'}])
fix('s.monter.2', defSv='En liten plats i en stor hall där ett företag eller en förening visar sina saker under några dagar.',
    defJa='{大|おお}きな{会場|かいじょう}で、{会社|かいしゃ}や{団体|だんたい}が{数日間|すうじつかん}{自分|じぶん}たちのものを{見|み}せる{小|ちい}さな{場所|ばしょ}。',
    examples=[{'sv': 'Föreningen har en monter nära dörren.', 'ja': 'その{団体|だんたい}は{入|い}り{口|ぐち}の{近|ちか}くにブースを{出|だ}しています。'}])
fix('s.museibutik.1', defSv='En liten butik på ett museum, där man kan köpa böcker, kort med bilder och presenter.',
    defJa='{博物館|はくぶつかん}の{中|なか}にある、{本|ほん}や{絵葉書|えはがき}やお{土産|みやげ}を{買|か}える{小|ちい}さな{店|みせ}。')
reading = ('Söndag i kulturhuset', [
 'Mitt i staden ligger ett stort kulturhus. Där finns ett folkbibliotek, en konsthall, en teater och ett litet museum om stadens historia. Många går dit på helgerna.',
 'En söndag går Sara och hennes pappa till konsthallen. Där visas en utställning av unga konstnärer. Det är fri entré, så de behöver ingen biljett. Det finns många konstverk: stora tavlor på väggarna och en hög figur av metall mitt i rummet.',
 'Sedan går de till museet. Där finns många gamla saker från staden. I en monter ligger kläder och verktyg från 1800-talet. Klockan två är det guidad visning, och en kvinna från museet berättar hur människor levde förr.',
 'I museibutiken köper Sara ett kort med en bild av metallfiguren. Pappa köper en bok om stadens historia.',
 'På kvällen ser de en föreställning med dans på den stora scenen. Efteråt säger Sara: – Nästa gång vill jag gå på en konsert här!'],
 [ch('q1', 'detail', 'Vad finns i kulturhuset?', ['Ett folkbibliotek, en konsthall, en teater och ett museum', 'Bara ett museum', 'En simhall och ett folkbibliotek', 'En skola och en konsthall'],
     'Där finns ett folkbibliotek, en konsthall, en teater och ett litet museum om stadens historia.', '{公共図書館|こうきょうとしょかん}、{美術展示館|びじゅつてんじかん}、{劇場|げきじょう}、{博物館|はくぶつかん}があります。'),
  ch('q2', 'usage', 'Sara och pappa behöver ingen biljett till konsthallen. Varför inte?', ['Det är fri entré.', 'De har köpt biljetter förut.', 'Sara är bara ett barn.', 'Konsthallen är stängd.'],
     'Det är fri entré, så de behöver ingen biljett.', '{入場無料|にゅうじょうむりょう}なので、チケットはいりません。'),
  ch('q3', 'detail', 'Vad ligger i montern på museet?', ['Kläder och verktyg från 1800-talet', 'Tavlor från unga konstnärer', 'Kort och böcker', 'Biljetter till teatern'],
     'I en monter ligger kläder och verktyg från 1800-talet.', 'ショーケースには1800{年代|ねんだい}の{服|ふく}や{道具|どうぐ}が{入|はい}っています。'),
  tf('q4', 'detail', 'Sara köper en bok i museibutiken.', False,
     'Pappa köper en bok om stadens historia.', '{本|ほん}を{買|か}ったのはお{父|とう}さんです。サラはカードを{買|か}いました。'),
  tf('q5', 'inference', 'Sara vill komma tillbaka till kulturhuset.', True,
     'Efteråt säger Sara: – Nästa gång vill jag gå på en konsert här!', 'サラは「{次|つぎ}はここでコンサートに{行|い}きたい」と{言|い}っています。')])
conv = ('Ni pratar om kulturhus, museer och föreställningar.',
 ['Vilket museum tycker du bäst om?', 'Går du hellre på konsert eller på teater?',
  'Gillar du guidade visningar, eller går du hellre runt själv?', 'Vad köper du i en museibutik?'])
vd(52, 'kulturhus-och-museum', 'Kulturhus och museum', '{文化会館|ぶんかかいかん}と{博物館|はくぶつかん}',
   'Lär dig berätta om ett besök i ett kulturhus, beskriva det du ser på en utställning och fråga om biljetter och guidade visningar.',
   '{文化会館|ぶんかかいかん}を{訪|おとず}れたときのことを{話|はな}し、{展覧会|てんらんかい}で{見|み}たものを{説明|せつめい}し、チケットやガイドツアーについて{質問|しつもん}できるようになります。',
   'A2', reading, conv, tags=['samhälle', 'kultur', 'offentliga byggnader'])
