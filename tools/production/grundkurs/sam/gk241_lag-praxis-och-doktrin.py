import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.rättsfall.1', defSv='En fråga som en domstol har fattat beslut om.',
    explanation={
    'sv': 'Ett rättsfall är en konkret fråga som en domstol har fattat beslut om: vad som hände, vad parterna ville och vad domstolen kom fram till. Den som studerar lagar läser många rättsfall för att se hur lagen används i verkligheten.',
    'ja': '「rättsfall」は、{裁判所|さいばんしょ}が{判断|はんだん}を{下|くだ}した{具体的|ぐたいてき}な{事件|じけん}です。{何|なに}が{起|お}きたか、{当事者|とうじしゃ}が{何|なに}を{求|もと}めたか、{裁判所|さいばんしょ}がどう{判断|はんだん}したかが{含|ふく}まれます。{法律|ほうりつ}を{学|まな}ぶ{人|ひと}は、{法律|ほうりつ}が{実際|じっさい}にどう{使|つか}われるかを{知|し}るために、たくさんの{事件|じけん}を{読|よ}みます。'})
fix('s.prejudikat.1', explanation={
    'sv': 'Ett prejudikat är ett beslut som visar hur en lag ska förstås. I Sverige är det främst Högsta domstolen, och den högsta domstolen för frågor om myndigheter, som ger prejudikat. Andra domstolar måste inte följa dem enligt lag, men de gör det nästan alltid.',
    'ja': '「prejudikat（{先例|せんれい}）」は、{法律|ほうりつ}をどう{理解|りかい}すべきかを{示|しめ}す{判断|はんだん}です。スウェーデンでは、おもに{最高裁判所|さいこうさいばんしょ}と、{行政|ぎょうせい}の{問題|もんだい}を{扱|あつか}う{最高行政裁判所|さいこうぎょうせいさいばんしょ}が{先例|せんれい}を{示|しめ}します。ほかの{裁判所|さいばんしょ}に{従|したが}う{法的|ほうてき}な{義務|ぎむ}はありませんが、ほとんどいつも{従|したが}います。'})
fix('s.doktrin.1', explanation={
    'sv': 'I juridiska sammanhang betyder doktrin böcker och artiklar av forskare som studerar lagar. Doktrinen är en rättskälla, men den väger lättare än lagar och prejudikat. I andra sammanhang kan doktrin också betyda en grundläggande idé eller plan, till exempel för ett lands försvar.',
    'ja': '{法律|ほうりつ}の{分野|ぶんや}では、「doktrin」は{法律|ほうりつ}を{研究|けんきゅう}する{学者|がくしゃ}の{本|ほん}や{論文|ろんぶん}のことです。{法源|ほうげん}の{一|ひと}つですが、{法律|ほうりつ}や{先例|せんれい}より{重|おも}みは{軽|かる}いです。{法律|ほうりつ}{以外|いがい}では、{国|くに}の{防衛|ぼうえい}についての{基本的|きほんてき}な{考|かんが}え{方|かた}や{方針|ほうしん}という{意味|いみ}もあります。'})
fix('s.doktrin.2', examples=[
    {'sv': 'Landet har en doktrin som säger när försvaret får användas.', 'ja': 'その{国|くに}には、{軍|ぐん}をいつ{使|つか}ってよいかを{定|さだ}めたドクトリンがあります。'}])
fix('s.sedvänja.1', explanation={
    'sv': 'En sedvänja är ett sätt att göra något som har funnits under mycket lång tid. Ordet är lite gammaldags och formellt. I vardagen säger man oftare tradition. När det gäller lagar kan en sedvänja ibland vara lika viktig som en skriven regel.',
    'ja': '「sedvänja」は、とても{長|なが}い{間|あいだ}{続|つづ}いてきたやり{方|かた}です。{少|すこ}し{古風|こふう}でかたい{言葉|ことば}で、ふだんは「tradition（{伝統|でんとう}）」とよく{言|い}います。{法律|ほうりつ}の{世界|せかい}では、{慣習|かんしゅう}が{書|か}かれた{規則|きそく}と{同|おな}じくらい{重要|じゅうよう}になることがあります。'})

fix('s.vägledande.1', examples=[
 {'sv': 'De högsta domstolarnas beslut är vägledande för andra domstolar.', 'ja': '{最高|さいこう}の{裁判所|さいばんしょ}の{判断|はんだん}は、ほかの{裁判所|さいばんしょ}の{指針|ししん}になります。'},
 {'sv': 'Utredningen fick en vägledande roll för hela arbetet.', 'ja': 'その{調査|ちょうさ}は、{仕事|しごと}{全体|ぜんたい}の{指針|ししん}となる{役割|やくわり}を{果|は}たしました。'}])
reading = ('Var hittar domstolen svaret?', [
 'När en domstol ska fatta beslut, måste den veta vad som gäller. Det som domstolen letar i kallas rättskällor. De används i en viss ordning, och den viktigaste rättskällan är lagen.',
 'Men en lag kan vara otydlig. Då läser man lagens förarbeten, till exempel utredningar och propositioner. I förarbetena står det varför lagen behövs och vad den ska betyda.',
 'Domstolen tittar också på tidigare rättsfall. När domstolarna har bestämt på samma sätt många gånger i en viss sorts fråga, kallas det rättspraxis. Ett beslut från en av de högsta domstolarna kan bli ett prejudikat. Andra domstolar måste inte följa det enligt lag, men det är vägledande, och de följer det nästan alltid.',
 'Forskare skriver också om hur lagar ska förstås. Det kallas doktrin. En lagkommentar är en bok som går igenom en lag bit för bit. Doktrinen är en rättskälla, men den väger lättare än lagar och prejudikat.',
 'Till sist finns det regler som inte står i någon lag. De gäller eftersom människor har följt dem under mycket lång tid. Sådana regler kallas sedvanerätt. Ett känt exempel är rätten att röra sig fritt i naturen, som bygger på en gammal sedvänja.'],
 [ch('q1', 'detail', 'Vilken är den viktigaste rättskällan?', ['Lagen', 'Doktrinen', 'Lagkommentaren', 'Sedvanerätten'],
     'De används i en viss ordning, och den viktigaste rättskällan är lagen.', 'もっとも{重要|じゅうよう}な{法源|ほうげん}は{法律|ほうりつ}です。'),
  ch('q2', 'usage', 'Vad läser man när en lag är otydlig?', ['Lagens förarbeten', 'Tidningar', 'Partiprogram', 'Reklam'],
     'Då läser man lagens förarbeten, till exempel utredningar och propositioner.', '{法律|ほうりつ}がはっきりしないときは、{調査報告|ちょうさほうこく}や{政府案|せいふあん}などの{立法資料|りっぽうしりょう}を{読|よ}みます。'),
  tf('q3', 'inference', 'Andra domstolar måste enligt lag följa ett prejudikat.', False,
     'Andra domstolar måste inte följa det enligt lag, men det är vägledande, och de följer det nästan alltid.', 'ほかの{裁判所|さいばんしょ}に{法的|ほうてき}な{義務|ぎむ}はありませんが、{先例|せんれい}は{指針|ししん}となり、ほとんどいつも{従|したが}われます。'),
  ch('q4', 'detail', 'Vad är en lagkommentar?', ['En bok som går igenom en lag bit för bit', 'Ett beslut från en domstol', 'En regel som inte står i någon lag', 'Ett förslag från regeringen'],
     'En lagkommentar är en bok som går igenom en lag bit för bit.', '{逐条解説書|ちくじょうかいせつしょ}は、{法律|ほうりつ}を{少|すこ}しずつ{順|じゅん}に{解説|かいせつ}する{本|ほん}です。'),
  tf('q5', 'detail', 'Rätten att röra sig fritt i naturen bygger på en gammal sedvänja.', True,
     'Ett känt exempel är rätten att röra sig fritt i naturen, som bygger på en gammal sedvänja.', '{自然|しぜん}の{中|なか}を{自由|じゆう}に{歩|ある}ける{権利|けんり}は、{古|ふる}い{慣習|かんしゅう}に{基|もと}づいています。')])
conv = ('Ni pratar om hur man tar reda på vad lagen säger.',
 ['Var skulle du leta om du ville veta vad en lag betyder?', 'Är det bra att domstolar följer tidigare beslut? Varför?',
  'Finns det regler i Japan som inte står i någon lag men som alla följer?', 'Vad tycker du om rätten att röra sig fritt i naturen?'])
gk(241, 'lag-praxis-och-doktrin', 'Lag, praxis och doktrin', '{法律|ほうりつ}、{判例|はんれい}、{学説|がくせつ}',
   'Lär dig förklara var domstolar letar efter svar när de ska fatta beslut, och hur mycket de olika källorna väger.',
   '{裁判所|さいばんしょ}が{判断|はんだん}するときにどこで{答|こた}えを{探|さが}すのか、そしてそれぞれの{法源|ほうげん}がどれくらい{重|おも}みを{持|も}つのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'lag', 'rättskällor'],
   factSources=[('Allemansrätten bygger på gammal sedvänja och nämns i grundlagen, men är inte närmare reglerad i en egen lag.', 'Regeringsformen 2 kap. 15 § (riksdagen.se) och Naturvårdsverket: Allemansrätten', 'årligen')])
