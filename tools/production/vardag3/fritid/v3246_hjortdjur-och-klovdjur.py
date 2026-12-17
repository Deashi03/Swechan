import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.dovhjort.1', defSv='Ett hjortdjur med ljusa prickar på den bruna kroppen. Gevirets ändar är breda och platta.')
fix('s.idissla.1', explanation={
    'sv': 'Att idissla betyder att ett djur först sväljer maten snabbt och sedan, när det vilar, får upp den i munnen igen och tuggar den en gång till. Kor, får, getter och hjortdjur idisslar. Deras mage har fyra delar, och det gör att de kan få näring från gräs och blad.',
    'ja': '「idissla」は、{動物|どうぶつ}がまず{食|た}べ{物|もの}をすばやく{飲|の}み{込|こ}み、{休|やす}んでいるときにそれを{口|くち}に{戻|もど}して、もう{一度|いちど}かむことです。ウシ、ヒツジ、ヤギ、シカの{仲間|なかま}などが{反芻|はんすう}します。{胃|い}が{四|よっ}つに{分|わ}かれているので、{草|くさ}や{葉|は}から{栄養|えいよう}をとることができます。'})
fix('s.vildsvin.1', defSv='Ett vilt, kraftigt djur som liknar en gris. Det har mörkt, grovt hår och vassa tänder som sticker ut ur munnen.')
fix('s.myskoxe.1', defSv='Ett stort klövdjur med mycket långt, mörkt hår och böjda horn. Det lever i kalla områden i norr.',
    examples=[
    {'sv': 'Myskoxen klarar stark kyla tack vare sitt långa hår.', 'ja': 'ジャコウウシは{長|なが}い{毛|け}のおかげで{厳|きび}しい{寒|さむ}さに{耐|た}えられます。'},
    {'sv': 'Myskoxarna ställer sig i en ring när vargar kommer.', 'ja': 'オオカミが{来|く}ると、ジャコウウシは{輪|わ}になって{立|た}ちます。'}],
    explanation={
    'sv': 'Myskoxen är ett stort klövdjur med mycket långt och tjockt hår och kraftiga, böjda horn. Den lever i Arktis, till exempel på Grönland och i Kanada. I fjällen i Härjedalen lever också en liten grupp myskoxar som har vandrat in från Norge. Trots namnet är den inte släkt med kor, utan närmare med får och getter.',
    'ja': '「myskoxe」は、とても{長|なが}くて{厚|あつ}い{毛|け}と、{太|ふと}く{曲|ま}がった{角|つの}をもつ{大|おお}きな{偶蹄類|ぐうているい}です。グリーンランドやカナダなどの{北極圏|ほっきょくけん}にすんでいます。スウェーデンのヘリエダーレン{地方|ちほう}の{山|やま}にも、ノルウェーから{移|うつ}ってきた{小|ちい}さな{群|む}れがいます。{名前|なまえ}に「oxe（{雄牛|おうし}）」とありますが、ウシよりもヒツジやヤギに{近|ちか}い{動物|どうぶつ}です。'})
reading = ('Djur med klövar', [
 'Maja och hennes klass besöker en djurpark. – Alla djur i den här delen är klövdjur, säger guiden Ingrid. De har klövar i stället för vanliga fötter. Kor, får och grisar är också klövdjur.',
 'Först ser de älgar, rådjur, kronhjortar och dovhjortar. De är alla hjortdjur. – Hos de flesta hjortdjur är det bara de manliga djuren som har gevir, förklarar Ingrid. Geviret är inte samma sak som horn. En ko eller en tjur har horn hela livet, men en älgtjur fäller sitt gevir varje vinter, och på våren växer ett nytt ut.',
 'Kronhjorten är stor och rödbrun. Dovhjorten är mindre och har ljusa prickar på ryggen. – Dovhjortar ser man ofta i parker i södra Sverige, säger Ingrid.',
 'Djuren betar på ett stort fält. Några ligger ner och idisslar. – Alla hjortdjur idisslar, säger Ingrid. Magen har fyra delar, och därför kan de leva på gräs och blad.',
 'Till sist kommer de till vildsvinen. De gräver i marken med trynet. – Vildsvinet är ett klövdjur, men det idisslar inte, säger Ingrid. Längst bort står en myskoxe med mycket långt hår. En liten grupp myskoxar lever fritt i fjällen i Härjedalen.'],
 [ch('q1', 'detail', 'Vad är skillnaden mellan horn och gevir enligt Ingrid?', ['Gevir faller av varje år, horn sitter kvar', 'Horn faller av varje år, gevir sitter kvar', 'Bara kor har gevir', 'Det finns ingen skillnad'],
     'En ko eller en tjur har horn hela livet, men en älgtjur fäller sitt gevir varje vinter, och på våren växer ett nytt ut.', 'ヘラジカの{枝角|えだづの}は{毎年冬|まいとしふゆ}に{落|お}ちますが、ウシの{角|つの}は{一生|いっしょう}{落|お}ちません。'),
  ch('q2', 'detail', 'Hur ser dovhjorten ut?', ['Den har ljusa prickar på ryggen', 'Den är stor och rödbrun', 'Den har långt, mörkt hår', 'Den har ett platt tryne'],
     'Dovhjorten är mindre och har ljusa prickar på ryggen.', 'ダマジカは{小|ちい}さめで、{背中|せなか}に{白|しろ}っぽい{斑点|はんてん}があります。'),
  ch('q3', 'usage', 'Vad gör djuren som ligger ner och idisslar?', ['De tuggar maten en gång till', 'De sover djupt', 'De gräver i marken', 'De dricker vatten'],
     'Några ligger ner och idisslar.', '「idissla」は、{一度|いちど}{飲|の}み{込|こ}んだ{食|た}べ{物|もの}を{口|くち}に{戻|もど}して、もう{一度|いちど}かむことです。'),
  tf('q4', 'detail', 'Vildsvinet idisslar som hjortdjuren.', False,
     '– Vildsvinet är ett klövdjur, men det idisslar inte, säger Ingrid.', 'イノシシは{偶蹄類|ぐうているい}ですが、{反芻|はんすう}しません。'),
  tf('q5', 'inference', 'Man kan se myskoxar i naturen i Sverige.', True,
     'En liten grupp myskoxar lever fritt i fjällen i Härjedalen.', 'ヘリエダーレンの{山|やま}に、{野生|やせい}のジャコウウシの{小|ちい}さな{群|む}れがいます。')])
conv = ('Ni pratar om hjortdjur, klövdjur och andra djur.',
 ['Har du sett en älg eller ett vildsvin i verkligheten?', 'Vilka klövdjur finns där du kommer ifrån?',
  'Har du ätit kött från ett vilt djur, till exempel älg eller vildsvin?', 'Vilka hjortdjur finns i Japan, till exempel i Nara?'])
v3(246, 'hjortdjur-och-klovdjur', 'Hjortdjur och klövdjur', 'シカ{科|か}の{動物|どうぶつ}と{偶蹄類|ぐうているい}',
   'Lär dig förklara skillnaden mellan klövdjur och hjortdjur och mellan gevir och horn, och berätta hur djur som idisslar kan leva på gräs.',
   '{偶蹄類|ぐうているい}とシカ{科|か}の{動物|どうぶつ}のちがい、{枝角|えだづの}と{角|つの}のちがいを{説明|せつめい}し、{反芻|はんすう}する{動物|どうぶつ}がどうして{草|くさ}だけで{生|い}きられるのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'djur', 'däggdjur'])
