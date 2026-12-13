import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kosttillskott.1',
 defSv='Tabletter eller pulver med ämnen som kroppen behöver, som man tar extra.',
 defJa='{体|からだ}に{必要|ひつよう}な{物質|ぶっしつ}が{入|はい}った、{追加|ついか}で{飲|の}む{錠剤|じょうざい}や{粉|こな}。',
 examples=[{'sv': 'Hon tar järn som kosttillskott.', 'ja': '{彼女|かのじょ}は{鉄分|てつぶん}をサプリとして{飲|の}んでいます。'},
  {'sv': 'Läkaren sa att jag inte behöver några kosttillskott.', 'ja': '{医者|いしゃ}は、サプリメントは{必要|ひつよう}ないと{言|い}いました。'}],
 explanation={
 'sv': 'Kosttillskott är tabletter, pulver eller drycker med till exempel järn eller andra ämnen som kroppen behöver, och man tar dem extra, förutom maten. Den som äter många olika sorters mat behöver oftast inte så mycket.',
 'ja': '「kosttillskott」は、{鉄分|てつぶん}など{体|からだ}に{必要|ひつよう}な{物質|ぶっしつ}が{入|はい}った{錠剤|じょうざい}・{粉|こな}・{飲|の}み{物|もの}で、{食事|しょくじ}のほかに{取|と}ります。いろいろなものを{食|た}べている{人|ひと}は、たいていそれほど{必要|ひつよう}ありません。'})
fix('s.stelna.1',
 examples=[{'sv': 'Smält choklad stelnar i kylskåpet.', 'ja': '{溶|と}けたチョコレートは{冷蔵庫|れいぞうこ}で{固|かた}まります。'}],
 explanation={
 'sv': 'Något stelnar när det blir fast och hårt, ofta för att det blir kallare. Het, flytande sten från en vulkan stelnar när den blir kall, och smält choklad stelnar i kylskåpet. Men äggvita stelnar tvärtom när den blir varm.',
 'ja': '{何|なに}かが{固|かた}く{硬|かた}くなることを「stelna」と{言|い}います。たいていは{冷|ひ}えるからです。{火山|かざん}から{出|で}た{熱|あつ}く{流|なが}れる{岩|いわ}は{冷|ひ}えると{固|かた}まり、{溶|と}けたチョコレートは{冷蔵庫|れいぞうこ}で{固|かた}まります。でも{卵白|らんぱく}は{反対|はんたい}に、{熱|ねっ}すると{固|かた}まります。'},
 frame={'subject': 'Chokladen'})
fix('s.stelna.2', defSv='Om kroppen eller en led: bli hård och svår att röra.')
reading = ('Från proteinrik mat till nya celler', [
 'Kroppen behöver protein för att växa och för att byta ut gamla celler mot nya. Proteinrik mat är till exempel fisk, kött, ägg och bönor. I ett ägg finns mycket protein i äggvitan. När man steker ett ägg stelnar äggvitan och blir vit, eftersom värmen ändrar formen på proteinerna.',
 'Många som tränar köper proteinpulver eller andra kosttillskott. Men den som äter många olika sorters mat får oftast tillräckligt med protein ändå.',
 'Kroppen använder protein bland annat när nya celler bildas. Det sker genom celldelning. Först kopierar cellen sin arvsmassa, och sedan delar den sig i två dotterceller. Varje dottercell får en hel kopia av arvsmassan.',
 'Tiden från att en cell bildas tills den själv delar sig kallas cellcykeln. Den är olika lång i olika celler. Celler i huden delar sig ofta, medan många celler i hjärnan nästan aldrig gör det.',
 'Könsceller bildas på ett annat sätt, genom meios. Där delar sig cellen två gånger, och det blir fyra celler med hälften av arvsmassan var. När en äggcell och en spermie smälter ihop, får den nya cellen hela arvsmassan igen, hälften från varje förälder.'],
 [tf('q1', 'detail', 'Äggvitan stelnar när man steker ägget.', True,
     'När man steker ett ägg stelnar äggvitan och blir vit, eftersom värmen ändrar formen på proteinerna.', '{卵|たまご}を{焼|や}くと、{熱|ねつ}でたんぱく{質|しつ}の{形|かたち}が{変|か}わり、{白身|しろみ}が{固|かた}まって{白|しろ}くなります。'),
  ch('q2', 'inference', 'Vem behöver oftast inte proteinpulver, enligt texten?', ['Den som äter många olika sorters mat', 'Den som tränar mycket', 'Den som äter lite fisk', 'Den som är äldre'],
     'Men den som äter många olika sorters mat får oftast tillräckligt med protein ändå.', 'いろいろなものを{食|た}べている{人|ひと}は、たいていたんぱく{質|しつ}が{足|た}りています。'),
  ch('q3', 'usage', 'Vad kallas de två nya cellerna efter en celldelning?', ['Dotterceller', 'Könsceller', 'Cellcykler', 'Äggceller'],
     'Först kopierar cellen sin arvsmassa, och sedan delar den sig i två dotterceller.', '{細胞分裂|さいぼうぶんれつ}でできる{二|ふた}つの{新|あたら}しい{細胞|さいぼう}は「dottercell（{娘細胞|じょうさいぼう}）」です。'),
  ch('q4', 'detail', 'Vilka celler delar sig ofta?', ['Celler i huden', 'Celler i hjärnan', 'Könsceller', 'Äggceller'],
     'Celler i huden delar sig ofta, medan många celler i hjärnan nästan aldrig gör det.', '{皮膚|ひふ}の{細胞|さいぼう}はよく{分裂|ぶんれつ}します。'),
  tf('q5', 'inference', 'Efter meios har varje ny cell lika mycket arvsmassa som den första cellen.', False,
     'Där delar sig cellen två gånger, och det blir fyra celler med hälften av arvsmassan var.', '{減数分裂|げんすうぶんれつ}でできる{細胞|さいぼう}は、それぞれ{半分|はんぶん}の{遺伝情報|いでんじょうほう}しかもちません。')])
conv = ('Ni pratar om protein, mat och hur kroppen växer.',
 ['Vilken proteinrik mat tycker du bäst om?', 'Tar du något kosttillskott? Varför eller varför inte?',
  'Varför tror du att ett sår kan bli helt igen efter några veckor?', 'Varför blir syskon olika, fast de har samma föräldrar?'])
fo(36, 'protein-tillvaxt-och-celldelning', 'Protein, tillväxt och celldelning', 'たんぱく{質|しつ}、{成長|せいちょう}と{細胞分裂|さいぼうぶんれつ}',
   'Lär dig förklara varför kroppen behöver protein, hur en cell delar sig och hur könsceller bildas på ett annat sätt än andra celler.',
   '{体|からだ}になぜたんぱく{質|しつ}が{必要|ひつよう}か、{細胞|さいぼう}がどのように{分裂|ぶんれつ}するか、そして{生殖細胞|せいしょくさいぼう}がほかの{細胞|さいぼう}とどう{違|ちが}う{方法|ほうほう}でつくられるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'celler'])
