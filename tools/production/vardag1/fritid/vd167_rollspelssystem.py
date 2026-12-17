import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.magiker.1', defSv='En person i sagor och spel som kan göra saker som är omöjliga i verkligheten, till exempel göra eld bara med ord.',
    defJa='おとぎ{話|ばなし}やゲームで、{現実|げんじつ}には{不可能|ふかのう}なこと、たとえば{言葉|ことば}だけで{火|ひ}を{出|だ}すようなことができる{人|ひと}。{魔法|まほう}を{使|つか}う{人|ひと}。')
fix('s.trollformel.1', defSv='Ord som en magiker säger för att få något omöjligt att hända.',
    defJa='{魔法使|まほうつか}いが、ありえないことを{起|お}こすために{唱|とな}える{言葉|ことば}。')
reading = ('Från bordet till datorn', [
 'I ett rollspel spelar man en figur i en berättelse. Först väljer man vilken sorts figur man vill vara. En kan vara stark och slåss med vapen. En annan är en magiker, som är svagare men kan göra eld och andra omöjliga saker med trollformler.',
 'När spelfiguren klarar uppdrag får den erfarenhetspoäng. En figur som har fått ett visst antal poäng går upp i nivå. Då blir den starkare. Ofta får man också välja vilka egenskaper och färdigheter som ska bli bättre.',
 'Utrustningen är också viktig. Man hittar eller köper vapen och andra saker, och med bättre utrustning klarar man svårare fiender. Livmätaren visar hur mycket liv man har kvar. Är den nästan tom dricker man en trolldryck.',
 'Det här systemet är äldre än datorspelen. Det kommer från bordsrollspelen, där man sitter runt ett bord och en spelledare berättar vad som händer. Det första stora svenska bordsrollspelet hette Drakar och Demoner och kom 1982.',
 'Kenji spelar både och. – På datorn räknar spelet åt mig, säger han. Men vid bordet kan man göra vad som helst, bara spelledaren säger ja. Och den erfarenhet jag har från bordet hjälper mig framför datorn.'],
 [ch('q1', 'detail', 'Vad får spelfiguren när den klarar uppdrag?', ['Erfarenhetspoäng', 'En trolldryck', 'En ny spelledare', 'En livmätare'],
     'När spelfiguren klarar uppdrag får den erfarenhetspoäng.', 'キャラクターはクエストをクリアすると{経験値|けいけんち}をもらいます。', correct=2),
  ch('q2', 'usage', 'Vad gör man när livmätaren är nästan tom?', ['Man dricker en trolldryck', 'Man går upp i nivå', 'Man byter vapen', 'Man läser en trollformel'],
     'Är den nästan tom dricker man en trolldryck.', 'ライフゲージは{残|のこ}りの{体力|たいりょく}を{示|しめ}します。ほとんど{空|から}になったら、ポーションを{飲|の}みます。', correct=3),
  ch('q3', 'detail', 'Vad gör spelledaren i ett bordsrollspel?', ['Berättar vad som händer', 'Räknar alla poäng på datorn', 'Spelar den starkaste figuren', 'Säljer utrustning'],
     'Det kommer från bordsrollspelen, där man sitter runt ett bord och en spelledare berättar vad som händer.', 'ゲームマスターは、{何|なに}が{起|お}こるかを{語|かた}ります。', correct=1),
  tf('q4', 'inference', 'Systemet med nivåer och poäng kom först i datorspelen.', False,
     'Det här systemet är äldre än datorspelen.', 'このしくみはコンピューターゲームより{古|ふる}く、TRPGから{来|き}ています。'),
  tf('q5', 'detail', 'En magiker är oftast starkare än andra figurer men kan inte använda trollformler.', False,
     'En annan är en magiker, som är svagare men kan göra eld och andra omöjliga saker med trollformler.', '{魔法使|まほうつか}いは{力|ちから}は{弱|よわ}いですが、{呪文|じゅもん}で{火|ひ}を{出|だ}すなど、ありえないことができます。')])
conv = ('Ni ska börja spela ett rollspel tillsammans och väljer era figurer.',
 ['Vill du hellre vara stark eller vara en magiker? Varför?', 'Vad är roligast: att gå upp i nivå eller att hitta ny utrustning?',
  'Har du spelat bordsrollspel? Hur var det?', 'Vilka japanska rollspel skulle du vilja visa för en svensk vän?'])
vd(167, 'rollspelssystem', 'Rollspelssystem', 'RPGのしくみ',
   'Du lär dig att förklara hur ett rollspel fungerar: hur en spelfigur blir starkare med erfarenhetspoäng och ny utrustning, vad man gör när livet tar slut och hur datorns rollspel hänger ihop med rollspel runt ett bord.',
   'RPGのしくみを{説明|せつめい}できるようになります。キャラクターが{経験値|けいけんち}や{新|あたら}しい{装備|そうび}で{強|つよ}くなるしくみ、{体力|たいりょく}がなくなりそうなときにすること、コンピューターのRPGとテーブルを{囲|かこ}んで{遊|あそ}ぶRPGとの{関係|かんけい}を{学|まな}びます。',
   'B1', reading, conv, tags=['spel', 'datorspel', 'fritid'],
   factSources=[{'text': 'Bordsrollspelet Drakar och Demoner gavs ut första gången 1982 av förlaget Äventyrsspel.', 'source': 'Wikipedia: Drakar och Demoner; SVT Kultur (”Rollspelsvågen”)', 'checked': '2026-11-28', 'recheck': 'aldrig'}])
