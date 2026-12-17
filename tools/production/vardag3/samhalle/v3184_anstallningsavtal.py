import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.anställningsavtal.1', defSv='Ett avtal mellan arbetsgivaren och den anställda om jobbet, till exempel om lön och hur många timmar man ska arbeta.',
    explanation={'sv': 'Ett anställningsavtal kan vara muntligt, men arbetsgivaren måste ge den anställda skriftlig information om de viktigaste villkoren inom en vecka. Där ska det stå till exempel vilken sorts anställning det är, lönen, hur mycket man ska arbeta och om det finns ett kollektivavtal.',
                 'ja': '{雇用契約|こようけいやく}は{口頭|こうとう}でもかまいませんが、{雇用主|こようぬし}は{重要|じゅうよう}な{条件|じょうけん}についての{書面|しょめん}の{情報|じょうほう}を1{週間|しゅうかん}{以内|いない}に{従業員|じゅうぎょういん}に{渡|わた}さなければなりません。そこには、{雇用|こよう}の{種類|しゅるい}、{給料|きゅうりょう}、{勤務時間|きんむじかん}、{労働協約|ろうどうきょうやく}があるかどうかなどが{書|か}かれていなければなりません。'})
reading = ('Avtalet', [
 'Lisa har fått jobbet i Malmö. Innan hon börjar ska hon och företaget skriva ett anställningsavtal. Där står vad arbetsgivaren och arbetstagaren har avtalat om.',
 'Avtalet behöver inte vara skriftligt. Ett muntligt avtal är också bindande. Men det är svårt att visa vad man har sagt, och enligt lagen ska arbetsgivaren ge den anställda skriftlig information om de viktigaste villkoren senast sju dagar efter att anställningen har börjat.',
 'I Lisas avtal står hennes befattning, lön och hur många timmar hon ska arbeta i veckan. Där står också anställningsformen: en provanställning på sex månader. Hennes tillträdesdag är den första maj, och arbetsort är Malmö. Två dagar i veckan får hon jobba hemifrån.',
 'Företaget har kollektivavtal. Det betyder att en fackförening och arbetsgivarna har kommit överens om till exempel lön, semester och försäkringar. Lisa funderar på att bli medlem i facket.',
 'Avtalet har ingen konkurrensklausul, men Lisa måste skriva under ett sekretessavtal om företagets kunder. Hon läser allt noga och frågar om det hon inte förstår. Sedan skriver hon under. Avtalet finns i två exemplar: ett till Lisa och ett till företaget. Med en fast lön hoppas hon kunna få ett lån till en egen lägenhet.'],
 [ch('q1', 'detail', 'Är ett muntligt anställningsavtal bindande?', ['Ja, men det är svårt att visa vad man har sagt.', 'Nej, aldrig.', 'Bara om det finns en fackförening.', 'Bara för den som jobbar hemifrån.'],
     'Ett muntligt avtal är också bindande.', '{口頭|こうとう}の{契約|けいやく}も{有効|ゆうこう}ですが、{何|なに}を{言|い}ったかを{証明|しょうめい}するのは{難|むずか}しいです。'),
  ch('q2', 'detail', 'När är Lisas tillträdesdag?', ['Den första maj', 'Om sju dagar', 'Om sex månader', 'Den första mars'],
     'Hennes tillträdesdag är den första maj, och arbetsort är Malmö.', 'リサの{勤務開始日|きんむかいしび}は5{月|がつ}1{日|にち}です。'),
  ch('q3', 'usage', 'Vad betyder det att avtalet finns i två exemplar?', ['Det finns två likadana avtal, ett till var.', 'Det finns två olika avtal.', 'Avtalet gäller i två år.', 'Två personer har skrivit avtalet.'],
     'Avtalet finns i två exemplar: ett till Lisa och ett till företaget.', '{同|おな}じ{契約書|けいやくしょ}が2{通|つう}あり、{双方|そうほう}が1{通|つう}ずつ{持|も}ちます。'),
  tf('q4', 'detail', 'Lisa måste skriva under en konkurrensklausul.', False,
     'Avtalet har ingen konkurrensklausul, men Lisa måste skriva under ett sekretessavtal om företagets kunder.', '{競業避止条項|きょうぎょうひしじょうこう}はありませんが、{秘密保持契約|ひみつほじけいやく}に{署名|しょめい}しなければなりません。'),
  tf('q5', 'inference', 'I ett kollektivavtal kan det stå något om lön.', True,
     'Det betyder att en fackförening och arbetsgivarna har kommit överens om till exempel lön, semester och försäkringar.', '{労働協約|ろうどうきょうやく}には{給料|きゅうりょう}についても{書|か}かれています。')])
conv = ('Ni pratar om vad som ska stå i ett anställningsavtal.',
 ['Vad är det viktigaste att läsa i ett anställningsavtal?', 'Har du någon gång skrivit under ett avtal som du inte förstod helt?',
  'Är det vanligt med kollektivavtal och fackföreningar i ditt land?', 'Vill du hellre jobba hemifrån eller på en arbetsplats?'])
v3(184, 'anstallningsavtal', 'Anställningsavtal', '{雇用契約|こようけいやく}',
   'Lär dig vad som står i ett anställningsavtal, som villkor, tillträdesdag och kollektivavtal, och vad man ska tänka på innan man skriver under.',
   '{条件|じょうけん}、{勤務開始日|きんむかいしび}、{労働協約|ろうどうきょうやく}など、{雇用契約書|こようけいやくしょ}に{書|か}かれていることと、{署名|しょめい}する{前|まえ}に{気|き}をつけることを{学|まな}びます。',
   'B2', reading, conv, tags=['vardag', 'arbete', 'avtal'],
   factSources=[{'text': 'Arbetsgivaren ska ge den anställda skriftlig information om de viktigaste villkoren, till exempel arbetsplats, befattning, tillträdesdag, anställningsform, lön och arbetstid, senast sju dagar efter att anställningen har börjat.', 'source': 'Lagen (1982:80) om anställningsskydd 6 c §, i lydelse från 30 juni 2022', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Ett muntligt avtal är lika bindande som ett skriftligt.', 'source': 'Lagen (1915:218) om avtal och andra rättshandlingar på förmögenhetsrättens område (avtalslagen)', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'En orimlig konkurrensklausul kan jämkas eller lämnas utan avseende av domstol.', 'source': 'Avtalslagen 36 och 38 §§', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Kollektivavtal sluts mellan fackförbund och arbetsgivare eller arbetsgivarorganisationer, och det är frivilligt att vara medlem i facket.', 'source': 'Medlingsinstitutet, mi.se', 'checked': '2026-12-02', 'recheck': 'årligen'}])
