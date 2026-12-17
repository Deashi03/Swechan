import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.accentfärg.1', examples=[{'sv': 'Hon har en röd halsduk som accentfärg.', 'ja': '{彼女|かのじょ}は{赤|あか}いマフラーを{差|さ}し{色|いろ}にしています。'},
    {'sv': 'Gult är en bra accentfärg till grått.', 'ja': '{黄色|きいろ}はグレーによく{合|あ}う{差|さ}し{色|いろ}です。'}])
reading = ('Vilka färger går ihop?', [
 'Mia och Aiko pratar om färger. Mia vill gärna ha färgglada kläder, men hon vet inte vilka färger som går ihop.',
 '”Svart och vitt ger en stark kontrast”, säger Aiko. ”Om du vill ha något lugnare kan du klä dig ton i ton, i olika nyanser av samma färg.”',
 'Aiko själv gillar dämpade färger: beige, grått och olivgrönt. Hon har ofta en marinblå kavaj och en röd halsduk som accentfärg.',
 'Mia provar en gäll grön tröja. ”Den matchar inte dina byxor”, säger Aiko. ”Prova den vinröda blusen med en krage av spets i stället.”',
 'Farmor säger att man ska välja färger efter sin hudton. ”Till dig passar senapsgult och varma färger.”',
 'Till sist gör Mia en egen färgskala: tre färger som hon tycker om och som går ihop.'],
 [ch('q1', 'detail', 'Vad ger svart och vitt enligt Aiko?', ['En stark kontrast', 'Ton i ton', 'En dämpad färgskala', 'En accentfärg'],
     '”Svart och vitt ger en stark kontrast”, säger Aiko.', 'アイコによると、{黒|くろ}と{白|しろ}は{強|つよ}いコントラストになります。'),
  ch('q2', 'usage', 'Vad betyder det att klä sig ton i ton?', ['Att ha olika nyanser av samma färg', 'Att ha svart och vitt', 'Att ha en stark färg på en liten detalj', 'Att ha många olika färger'],
     '”Om du vill ha något lugnare kan du klä dig ton i ton, i olika nyanser av samma färg.”', '「ton i ton」は、{同|おな}じ{色|いろ}のいろいろな{色合|いろあ}いでまとめる{同系色|どうけいしょく}のコーディネートのことです。'),
  tf('q3', 'detail', 'Den gröna tröjan matchar Mias byxor.', False,
     '”Den matchar inte dina byxor”, säger Aiko.', 'どぎつい{緑|みどり}のセーターはミアのズボンに{合|あ}っていないと、アイコは{言|い}います。'),
  ch('q4', 'detail', 'Vad ska man enligt farmor välja färger efter?', ['Hudtonen', 'Vädret', 'Priset', 'Modet'],
     'Farmor säger att man ska välja färger efter sin hudton.', 'おばあさんは、{肌|はだ}の{色|いろ}に{合|あ}わせて{色|いろ}を{選|えら}ぶべきだと{言|い}っています。'),
  tf('q5', 'inference', 'Mia lär sig att kombinera färger.', True,
     'Till sist gör Mia en egen färgskala: tre färger som hon tycker om och som går ihop.', 'ミアは{最後|さいご}に、{好|す}きで{互|たが}いに{合|あ}う3つの{色|いろ}を{選|えら}んで、{自分|じぶん}だけの{色|いろ}の{組|く}み{合|あ}わせを{作|つく}ります。')])
conv = ('Ni pratar om färger på kläder: vilka färger ni gillar, vad som går ihop och vad som passar er.',
 ['Vilka färger har du mest i garderoben?', 'Gillar du färgglada eller dämpade färger?', 'Vilka färger passar ihop, tycker du?', 'Finns det färger som man inte har på sig vid vissa tillfällen i Japan?'])
v4(196, 'fargmatchning', 'Färgmatchning', '{色|いろ}の{組|く}み{合|あ}わせ',
   'Lär dig välja färger som passar ihop och passar dig, och beskriva färger mer exakt än med de vanliga färgorden.',
   '{互|たが}いに{合|あ}い、{自分|じぶん}にも{似合|にあ}う{色|いろ}を{選|えら}び、{基本|きほん}の{色|いろ}の{名前|なまえ}よりも{細|こま}かく{色|いろ}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kläder', 'färger'])
