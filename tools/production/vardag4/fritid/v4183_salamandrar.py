import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.större-vattensalamander.1', examples=[
  {'sv': 'Det är förbjudet att fånga den större vattensalamandern.', 'ja': 'クシイモリを{捕|つか}まえることは{禁止|きんし}されています。'},
  {'sv': 'Kommunen har grävt nya dammar åt den större vattensalamandern.', 'ja': '{市|し}はクシイモリのために{新|あたら}しい{池|いけ}を{掘|ほ}りました。'}],
  explanation={'sv': 'Den större vattensalamandern kan bli ungefär femton centimeter lång. Ovanpå är den mörk och lite vårtig, och under har den en orange buk med svarta fläckar. På våren får hanen en hög och ojämn kam på ryggen. Den är ovanlig och skyddad i lag, och man måste ofta skydda de dammar där den lever.',
   'ja': 'クシイモリは{長|なが}さ15センチほどになります。{背中|せなか}は{黒|くろ}っぽくて{少|すこ}しざらざらしていて、おなかはオレンジ{色|いろ}で{黒|くろ}い{斑点|はんてん}があります。{春|はる}になると、オスの{背中|せなか}にぎざぎざの{高|たか}いとさかができます。めずらしい{動物|どうぶつ}で{法律|ほうりつ}で{保護|ほご}されており、すんでいる{池|いけ}を{守|まも}る{必要|ひつよう}があることも{多|おお}いです。'})

reading = ('Salamandrar i trädgårdsdammen', [
 'Karin har gjort en liten damm i sin trädgård. En kväll i maj ser hon något som simmar i vattnet. Det har lång svans och fyra korta ben. – En ödla! tänker hon först. Men ödlor simmar inte så här. Det är en vattensalamander.',
 'Karin ringer sin granne Nils, som kan mycket om djur. Han kommer med en lampa. – Det är en mindre vattensalamander, säger han. Titta, hanen har en låg ryggkam. Den större vattensalamandern har en hög och ojämn kam och en fläckig orange buk. Den är ovanligare. Båda är skyddade, och det är förbjudet att fånga dem. Vi får bara titta.',
 'Nils berättar att många förväxlar salamandrar med ödlor. Men ödlor är kräldjur och har torr hud med fjäll. Salamandrar är groddjur. De har slät och fuktig hud och kan också andas genom huden. Hudandningen fungerar bara när huden är fuktig.',
 'På våren lever vattensalamandrarna i dammen. Resten av året lever de på land. De är nattaktiva och gömmer sig på dagen under stenar, stubbar och löv. Där övervintrar de också. Ungarna har gälar när de är små och lever i vattnet.',
 '– Salamandrar har en särskild förmåga, säger Nils. Om de förlorar ett ben eller svansen, kan det växa ut igen. I Mexiko finns axolotln, som har kvar sina gälar hela livet. Och i skogarna i Europa lever eldsalamandern, som är svart med gula fläckar. Karin bestämmer att hon ska låta stenarna runt dammen ligga kvar.',
 ],
 [
  ch('q1', 'detail', 'Vad trodde Karin först att djuret var?', ['En ödla', 'En groda', 'En fisk', 'En orm'],
     '– En ödla! tänker hon först.', '{最初|さいしょ}はトカゲだと{思|おも}いました。'),
  ch('q2', 'detail', 'Hur känner man igen en större vattensalamander?', ['Den har en hög och ojämn kam och en orange buk', 'Den är svart med gula fläckar', 'Den har gälar hela livet', 'Den är grön och kan klättra'],
     'Den större vattensalamandern har en hög och ojämn kam och en fläckig orange buk.', '{高|たか}いぎざぎざのとさかと、オレンジ{色|いろ}のおなかで{見分|みわ}けます。'),
  ch('q3', 'detail', 'Var gömmer sig vattensalamandrarna på dagen?', ['Under stenar, stubbar och löv', 'I träden', 'I husets källare', 'Mitt i dammen'],
     'De är nattaktiva och gömmer sig på dagen under stenar, stubbar och löv.', '{昼間|ひるま}は{石|いし}や{切|き}り{株|かぶ}、{落|お}ち{葉|ば}の{下|した}に{隠|かく}れています。'),
  tf('q4', 'detail', 'Salamandrar är kräldjur med torr hud.', False,
     'Salamandrar är groddjur. De har slät och fuktig hud …', 'サンショウウオは{両生類|りょうせいるい}で、{皮膚|ひふ}は{湿|しめ}っています。'),
  tf('q5', 'inference', 'Karin vill att salamandrarna ska ha ställen att gömma sig på.', True,
     'Karin bestämmer att hon ska låta stenarna runt dammen ligga kvar.', '{石|いし}をそのままにして、{隠|かく}れる{場所|ばしょ}を{残|のこ}すことにしました。'),
 ])
conv = ('Ni pratar om salamandrar och om djur i trädgården.',
 ['Har du sett en salamander någon gång?', 'Hur kan man hjälpa djuren i en trädgård?', 'Vad tycker du om att ha en axolotl som husdjur?', 'Vilken förmåga hos ett djur skulle du själv vilja ha?'])
fs = [{'text': 'I Sverige finns två arter av vattensalamandrar: större och mindre vattensalamander. Båda är fridlysta, och den större vattensalamandern är dessutom skyddad enligt EU:s art- och habitatdirektiv.', 'source': 'Naturvårdsverket (fridlysta arter); artskyddsförordningen (2007:845) 6 §; Artdatabanken, SLU (Sveriges grod- och kräldjur)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Hanen hos större vattensalamander får på våren en hög, taggig ryggkam och har orange buk med svarta fläckar. Hanen hos mindre vattensalamander får en lägre, vågig kam.', 'source': 'Artdatabanken, SLU (Sveriges grod- och kräldjur)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Vattensalamandrar lever i vatten under lektiden på våren och på land resten av året. Där är de aktiva främst på natten och övervintrar under stenar, stubbar och liknande. Larverna har yttre gälar.', 'source': 'Artdatabanken, SLU (Sveriges grod- och kräldjur)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Groddjur tar upp en del av sitt syre genom den fuktiga huden. Salamandrar kan återbilda förlorade ben och svans.', 'source': 'Nationalencyklopedin (groddjur, salamandrar)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Axolotln lever vilt bara i kanaler och sjöar i ett litet område vid Mexico City, behåller sina gälar hela livet och är akut hotad. Eldsalamandern är svart och gul och lever i Mellan- och Sydeuropa, inte i Sverige.', 'source': 'IUCN:s rödlista; Nationalencyklopedin (eldsalamander)', 'checked': '2026-12-03', 'recheck': 'årligen'}]
v4(183, 'salamandrar', 'Salamandrar', 'サンショウウオ',
   'Du lär dig känna igen Sveriges två vattensalamandrar, förstå hur salamandrar lever i vatten och på land och vad som skiljer dem från ödlor.',
   'スウェーデンにいる2{種|しゅ}のイモリの{見分|みわ}け{方|かた}、サンショウウオやイモリが{水|みず}の{中|なか}と{陸|りく}でどのように{暮|く}らすか、そしてトカゲとの{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'groddjur'], factSources=fs)
