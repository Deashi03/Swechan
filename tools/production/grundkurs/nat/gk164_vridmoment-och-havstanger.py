import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.rotationsaxel.1', explanation={
    'sv': 'En rotationsaxel är linjen i mitten som ett föremål vrider sig runt. För ett hjul går den genom mitten av hjulet, för en dörr genom gångjärnen. Jordens rotationsaxel går genom jorden från punkten längst i norr till punkten längst i söder.',
    'ja': '{回転軸|かいてんじく}は、{物|もの}が{回|まわ}るときの{真|ま}ん{中|なか}の{線|せん}です。{車輪|しゃりん}なら{車輪|しゃりん}の{中心|ちゅうしん}を、ドアなら{蝶番|ちょうつがい}を{通|とお}ります。{地球|ちきゅう}の{回転軸|かいてんじく}は、いちばん{北|きた}の{点|てん}からいちばん{南|みなみ}の{点|てん}まで{地球|ちきゅう}を{通|とお}っています（{北極|ほっきょく}と{南極|なんきょく}）。'})
fix('s.varvtal.1',
    examples=[{'sv': 'Tvättmaskinen snurrar med ett högt varvtal.', 'ja': '{洗濯機|せんたくき}は{高|たか}い{回転数|かいてんすう}で{回|まわ}ります。'},
              {'sv': 'Ju fortare hjulet snurrar, desto högre är varvtalet.', 'ja': '{車輪|しゃりん}が{速|はや}く{回|まわ}るほど、{回転数|かいてんすう}は{高|たか}くなります。'}],
    explanation={'sv': 'Varvtalet anges ofta i varv per minut. En tvättmaskin kan snurra med 1 400 varv per minut när den tar bort vatten ur kläderna, och en motor i en bil går på kanske 2 000 varv per minut när man kör lugnt. I bilen finns en mätare som visar varvtalet.',
                 'ja': '{回転数|かいてんすう}は「varv per minut（{毎分|まいふん}{回転数|かいてんすう}）」で{表|あらわ}すことが{多|おお}いです。{洗濯機|せんたくき}は{服|ふく}から{水|みず}を{抜|ぬ}くときに{毎分|まいふん}1400{回転|かいてん}で{回|まわ}ることがあり、{車|くるま}のエンジンはふつうに{走|はし}っているとき{毎分|まいふん}2000{回転|かいてん}ぐらいです。{車|くるま}には{回転数|かいてんすう}を{示|しめ}すメーターがあります。'})
fix('s.hävstång.1', explanation={
    'sv': 'En hävstång vilar på en stödpunkt. Om du trycker långt från stödpunkten räcker det med en liten kraft för att lyfta något tungt som ligger nära stödpunkten. En sax är ett exempel på två hävstänger. Bildligt kan hävstång också betyda något som ger stor effekt.',
    'ja': 'てこは{支点|してん}の{上|うえ}にのっています。{支点|してん}から{遠|とお}いところを{押|お}せば、{支点|してん}の{近|ちか}くにある{重|おも}い{物|もの}を{小|ちい}さな{力|ちから}で{持|も}ち{上|あ}げられます。はさみは{二本|にほん}のてこでできている{例|れい}です。{比喩的|ひゆてき}に、{大|おお}きな{効果|こうか}を{生|う}むものという{意味|いみ}でも{使|つか}います。'})
reading = ('Allt som snurrar', [
 'Sofia lagar cyklar. En morgon kommer en kund med ett hjul som inte snurrar fint. Hjulets rotation är ojämn, och det låter konstigt. Sofia tittar på mitten av hjulet, där rotationsaxeln går.',
 'Muttern på axeln sitter löst. Sofia tar en skiftnyckel och drar åt den. – Ju längre skiftnyckel, desto större vridmoment, säger hon. Vridmomentet är kraften gånger avståndet till axeln. Därför behöver hon inte använda så mycket kraft med en lång skiftnyckel.',
 'Sedan byter hon ett kugghjul på cykeln. Med ett stort kugghjul bak blir det lättare att cykla uppför backar, men bakhjulet snurrar färre varv för varje varv som pedalerna går runt. Varvtalet säger hur många varv något snurrar på en minut.',
 'På eftermiddagen ska Sofia laga dörren till verkstaden. Ett gångjärn har gått sönder. Hon använder ett långt rör som hävstång för att lyfta dörren lite. Röret vilar på en sten nära dörren, och Sofia trycker längst ut på röret, långt från stenen. Då räcker det med en liten kraft.',
 'Handtaget på en dörr sitter också långt från gångjärnen. Om man trycker nära gångjärnen, måste man använda mycket mer kraft för att öppna dörren. Det är samma regel som för skiftnyckeln och röret.'],
 [ch('q1', 'detail', 'Vad var fel på kundens hjul?', ['Muttern på axeln satt löst', 'Ett kugghjul saknades', 'Hjulet var för stort', 'Ett gångjärn var trasigt'],
     'Muttern på axeln sitter löst.', '{車軸|しゃじく}のナットがゆるんでいました。'),
  ch('q2', 'inference', 'Varför behöver Sofia inte så mycket kraft med en lång skiftnyckel?', ['Vridmomentet blir större', 'Muttern blir mindre', 'Varvtalet blir högre', 'Axeln blir kortare'],
     '– Ju längre skiftnyckel, desto större vridmoment, säger hon.', 'レンチが{長|なが}いほどトルクが{大|おお}きくなるので、{小|ちい}さな{力|ちから}で{締|し}められます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Hjulet snurrar 60 … på en minut.”', ['varv', 'muttrar', 'gångjärn', 'kugghjul'],
     'Varvtalet säger hur många varv något snurrar på en minut.', '「varv」は「{一回転|いっかいてん}、{一周|いっしゅう}」という{意味|いみ}です。'),
  tf('q4', 'detail', 'Sofia trycker nära stenen när hon lyfter dörren.', False,
     'Röret vilar på en sten nära dörren, och Sofia trycker längst ut på röret, långt från stenen.', 'ソフィアは{石|いし}から{遠|とお}い、{管|くだ}のいちばん{端|はし}を{押|お}します。'),
  tf('q5', 'inference', 'Det är svårare att öppna en dörr om man trycker nära gångjärnen.', True,
     'Om man trycker nära gångjärnen, måste man använda mycket mer kraft för att öppna dörren.', '{蝶番|ちょうつがい}の{近|ちか}くを{押|お}すと、ずっと{大|おお}きな{力|ちから}が{必要|ひつよう}です。')])
conv = ('Ni pratar om verktyg och om saker som snurrar.',
 ['Har du lagat en cykel eller något annat med en skiftnyckel?', 'Vilka saker hemma har kugghjul eller gångjärn?',
  'Har du använt något som hävstång, till exempel en sked för att öppna ett lock?', 'Vad är svårast att laga själv: en cykel, en dörr eller en maskin?'])
facts = [
 {'text': 'Vridmoment = kraft · avståndet till rotationsaxeln. Enheten är newtonmeter (Nm).', 'source': 'Nationalencyklopedin, uppslaget ”vridmoment”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 ('Med ett större kugghjul bak (lägre utväxling) blir det lättare att trampa, men bakhjulet snurrar färre varv per pedalvarv.', 'Nationalencyklopedin, uppslaget ”utväxling”', 'aldrig'),
 {'text': 'Tvättmaskiner centrifugerar ofta med 1 000–1 600 varv per minut; högsta varvtalet står på energimärkningen.', 'source': 'EU:s energimärkning för tvättmaskiner (förordning (EU) 2019/2014)', 'checked': '2026-12-02', 'recheck': 'årligen'},
]
gk(164, 'vridmoment-och-havstanger', 'Vridmoment och hävstänger', 'トルクとてこ',
   'Lär dig hur vridmoment och hävstänger fungerar, och varför man behöver mindre kraft när man trycker långt från axeln.',
   'トルクとてこのしくみ、そして{軸|じく}から{遠|とお}いところを{押|お}すと{小|ちい}さな{力|ちから}ですむ{理由|りゆう}を{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'mekanik'], factSources=facts)
