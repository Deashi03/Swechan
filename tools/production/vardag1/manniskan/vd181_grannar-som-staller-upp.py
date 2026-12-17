import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.rycka-in.2', examples=[
    {'sv': 'Han ryckte in när han var 18 år.', 'ja': '{彼|かれ}は18{歳|さい}のときに{入隊|にゅうたい}しました。'}])
reading = ('Grannarna ställer upp', [
 'Ingrid är åttio år och bor ensam med sin katt, på samma gata som Jonas och hans sambo Maria. En dag i mars faller hon på isen och skadar foten. Hon måste ligga på sjukhuset i en vecka.',
 'Ingrid vänder sig till Jonas från sjukhuset. – Kan du vara kattvakt medan jag är borta? frågar hon. Jonas säger ja direkt. Varje morgon går han dit och ger katten mat.',
 'När Ingrid kommer hem kan hon inte gå till affären. Jonas och Maria handlar åt henne två gånger i veckan. Om Jonas måste resa i jobbet är det Maria som rycker in och gör det själv.',
 'Ingrid är ofta ledsen. Hon är rädd att foten aldrig ska bli bra. Maria försöker muntra upp henne med kaffe och prat. En dag tar hon med sig blommor från sin trädgård, och de piggar upp Ingrid mycket.',
 'Inför den första promenaden ute ger Jonas henne en pepptalk: – Du klarar det. Vi går bara till hörnet och tillbaka. Efteråt står de vid grinden, och Maria håller om henne. – Krya på dig nu! – Tack för allt, säger Ingrid. Ni har gett mig mer än en hjälpande hand.'],
 [ch('q1', 'detail', 'Varför måste Ingrid ligga på sjukhuset?', ['Hon har skadat foten', 'Hon har feber', 'Hon har ont i örat', 'Hon har ont i magen'],
     'En dag i mars faller hon på isen och skadar foten.', 'イングリッドは{氷|こおり}の{上|うえ}で{転|ころ}んで{足|あし}をけがしました。'),
  ch('q2', 'usage', 'Vad gör Jonas som kattvakt?', ['Han ger katten mat varje morgon', 'Han tar katten till sjukhuset', 'Han köper en ny katt', 'Han tar med sig katten hem'],
     'Varje morgon går han dit och ger katten mat.', 'ヨナスは{毎朝|まいあさ}イングリッドの{家|いえ}に{行|い}って、{猫|ねこ}にえさをあげます。'),
  tf('q3', 'detail', 'Maria handlar åt Ingrid när Jonas är bortrest.', True,
     'Om Jonas måste resa i jobbet är det Maria som rycker in och gör det själv.', 'ヨナスが{出張|しゅっちょう}のときは、マリアが{代|か}わりに{買|か}い{物|もの}をします。'),
  tf('q4', 'inference', 'Ingrid är glad och lugn hela tiden efter sjukhuset.', False,
     'Ingrid är ofta ledsen.', 'イングリッドはよく{悲|かな}しい{気持|きも}ちになります。'),
  ch('q5', 'inference', 'Varför ger Jonas Ingrid en pepptalk?', ['För att hon ska våga gå ut', 'För att hon ska köpa en katt', 'För att hon ska flytta', 'För att hon ska ringa läkaren'],
     '– Du klarar det. Vi går bara till hörnet och tillbaka.', '{初|はじ}めての{散歩|さんぽ}に{出|で}る{勇気|ゆうき}が{出|で}るように、ヨナスは{励|はげ}ましています。')])
conv = ('Ni pratar om att hjälpa en granne eller vän.',
 ['Hur kan man hjälpa en granne som är sjuk?', 'Vem vänder du dig till när du behöver hjälp?',
  'Vad piggar upp dig när du är ledsen?', 'Har du varit kattvakt eller hundvakt någon gång? Hur var det?'])
vd(181, 'grannar-som-staller-upp', 'Grannar som ställer upp', '{助|たす}け{合|あ}うご{近所|きんじょ}さん',
   'Lär dig erbjuda och be om hjälp i vardagen, och säga något snällt till den som är sjuk eller ledsen.',
   '{日常|にちじょう}の{中|なか}で{手助|てだす}けを{申|もう}し{出|で}たり{頼|たの}んだりし、{病気|びょうき}の{人|ひと}や{落|お}ち{込|こ}んでいる{人|ひと}に{優|やさ}しい{言葉|ことば}をかけられるようになります。',
   'B1', reading, conv, tags=['relationer', 'hjälp', 'grannar'])
