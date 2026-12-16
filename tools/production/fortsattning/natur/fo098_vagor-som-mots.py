import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.överljudsknall.1', explanation={
 'sv': 'En överljudsknall bildas när ett plan flyger fortare än ljudet. Ljudvågorna trycks ihop till en stark tryckvåg som följer efter planet. När den når marken hör man ett mycket högt ljud, ibland två. Därför får vanliga plan inte flyga fortare än ljudet över land.',
 'ja': 'ソニックブームは、{飛行機|ひこうき}が{音|おと}より{速|はや}く{飛|と}ぶときにできます。{音波|おんぱ}が{押|お}し{縮|ちぢ}められて{強|つよ}い{圧力|あつりょく}の{波|なみ}になり、{飛行機|ひこうき}のあとについていきます。それが{地上|ちじょう}に{届|とど}くと、とても{大|おお}きな{音|おと}が{一回|いっかい}、ときには{二回|にかい}{聞|き}こえます。そのため、ふつうの{飛行機|ひこうき}は{陸|りく}の{上|うえ}で{音|おと}より{速|はや}く{飛|と}んではいけません。'})
fix('s.destruktiv-interferens.1', examples=[
 {'sv': 'Destruktiv interferens kan göra att det blir tyst på vissa platser i ett rum.', 'ja': '{弱|よわ}め{合|あ}う{干渉|かんしょう}によって、{部屋|へや}のある{場所|ばしょ}では{音|おと}が{聞|き}こえなくなることがあります。'},
 {'sv': 'Hörlurarna använder destruktiv interferens för att ta bort ljudet från motorn.', 'ja': 'ヘッドホンは、{弱|よわ}め{合|あ}う{干渉|かんしょう}を{使|つか}ってエンジンの{音|おと}を{消|け}します。'}],
 explanation={
 'sv': 'Vid destruktiv interferens kommer den ena vågens topp samtidigt som den andra vågens dal. Om vågorna är lika starka tar de ut varandra helt. Det är så vissa hörlurar fungerar: de skickar ut en ljudvåg som är exakt motsatt ljudet utifrån.',
 'ja': '「destruktiv interferens」では、{一方|いっぽう}の{波|なみ}の{山|やま}と、もう{一方|いっぽう}の{波|なみ}の{谷|たに}が{同時|どうじ}に{来|き}ます。{二|ふた}つの{波|なみ}の{強|つよ}さが{同|おな}じなら、{完全|かんぜん}に{打|う}ち{消|け}し{合|あ}います。ある{種|しゅ}のヘッドホンは、この{仕組|しく}みで、{外|そと}の{音|おと}とちょうど{逆|ぎゃく}の{音波|おんぱ}を{出|だ}しています。'})
fix('s.skimra.1', defSv='Lysa svagt i olika färger som ändras när man rör sig.',
 explanation={
 'sv': 'Något som skimrar lyser svagt, ofta i flera färger som ändras när man ser på det från olika håll. Det gäller till exempel bubblor, en tunn hinna av olja på vatten eller vingarna på vissa insekter. Ordet är lite poetiskt och används också om vatten och ljus: sjön skimrade i kvällssolen.',
 'ja': '「skimra」は、{見|み}る{方向|ほうこう}によって{変|か}わるいくつかの{色|いろ}で、かすかに{光|ひか}ることです。シャボン{玉|だま}、{水|みず}に{浮|う}いた{薄|うす}い{油|あぶら}の{膜|まく}、ある{種|しゅ}の{虫|むし}の{羽|はね}などに{使|つか}います。{少|すこ}し{詩的|してき}な{言葉|ことば}で、{水|みず}や{光|ひかり}にも{使|つか}います：「sjön skimrade i kvällssolen（{湖|みずうみ}が{夕日|ゆうひ}にきらめいていた）」。'})
reading = ('När vågor möts', [
 'När två vågor möts läggs de ihop. Det kallas interferens. Om en vågtopp möter en annan vågtopp blir vågen större. Det kallas konstruktiv interferens. Om en vågtopp möter en vågdal tar vågorna ut varandra. Det kallas destruktiv interferens.',
 'Destruktiv interferens används i hörlurar med brusreducering. Små mikrofoner lyssnar på brus från till exempel motorer eller tåg. Sedan skickar hörlurarna ut en motsatt ljudvåg, och bruset blir mycket svagare.',
 'Om två toner har nästan samma frekvens, möts topparna ibland och ibland inte. Då blir ljudet starkare och svagare om och om igen. Det kallas svävning. Den som stämmer ett piano lyssnar efter svävningar. När de försvinner har strängarna exakt samma tonhöjd.',
 'Interferens finns också för ljus. Bubblor och olja på vatten skimrar i olika färger. Ljuset studsar mot både ovansidan och undersidan av den tunna hinnan, och de två ljusvågorna möts. För vissa färger blir det konstruktiv interferens.',
 'När ett flygplan flyger nästan lika fort som ljudet, trycks ljudvågorna ihop framför planet. Det blir som en vägg av luft. När planet flyger fortare än ljudet har det brutit ljudvallen, och på marken hör man en överljudsknall.'],
 [ch('q1', 'detail', 'Vad händer när en vågtopp möter en vågdal?', ['Vågorna tar ut varandra', 'Vågen blir större', 'Det blir en överljudsknall', 'Det blir svävning'],
     'Om en vågtopp möter en vågdal tar vågorna ut varandra.', '{波|なみ}の{山|やま}と{谷|たに}が{出会|であ}うと、{打|う}ち{消|け}し{合|あ}います。'),
  ch('q2', 'usage', 'Hur fungerar hörlurar med brusreducering?', ['De skickar ut en motsatt ljudvåg', 'De gör musiken starkare', 'De stänger örat helt', 'De skapar svävningar'],
     'Sedan skickar hörlurarna ut en motsatt ljudvåg, och bruset blir mycket svagare.', '{逆|ぎゃく}の{音波|おんぱ}を{出|だ}して、{雑音|ざつおん}を{弱|よわ}くします。'),
  tf('q3', 'inference', 'Svävningar hörs när två strängar har exakt samma tonhöjd.', False,
     'När de försvinner har strängarna exakt samma tonhöjd.', '{音|おと}の{高|たか}さがぴったり{同|おな}じになると、うなりは{消|き}えます。'),
  tf('q4', 'detail', 'Färgerna i bubblor beror på interferens.', True,
     'Ljuset studsar mot både ovansidan och undersidan av den tunna hinnan, och de två ljusvågorna möts.', '{薄|うす}い{膜|まく}の{表|おもて}と{裏|うら}で{反射|はんしゃ}した{光|ひかり}が{干渉|かんしょう}するので、{色|いろ}が{見|み}えます。'),
  ch('q5', 'detail', 'När hör man en överljudsknall?', ['När ett plan flyger fortare än ljudet', 'När ett plan landar', 'När två toner möts', 'När man stämmer ett piano'],
     'När planet flyger fortare än ljudet har det brutit ljudvallen, och på marken hör man en överljudsknall.', '{飛行機|ひこうき}が{音|おと}より{速|はや}く{飛|と}ぶと、{地上|ちじょう}でソニックブームが{聞|き}こえます。')])
conv = ('Ni pratar om ljud, brus och vågor i vardagen.',
 ['Använder du hörlurar med brusreducering? När?', 'Vilket brus tycker du är lugnande, och vilket är störande?',
  'Har du sett något som skimrar i olika färger? Var?', 'Har du hört en överljudsknall eller ett mycket högt ljud från ett flygplan?'])
fo(98, 'vagor-som-mots', 'Vågor som möts', '{出会|であ}う{波|なみ}',
   'Lär dig förklara vad som händer när vågor möts, hur hörlurar kan ta bort brus och varför ett flygplan som flyger fortare än ljudet ger en knall.',
   '{波|なみ}どうしが{出会|であ}うと{何|なに}が{起|お}こるか、ヘッドホンがどのように{雑音|ざつおん}を{消|け}すか、そして{音|おと}より{速|はや}く{飛|と}ぶ{飛行機|ひこうき}がなぜ{大|おお}きな{音|おと}を{出|だ}すのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'fysik', 'vågor'])
