import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.arbetsträning.1', explanation={
    'sv': 'Arbetsträning är vanligt i Sverige för den som har varit sjukskriven länge, till exempel på grund av stress eller efter en skada. Man arbetar några timmar om dagen och ökar sedan långsamt. Ofta planerar man arbetsträningen tillsammans med chefen, läkaren och Försäkringskassan.',
    'ja': '「arbetsträning」は、ストレスやけがなどで{長|なが}く{病気休暇|びょうききゅうか}を{取|と}った{人|ひと}のために、スウェーデンでよく{行|おこな}われています。1{日|にち}{数時間|すうじかん}{働|はたら}くことから{始|はじ}め、ゆっくり{時間|じかん}を{増|ふ}やしていきます。{上司|じょうし}・{医師|いし}・{社会保険庁|しゃかいほけんちょう}と{一緒|いっしょ}に{計画|けいかく}することがよくあります。'})
reading = ('Lars blir frisk igen', [
 'För två år sedan blev Lars sjukskriven för stress. Han hade jobbat för mycket i många år, och till slut orkade han inte mer. Han sov dåligt och kunde inte läsa en bok. Det tog ett halvår innan han repade sig.',
 'Varje morgon följde han sin son Nils på skolvägen. Promenaden genom den lilla skogen blev viktig för honom. Sakta men säkert började han må bättre, och efter några månader kunde han säga att han var på bättringsvägen.',
 'Efter sex månader började Lars med arbetsträning. Först jobbade han två timmar om dagen, sedan fyra. Ibland gick det dåligt och han fick vila en vecka. Men varje gång bestämde han sig för att ta nya tag.',
 'En dag i maj började han se ljuset i tunneln. Han kunde jobba hela dagar igen och hade fortfarande kraft kvar på kvällen. Det tog nästan ett år innan han kom på fötter igen.',
 'I dag säger Lars att han gick stärkt ur krisen. – Jag vet nu vad som är viktigt i livet. Det är en erfarenhet som man kan bära med sig hela livet, säger han.',
 ], [
  ch('q1', 'detail', 'Hur länge tog det innan Lars repade sig?', ['Ett halvår', 'En vecka', 'En månad', 'Tre år'],
     'Det tog ett halvår innan han repade sig.', '{立|た}ち{直|なお}るまでに{半年|はんとし}かかりました。'),
  tf('q2', 'detail', 'Lars följde sin son till skolan på morgonen.', True,
     'Varje morgon följde han sin son Nils på skolvägen.', '{毎朝|まいあさ}、{息子|むすこ}のニルスを{学校|がっこう}まで{送|おく}りました。'),
  ch('q3', 'usage', 'Vad är arbetsträning enligt texten?', ['Att börja jobba några timmar om dagen och öka långsamt', 'Att träna på ett gym med kollegor', 'Att gå en kurs för att få ett nytt jobb', 'Att jobba extra mycket'],
     'Först jobbade han två timmar om dagen, sedan fyra.', '{最初|さいしょ}は1{日|にち}2{時間|じかん}、それから4{時間|じかん}と、{少|すこ}しずつ{働|はたら}く{時間|じかん}を{増|ふ}やしました。'),
  tf('q4', 'inference', 'Det gick hela tiden bara bättre för Lars.', False,
     'Ibland gick det dåligt och han fick vila en vecka.', 'ときどきうまくいかず、{休|やす}まなければなりませんでした。'),
  ch('q5', 'inference', 'Vad har Lars lärt sig av krisen?', ['Vad som är viktigt i livet', 'Att han ska byta jobb', 'Att han aldrig ska vila', 'Att han inte tycker om skogen'],
     '– Jag vet nu vad som är viktigt i livet.', '{人生|じんせい}で{何|なに}が{大切|たいせつ}かがわかりました。'),
 ])
conv = ('Ni pratar om att återhämta sig efter en svår tid.',
 ['Vad hjälper dig när du har haft en svår tid?', 'Har du gått stärkt ur något svårt? Vad?', 'Vad tycker du om arbetsträning efter en sjukskrivning?', 'Hur pratar man om stress och sjukskrivning i Japan?'])
v3(219, 'aterhamta-sig-efter-bakslag', 'Återhämta sig efter bakslag', '{挫折|ざせつ}から{立|た}ち{直|なお}る',
   'Lär dig berätta hur man blir frisk och stark igen efter en svår tid, steg för steg, och hur man kommer tillbaka till jobbet efter en sjukskrivning.',
   'つらい{時期|じき}の{後|あと}で、{一歩|いっぽ}ずつまた{元気|げんき}で{強|つよ}くなる{様子|ようす}や、{病気休暇|びょうききゅうか}の{後|あと}にどう{職場|しょくば}に{戻|もど}るかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'stress', 'arbete'])
