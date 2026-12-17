import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.materialval.1', explanation={'sv': 'Materialval är ett av de viktigaste besluten när man formger hållbara saker. Ett material kan vara förnybart, starkt eller lätt att återvinna, och det kan också vara gjort av gamla saker. Ofta måste formgivaren välja mellan pris, utseende och miljö.',
  'ja': '{素材選|そざいえら}びは、{持続可能|じぞくかのう}なデザインでもっとも{大切|たいせつ}な{決定|けってい}の{一|ひと}つです。{素材|そざい}には、{再生可能|さいせいかのう}なもの、{丈夫|じょうぶ}なもの、リサイクルしやすいものなどがあり、{古|ふる}い{物|もの}から{作|つく}られたものもあります。デザイナーは{価格|かかく}、{見|み}た{目|め}、{環境|かんきょう}のどれを{優先|ゆうせん}するか{選|えら}ばなければならないことがよくあります。'})

reading = ('Två svenska stolar', [
 'Sara och Johan har köpt sin första lägenhet. De behöver möbler, och en lördag går de till en utställning om svenska möbler i ett museum med en stor glasfasad. Den första salen handlar om två kända formgivare: Carl Malmsten och Bruno Mathsson.',
 'Carl Malmsten var möbelsnickare och älskade gammalt hantverk. Hans möbler är ofta av massivt trä, som den lilla pinnstolen Lilla Åland från 1942.',
 'Bruno Mathsson kom från Värnamo och tänkte mycket på kroppen. Han gjorde stolar i böjträ, med mjuka linjer och ett ryggstöd som följer ryggen. Hans vilstol är låg och lång. Sara provar en kopia och säger: – Vilken sittkomfort!',
 'I nästa sal står moderna möbler: en karmstol med klädsel av ull och stapelbara stolar av faner. Många av dem säljs i platta paket, som man själv ska montera hemma, till exempel hos IKEA.',
 'På vägen hem pratar de om hållbarhet. – En stol av massivt trä är reparerbar, säger Johan. Om ett ben går sönder kan en snickare laga det. Sara håller med. – Materialvalet är viktigt. Trä håller länge, men en billig stol av plast slänger man snart.',
 'Till slut bestämmer de sig: de köper fyra gamla pinnstolar på en loppis och en karmstol i ull.',
 ],
 [
  ch('q1', 'detail', 'Vad var Carl Malmsten förutom formgivare?', ['Möbelsnickare', 'Arkitekt', 'Fotograf', 'Lärare'],
     'Carl Malmsten var möbelsnickare och älskade gammalt hantverk.', 'マルムステンは{家具職人|かぐしょくにん}でした。'),
  ch('q2', 'detail', 'Vilket material använde Bruno Mathsson i sina stolar?', ['Böjträ', 'Plast', 'Metall', 'Sten'],
     'Han gjorde stolar i böjträ, med mjuka linjer och ett ryggstöd som följer ryggen.', 'マットソンは{曲|ま}げ{木|き}の{椅子|いす}を{作|つく}りました。'),
  ch('q3', 'usage', 'Vad menar Sara när hon säger ”Vilken sittkomfort!”?', ['Stolen är mycket skön att sitta i', 'Stolen är mycket dyr', 'Stolen är för låg', 'Stolen är svår att montera'],
     'Sara provar en kopia och säger: – Vilken sittkomfort!', '{座|すわ}り{心地|ごこち}がとてもいい、という{意味|いみ}です。'),
  tf('q4', 'inference', 'Johan tror att en stol av massivt trä kan hålla länge.', True,
     '– En stol av massivt trä är reparerbar, säger Johan.', '{無垢材|むくざい}の{椅子|いす}は{修理|しゅうり}できるので、{長|なが}く{使|つか}えるとジョハンは{考|かんが}えています。'),
  tf('q5', 'detail', 'Sara och Johan köper en vilstol.', False,
     'Till slut bestämmer de sig: de köper fyra gamla pinnstolar på en loppis och en karmstol i ull.', '{買|か}ったのは{古|ふる}い{木|き}の{椅子|いす}{四脚|よんきゃく}と、ウールのひじ{掛|か}け{椅子|いす}です。'),
 ])
conv = ('Ni ska möblera ett vardagsrum och pratar om vilka möbler ni vill ha.',
 ['Vilken möbel hemma tycker du mest om, och varför?', 'Är sittkomfort eller utseende viktigast för dig?', 'Har du någon gång monterat en möbel från ett platt paket?', 'Vilka japanska möbler skulle du vilja visa en svensk vän?'])
fs = [{'text': 'Carl Malmsten (1888–1972) var möbelsnickare och formgivare; pinnstolen Lilla Åland är från 1942.', 'source': 'Nationalencyklopedin, Carl Malmsten', 'checked': '2026-11-27', 'recheck': 'aldrig'}, {'text': 'Bruno Mathsson (1907–1988) från Värnamo var känd för stolar och vilstolar i böjt och formpressat trä.', 'source': 'Nationalencyklopedin, Bruno Mathsson', 'checked': '2026-11-27', 'recheck': 'aldrig'}]
v4(206, 'mobeldesign', 'Möbeldesign', '{家具|かぐ}デザイン',
   'Lär dig tala om möbler och deras formgivning: olika slags stolar, material, vad som gör en stol skön och hur man väljer möbler som håller länge.',
   '{家具|かぐ}とそのデザインについて{話|はな}せるようになります。さまざまな{椅子|いす}の{種類|しゅるい}や{素材|そざい}、{座|すわ}り{心地|ごこち}のよい{椅子|いす}とはどんなものか、そして{長|なが}く{使|つか}える{家具|かぐ}の{選|えら}び{方|かた}を{学|まな}びます。',
   'B2', reading, conv, tags=['design', 'möbler', 'hållbarhet'], factSources=fs)
