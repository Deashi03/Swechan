import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.termodynamik.1', explanation={'sv': 'Ordet termodynamik betyder ungefär läran om värme och kraft. Termodynamiken växte fram på 1800-talet, när man ville bygga bättre ångmaskiner. I dag används den för att förstå allt från kylskåp och bilmotorer till vädret och stjärnorna.',
 'ja': '「termodynamik」は、だいたい「{熱|ねつ}と{力|ちから}の{学問|がくもん}」という{意味|いみ}です。{熱力学|ねつりきがく}は、よりよい{蒸気機関|じょうききかん}を{作|つく}ろうとした1800{年代|ねんだい}に{発展|はってん}しました。{今|いま}では{冷蔵庫|れいぞうこ}や{車|くるま}のエンジンから、{天気|てんき}や{星|ほし}まで、さまざまなことを{理解|りかい}するのに{使|つか}われています。'})
fix('s.irreversibel.1', examples=[
 {'sv': 'Att ett ägg går sönder är en irreversibel process.', 'ja': '{卵|たまご}が{割|わ}れるのは{不可逆|ふかぎゃく}な{変化|へんか}です。'},
 {'sv': 'Läkaren sa att skadan tyvärr var irreversibel.', 'ja': '{医者|いしゃ}は、{残念|ざんねん}ながらそのけがは{元|もと}に{戻|もど}らないと{言|い}いました。'}])
reading = ('Energi, ordning och oordning', [
 'Termodynamik är den del av fysiken som handlar om värme, energi och arbete. Den växte fram när man ville bygga bättre ångmaskiner, men i dag använder man den för att förstå allt från kylskåp till stjärnor. Termodynamiken bygger på fyra lagar, som kallas huvudsatser.',
 'Den första huvudsatsen kallas också energiprincipen. Den säger att energi aldrig kan skapas eller försvinna, bara gå över från en form till en annan. Tänk dig ett slutet system, till exempel en kastrull med lock på spisen. Inget vatten kommer in eller går ut, men värme går in från spisen. Då ökar vattnets inre energi, och vattnet blir varmare.',
 'Energiprincipen förklarar också varför ingen har lyckats bygga en evighetsmaskin. En sådan maskin skulle gå för alltid utan att få energi utifrån. Men varje riktig maskin förlorar lite energi som värme, och till slut stannar den.',
 'Den andra huvudsatsen handlar om entropi, ett mått på hur stor oordning det är i ett system. Släpp en droppe bläck i ett glas vatten. Först är bläcket samlat på ett ställe, men snart har det spridit sig i hela glaset. Entropin har ökat. Man kan vänta hur länge som helst, men bläcket samlas aldrig i en droppe igen av sig självt.',
 'En sådan process kallas irreversibel: den går bara åt ett håll. Ett ägg som går sönder blir inte helt igen, och varmt kaffe som står på bordet blir kallt men aldrig varmt igen av sig självt. Därför säger man ibland att entropin visar åt vilket håll tiden går.'],
 [ch('q1', 'detail', 'Vad säger energiprincipen?', ['Att energi aldrig kan skapas eller försvinna', 'Att värme alltid försvinner', 'Att entropin alltid minskar', 'Att en maskin kan gå för alltid'],
     'Den säger att energi aldrig kan skapas eller försvinna, bara gå över från en form till en annan.', 'エネルギーは{生|う}まれることも{消|き}えることもなく、{別|べつ}の{形|かたち}に{変|か}わるだけだと{言|い}っています。'),
  tf('q2', 'detail', 'I en kastrull med lock kommer vatten in och går ut.', False,
     'Inget vatten kommer in eller går ut, men värme går in från spisen.', 'ふたをした{鍋|なべ}では{水|みず}は{出入|でい}りしませんが、{熱|ねつ}はコンロから{入|はい}ってきます。'),
  ch('q3', 'inference', 'Varför stannar en riktig maskin till slut?', ['Den förlorar lite energi som värme', 'Den får för mycket energi', 'Entropin i maskinen minskar', 'Den blir ett slutet system'],
     'Men varje riktig maskin förlorar lite energi som värme, och till slut stannar den.', '{本物|ほんもの}の{機械|きかい}は{少|すこ}しずつエネルギーを{熱|ねつ}として{失|うしな}うので、いつか{止|と}まります。'),
  ch('q4', 'usage', 'Vilken process är irreversibel?', ['Ett ägg går sönder', 'En dörr öppnas och stängs', 'En lampa tänds och släcks', 'En bok läggs på bordet och tas bort'],
     'Ett ägg som går sönder blir inte helt igen, och varmt kaffe som står på bordet blir kallt men aldrig varmt igen av sig självt.', '{割|わ}れた{卵|たまご}は{元|もと}に{戻|もど}らないので、{不可逆|ふかぎゃく}な{変化|へんか}です。'),
  tf('q5', 'inference', 'Om man väntar länge samlas bläcket i en droppe igen.', False,
     'Man kan vänta hur länge som helst, men bläcket samlas aldrig i en droppe igen av sig självt.', 'どれだけ{待|ま}っても、インクが{自然|しぜん}に{一滴|いってき}に{戻|もど}ることはありません。')])
conv = ('Ni pratar om energi, värme och oordning i vardagen.',
 ['Vilka saker hemma gör om el till värme?', 'Varför tror du att människor har försökt bygga en evighetsmaskin?',
  'Ge ett exempel på något i vardagen som inte går att göra ogjort.', 'Blir det oordning hemma hos dig av sig självt? Hur gör du för att få ordning?'])
fd(283, 'termodynamikens-huvudsatser', 'Termodynamikens huvudsatser', '{熱力学|ねつりきがく}の{法則|ほうそく}',
   'Lär dig förklara vad termodynamikens huvudsatser säger om energi och entropi, och varför vissa processer bara kan gå åt ett håll.',
   '{熱力学|ねつりきがく}の{法則|ほうそく}がエネルギーとエントロピーについて{何|なに}を{言|い}っているか、そしてなぜある{変化|へんか}は{一方向|いちほうこう}にしか{進|すす}まないのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'termodynamik'])
