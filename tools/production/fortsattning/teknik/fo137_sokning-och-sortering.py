import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.strukturera.1',
    examples=[{'sv': 'Hon strukturerar sina anteckningar i mappar.', 'ja': '{彼女|かのじょ}はメモをフォルダーに{分|わ}けて{整理|せいり}しています。'},
              {'sv': 'Han strukturerar rapporten med tydliga rubriker.', 'ja': '{彼|かれ}ははっきりした{見出|みだ}しで{報告書|ほうこくしょ}を{構成|こうせい}しています。'}],
    explanation={'sv': 'Att strukturera betyder att man bestämmer en ordning för något som är rörigt: man delar upp det i delar och ger varje del en plats. Man kan strukturera en text med rubriker, sitt arbete med en plan eller data i tabeller och mappar. Att städa eller sortera gör man med saker, medan strukturera handlar mer om att skapa själva ordningen.',
                 'ja': '「strukturera」は、ごちゃごちゃしたものに{順序|じゅんじょ}を{決|き}めることです。{部分|ぶぶん}に{分|わ}けて、それぞれに{場所|ばしょ}を{与|あた}えます。{文章|ぶんしょう}を{見出|みだ}しで{整理|せいり}したり、{仕事|しごと}を{計画|けいかく}で{組|く}み{立|た}てたり、データを{表|ひょう}やフォルダーに{整理|せいり}したりします。「städa（{片付|かたづ}ける）」や「sortera（{分|わ}ける）」は{物|もの}に{対|たい}してすることですが、「strukturera」は{順序|じゅんじょ}そのものを{作|つく}ることに{重点|じゅうてん}があります。'})
fix('s.söka-igenom.1',
    examples=[{'sv': 'Appen söker igenom alla dokument på några sekunder.', 'ja': 'アプリは{数秒|すうびょう}ですべての{文書|ぶんしょ}を{調|しら}べます。'}],
    frame={'subject': 'Appen', 'complement': 'mappen'})
fix('s.träff.2', defJa='{検索|けんさく}したり{比|くら}べたりして、{合|あ}うものが{見|み}つかること。')

reading = ('Hur en sökning fungerar', [
 'När du skriver ett sökord i en app eller på nätet vill du få svar på en gång. För att det ska gå snabbt måste uppgifterna vara sökbara. Det betyder att någon har strukturerat dem i förväg, till exempel i en databas där varje uppgift har sin bestämda plats.',
 'Appen söker igenom databasen och letar efter allt som stämmer med ditt sökord. Varje sak som stämmer kallas en träff. Ibland får man bara några få träffar, ibland flera tusen.',
 'Därför måste träffarna sorteras. Oftast sorterar appen efter relevans, alltså hur väl varje träff passar det du söker efter. Det som passar bäst hamnar först. Du kan också välja att sortera efter pris eller datum. Om du vill se de nyaste sakerna först kan du visa listan i omvänd ordning.',
 'I många databaser är uppgifterna länkade till varandra. En kund i en butik på nätet kan vara länkad till alla sina beställningar. Då räcker det att hitta kunden för att se allt som kunden har köpt.',
 'De flesta appar sparar också en sökhistorik, en lista över det du har sökt efter tidigare. Den gör det lätt att hitta tillbaka till något, men den visar också mycket om dig. Därför kan det vara klokt att rensa sökhistoriken ibland, särskilt på en dator som flera personer använder.'],
 [ch('q1', 'detail', 'Vad kallas varje sak som stämmer med sökordet?', ['En träff', 'En relevans', 'En sökhistorik', 'En beställning'],
     'Varje sak som stämmer kallas en träff.', '{検索語|けんさくご}に{合|あ}うものを「träff（ヒット）」と{呼|よ}びます。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Jag vill se de dyraste först. Kan du sortera listan ___?”', ['i omvänd ordning', 'i sökhistoriken', 'efter en träff', 'med en länk'],
     'Om du vill se de nyaste sakerna först kan du visa listan i omvänd ordning.', '{順番|じゅんばん}を{反対|はんたい}にしたいときは「i omvänd ordning」と{言|い}います。'),
  tf('q3', 'detail', 'När appen sorterar efter relevans hamnar det billigaste först.', False,
     'Det som passar bäst hamnar först.', '{関連度順|かんれんどじゅん}では、{一番|いちばん}{合|あ}うものが{最初|さいしょ}に{来|き}ます。{安|やす}いものとは{限|かぎ}りません。'),
  tf('q4', 'inference', 'Om kunden är länkad till sina beställningar behöver man inte söka efter varje beställning för sig.', True,
     'Då räcker det att hitta kunden för att se allt som kunden har köpt.', '{客|きゃく}を{見|み}つければ、その{人|ひと}が{買|か}ったものが{全部|ぜんぶ}わかります。'),
  ch('q5', 'inference', 'Varför kan det vara bra att rensa sökhistoriken?', ['Den visar mycket om den som har sökt', 'Appen blir sökbar', 'Träffarna sorteras efter pris', 'Databasen blir större'],
     'Den gör det lätt att hitta tillbaka till något, men den visar också mycket om dig.', '{検索履歴|けんさくりれき}からは、その{人|ひと}について{多|おお}くのことがわかってしまうからです。')])
conv = ('Ni pratar om hur ni söker och sorterar på nätet.',
 ['Vad söker du oftast efter på nätet eller i appar?', 'Sorterar du hellre efter pris, relevans eller datum när du handlar på nätet? Varför?',
  'Brukar du titta i din sökhistorik eller rensa den?', 'Hur strukturerar du dina egna dokument och bilder?'])
fo(137, 'sokning-och-sortering', 'Sökning och sortering', '{検索|けんさく}と{並|なら}べ{替|か}え',
   'Lär dig förklara hur en sökning fungerar: hur uppgifter blir sökbara, hur träffar sorteras och vad en sökhistorik är.',
   '{検索|けんさく}のしくみを{説明|せつめい}できるようになります。{情報|じょうほう}がどう{検索|けんさく}できるようになるか、{検索結果|けんさくけっか}がどう{並|なら}べられるか、{検索履歴|けんさくりれき}とは{何|なに}かを{学|まな}びます。',
   'B1', reading, conv, tags=['teknik', 'it', 'programmering'])
