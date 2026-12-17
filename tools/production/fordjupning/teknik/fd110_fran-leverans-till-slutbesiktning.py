import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kontroll från början till slut', [
 'När en leverans kommer till bygget följer det med en följesedel. Den visar vilka varor och hur många som ska finnas. Den som tar emot leveransen räknar varorna och jämför med följesedeln. Om något saknas eller är trasigt skriver man det på följesedeln. Sedan kvitterar man, alltså skriver sitt namn för att visa att man har fått varorna.',
 'Materialet läggs sedan på ett upplag, en plats nära kranen där man har materialet tills man behöver det. Marken ska vara plan och torr. Över trä och skivor lägger man en presenning, så att de inte blir blöta när det regnar.',
 'När man bygger blir det mycket byggavfall, till exempel trä, papp, plast och metall. Allt ska sorteras i olika containrar, så att så mycket som möjligt kan användas igen eller göras om till nytt material.',
 'Under hela bygget gör hantverkarna egenkontroller. Det betyder att de själva kontrollerar sitt arbete med en lista, till exempel att alla rör är täta, och skriver under att det är rätt gjort. När allt är klart kommer slutbesiktningen. Då går en besiktningsman igenom hela huset och ser om arbetet är gjort som det står i avtalet.',
 'Besiktningsmannen skriver ett besiktningsprotokoll med alla fel som har hittats. Entreprenören måste avhjälpa felen, alltså se till att de försvinner, oftast genom att laga dem. Om slutbesiktningen blir godkänd tar kunden över huset, och då börjar garantitiden.'],
 [ch('q1', 'detail', 'Vad visar en följesedel?', ['Vilka varor och hur många som ska finnas', 'Vad varorna kostar', 'Var upplaget ligger', 'Vilka fel som har hittats'],
     'Den visar vilka varor och hur många som ska finnas.', '{納品書|のうひんしょ}には、どの{品物|しなもの}がいくつあるはずかが{書|か}かれています。'),
  tf('q2', 'detail', 'Man lägger en presenning över trä och skivor så att de inte blir blöta.', True,
     'Över trä och skivor lägger man en presenning, så att de inte blir blöta när det regnar.', '{雨|あめ}にぬれないように、{木材|もくざい}やボードの{上|うえ}にシートをかけます。'),
  ch('q3', 'usage', 'Vilket ord passar? Han skrev sitt namn för att … leveransen.', ['kvittera', 'avhjälpa', 'sortera', 'lossa'],
     'Sedan kvitterar man, alltså skriver sitt namn för att visa att man har fått varorna.', '「kvittera」は、{受|う}け{取|と}ったことを{示|しめ}すために{名前|なまえ}を{書|か}くことです。'),
  tf('q4', 'inference', 'Egenkontroller gör man först när huset är helt klart.', False,
     'Under hela bygget gör hantverkarna egenkontroller.', '{自主検査|じしゅけんさ}は{工事|こうじ}の{間|あいだ}ずっと{行|おこな}われます。'),
  ch('q5', 'inference', 'Vad händer med de fel som besiktningsmannen hittar?', ['Entreprenören måste laga dem', 'Kunden måste betala för dem', 'Huset måste rivas', 'Ingenting, kunden tar över huset ändå'],
     'Entreprenören måste avhjälpa felen, alltså se till att de försvinner, oftast genom att laga dem.', '{請負業者|うけおいぎょうしゃ}は{欠陥|けっかん}を{修補|しゅうほ}しなければなりません。たいていは{修理|しゅうり}して{直|なお}します。')])
conv = ('Ni pratar om att kontrollera arbete och varor.',
 ['Brukar du kontrollera ett paket när du får det? Vad gör du om något är fel?', 'Hur sorterar man avfall där du bor?',
  'Skulle du vilja arbeta som besiktningsman? Varför?', 'Har du kontrollerat ditt eget arbete med en lista någon gång? När?'])
fd(110, 'fran-leverans-till-slutbesiktning', 'Från leverans till slutbesiktning', '{納品|のうひん}から{竣工検査|しゅんこうけんさ}まで',
   'Lär dig förklara hur man tar emot och förvarar material på ett bygge och hur arbetet kontrolleras innan kunden tar över huset.',
   '{建設|けんせつ}{現場|げんば}で{資材|しざい}をどう{受|う}け{取|と}り{保管|ほかん}するか、そして{客|きゃく}が{家|いえ}を{引|ひ}き{取|と}る{前|まえ}に{工事|こうじ}がどう{検査|けんさ}されるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'kontroll'])
