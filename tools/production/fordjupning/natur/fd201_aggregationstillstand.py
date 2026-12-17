import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sublimera.1', examples=[{'sv': 'Fast koldioxid sublimerar och blir till gas.', 'ja': '{固体|こたい}の{二酸化炭素|にさんかたんそ}は{昇華|しょうか}して{気体|きたい}になります。'},
 {'sv': 'En kall och torr dag kan snön sublimera utan att smälta.', 'ja': '{寒|さむ}くて{乾燥|かんそう}した{日|ひ}には、{雪|ゆき}は{溶|と}けずに{昇華|しょうか}することがあります。'}],
    explanation={'sv': 'När ett ämne sublimerar hoppar det över den flytande formen. Fast koldioxid sublimerar vid rumstemperatur. Även snö och is kan sublimera långsamt en kall och torr dag, och därför kan snön bli mindre fast det inte är varmt.',
 'ja': '「sublimera」は、{物質|ぶっしつ}が{液体|えきたい}の{段階|だんかい}を{飛|と}ばして{気体|きたい}になることです。{固体|こたい}の{二酸化炭素|にさんかたんそ}は{室温|しつおん}で{昇華|しょうか}します。{寒|さむ}くて{乾燥|かんそう}した{日|ひ}には、{雪|ゆき}や{氷|こおり}もゆっくり{昇華|しょうか}するので、{暖|あたた}かくなくても{雪|ゆき}が{減|へ}ることがあります。'})
reading = ('Fast, flytande och gas', [
 'Alla ämnen består av mycket små partiklar som hela tiden rör sig. Den rörelsen kallas värmerörelse. Ju varmare ett ämne är, desto snabbare rör sig partiklarna. Temperaturen är alltså ett mått på hur snabb värmerörelsen är.',
 'Om två saker med olika temperatur rör vid varandra, går värme från den varmare till den kallare. Det fortsätter tills båda har samma temperatur. Då säger man att de är i termisk jämvikt. Ju större temperaturskillnaden är, desto snabbare går värmen över.',
 'Ett ämne kan vara fast, flytande eller gas. Det kallas ämnets aggregationstillstånd. När vatten fryser blir det fast, eftersom partiklarna rör sig så långsamt att de håller ihop i kristaller. När man värmer isen börjar partiklarna röra sig mer, och isen smälter. Värmer man ännu mer kokar vattnet och blir ånga.',
 'Vissa ämnen hoppar över den flytande formen. De sublimerar och går direkt från fast form till gas. Torris, alltså fast koldioxid, sublimerar redan vid rumstemperatur. Det kan också gå åt andra hållet: en kall natt kan vattenånga i luften bli till is direkt. Då ser man rimfrost på gräset på morgonen.',
 'Olika ämnen behöver olika mycket energi för att bli varmare. Det kallas värmekapacitet. Energi mäts i joule, och för att värma en liter vatten en grad behövs ungefär 4 200 joule. Vatten har alltså hög värmekapacitet. Därför är havet fortfarande varmt i september, när luften redan har blivit kall. Även ett element i ett hus använder samma idé: en termostat känner av temperaturen i rummet och släpper in mer varmt vatten när det behövs.'],
 [ch('q1', 'detail', 'Vad är temperaturen ett mått på, enligt texten?', ['Hur snabb värmerörelsen är', 'Hur mycket ett ämne väger', 'Hur mycket energi ett ämne har fått', 'Hur stort ett ämne är'],
     'Temperaturen är alltså ett mått på hur snabb värmerörelsen är.', '{温度|おんど}は、{熱運動|ねつうんどう}の{速|はや}さを{表|あらわ}すものです。'),
  tf('q2', 'detail', 'Vid termisk jämvikt går det fortfarande värme från den ena saken till den andra.', False,
     'Det fortsätter tills båda har samma temperatur.', '{両方|りょうほう}が{同|おな}じ{温度|おんど}になると、{熱|ねつ}はもう{移|うつ}りません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Torris … och blir till gas.”', ['sublimerar', 'fryser', 'smälter', 'kokar'],
     'Torris, alltså fast koldioxid, sublimerar redan vid rumstemperatur.', 'ドライアイスは{溶|と}けずに{直接|ちょくせつ}{気体|きたい}になります。これを「sublimera（{昇華|しょうか}する）」と{言|い}います。'),
  ch('q4', 'inference', 'Varför är havet varmt i september?', ['Vatten har hög värmekapacitet', 'Det blir rimfrost på natten', 'Havet sublimerar', 'Luften är varmare än vattnet'],
     'Därför är havet fortfarande varmt i september, när luften redan har blivit kall.', '{水|みず}は{熱容量|ねつようりょう}が{大|おお}きいので、{熱|ねつ}を{長|なが}く{保|たも}ちます。'),
  tf('q5', 'inference', 'Rimfrost bildas utan att vattnet först blir flytande.', True,
     'Det kan också gå åt andra hållet: en kall natt kan vattenånga i luften bli till is direkt.', '{霜|しも}は、{空気中|くうきちゅう}の{水蒸気|すいじょうき}が{水|みず}にならずに{直接|ちょくせつ}{氷|こおり}になってできます。')])
conv = ('Ni pratar om värme, kyla och vatten i olika former.',
 ['Vilken temperatur har du på termostaten hemma på vintern?', 'Har du sett torris? Var?',
  'Var i världen har du upplevt stor temperaturskillnad mellan dag och natt?', 'Varför tror du att havet ofta är varmare än luften på hösten?'])
fd(201, 'aggregationstillstand', 'Aggregationstillstånd', '{物質|ぶっしつ}の{状態|じょうたい}',
   'Lär dig förklara hur partiklarnas rörelse hänger ihop med temperatur, hur ämnen går mellan fast, flytande och gas och varför vatten håller värmen länge.',
   '{粒子|りゅうし}の{動|うご}きと{温度|おんど}の{関係|かんけい}、{物質|ぶっしつ}が{固体|こたい}・{液体|えきたい}・{気体|きたい}の{間|あいだ}でどう{変|か}わるか、そして{水|みず}が{熱|ねつ}を{長|なが}く{保|たも}つ{理由|りゆう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'värme'])
