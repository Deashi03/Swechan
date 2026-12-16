import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vattnet på vår blå planet', [
 'Ungefär sju tiondelar av jordens yta är täckt av hav. Det största är Stilla havet. Därefter kommer Atlanten, mellan Europa och Afrika i öster och Amerika i väster, och sedan Indiska oceanen, mellan Afrika, Asien och Australien. Haven är också mycket djupa. På det djupaste stället i Marianergraven, söder om Japan, är det nästan elva kilometer ner till botten.',
 'Havets vatten står aldrig stilla. Golfströmmen är en varm havsström som börjar i havet nära Mexiko och Florida och går mot nordost över Atlanten. I träskmarkerna i Florida lever alligatorer i ett varmt och fuktigt klimat. Det varma vattnet från samma område gör att vintern i Norge och Sverige blir mycket mildare än på andra platser lika långt norrut.',
 'Längst i söder ligger Antarktis, med det kalla Södra ishavet runt omkring. Där lever många pingviner, som inte kan flyga men simmar mycket bra. Ingen bor fast på kontinenten, men varje år kommer polarforskare från många länder. Antarktisfördraget säger att Antarktis bara får användas för fred och forskning. Det är förbjudet med militära baser och med gruvor.',
 'Bara en liten del av allt vatten på jorden är sötvatten. Det mesta av sötvattnet finns i isen på Antarktis och Grönland. En stor del finns också som grundvatten, långt ner i marken.',
 'När det regnar i en skog, sjunker vattnet ner genom skogsbotten med mossa, löv och barr. På vägen ner genom jorden och gruset blir vattnet renare. Därför har grundvatten ofta så bra kvalitet att man kan dricka det utan att rena det särskilt mycket.'],
 [ch('q1', 'detail', 'Hur djupt är det på det djupaste stället i Marianergraven?', ['Nästan elva kilometer', 'Ungefär en kilometer', 'Nästan hundra kilometer', 'Ungefär fem kilometer'],
     'På det djupaste stället i Marianergraven, söder om Japan, är det nästan elva kilometer ner till botten.', 'マリアナ{海溝|かいこう}のいちばん{深|ふか}いところでは、{海底|かいてい}まで11キロメートル{近|ちか}くあります。'),
  tf('q2', 'detail', 'Golfströmmen gör vintern i Sverige kallare.', False,
     'Det varma vattnet från samma område gör att vintern i Norge och Sverige blir mycket mildare än på andra platser lika långt norrut.', 'メキシコ{湾流|わんりゅう}の{暖|あたた}かい{水|みず}のおかげで、ノルウェーやスウェーデンの{冬|ふゆ}は、{同|おな}じくらい{北|きた}にあるほかの{場所|ばしょ}よりずっと{穏|おだ}やかです。'),
  ch('q3', 'usage', 'Vad säger Antarktisfördraget?', ['Antarktis får bara användas för fred och forskning', 'Antarktis hör till ett enda land', 'Man får bygga gruvor på Antarktis', 'Turister får inte resa dit'],
     'Antarktisfördraget säger att Antarktis bara får användas för fred och forskning.', '{南極条約|なんきょくじょうやく}は、{南極|なんきょく}を{平和|へいわ}と{研究|けんきゅう}のためだけに{使|つか}うことを{定|さだ}めています。'),
  ch('q4', 'detail', 'Var finns det mesta av jordens sötvatten?', ['I isen på Antarktis och Grönland', 'I Atlanten', 'I sjöar och älvar', 'I luften'],
     'Det mesta av sötvattnet finns i isen på Antarktis och Grönland.', '{淡水|たんすい}の{大部分|だいぶぶん}は、{南極|なんきょく}とグリーンランドの{氷|こおり}の{中|なか}にあります。'),
  tf('q5', 'inference', 'Skogsbotten hjälper till att göra grundvattnet rent.', True,
     'På vägen ner genom jorden och gruset blir vattnet renare.', '{土|つち}や{砂利|じゃり}を{通|とお}って{下|した}へしみこむ{間|あいだ}に、{水|みず}はきれいになります。')])
conv = ('Ni pratar om haven och om vattnet som vi dricker.',
 ['Vilket hav har du badat i? Hur var vattnet?', 'Vet du var ditt dricksvatten kommer ifrån?',
  'Skulle du vilja resa till Antarktis som turist eller som forskare?', 'Hur skulle livet i Sverige bli utan Golfströmmen?'])
fd(527, 'jordens-hav-och-vatten', 'Jordens hav och vatten', '{地球|ちきゅう}の{海|うみ}と{水|みず}',
   'Lär dig beskriva världshaven och havsströmmarna, förklara vad som gäller för Antarktis och berätta var jordens sötvatten finns.',
   '{世界|せかい}の{海|うみ}と{海流|かいりゅう}について{説明|せつめい}し、{南極|なんきょく}のルールや{地球|ちきゅう}の{淡水|たんすい}がどこにあるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'hav', 'vatten'])
