import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.skrubbsår.1', defSv='Ett sår där lite av huden har gått bort, till exempel när man ramlar.')
fix('s.förband.1', defSv='Det man lägger på och runt ett sår för att skydda det.')
fix('s.tryckförband.1', defSv='Ett förband som trycker hårt mot ett sår för att stoppa en stor blödning.',
    examples=[
    {'sv': 'Han lade ett tryckförband på armen.', 'ja': '{彼|かれ}は{腕|うで}に{圧迫包帯|あっぱくほうたい}を{巻|ま}きました。'},
    {'sv': 'Hon satte tryckförbandet hårt runt benet.', 'ja': '{彼女|かのじょ}は{脚|あし}に{圧迫包帯|あっぱくほうたい}をきつく{巻|ま}きました。'}],
    explanation={
    'sv': 'Ett tryckförband används när ett sår blöder mycket. Man lägger en kompress eller något rent tyg på såret och sätter sedan ett band hårt runt, så att det trycker. Trycket gör att det blöder mindre. Om det blöder igenom lägger man ett nytt förband ovanpå, utan att ta bort det första, och ringer 112.',
    'ja': '「tryckförband」は、{傷|きず}からたくさん{出血|しゅっけつ}しているときに{使|つか}います。{傷|きず}にガーゼかきれいな{布|ぬの}を{当|あ}て、その{上|うえ}から{包帯|ほうたい}をきつく{巻|ま}いて{圧迫|あっぱく}します。{圧迫|あっぱく}すると{出血|しゅっけつ}が{少|すく}なくなります。{血|ち}がにじんできたら、{最初|さいしょ}の{包帯|ほうたい}は{外|はず}さずにその{上|うえ}から{新|あたら}しく{巻|ま}き、112に{電話|でんわ}します。'})
reading = ('En lördag med många sår', [
 'En lördag i maj cyklar Leo på gatan och ramlar. Han får ett stort skrubbsår på knät, och byxorna blir blodiga. Han gråter, och Aiko springer ut till honom.',
 'Inne i badrummet rengör hon såret med vatten och lite sårtvätt. Det gör ont, men Leo är modig. Sedan lägger hon en kompress på såret och ett förband runt knät.',
 'På eftermiddagen skär sig Erik med en kniv när han lagar mat. Han får ett djupt skärsår i fingret, och det blöder mycket. Aiko trycker hårt med en ren handduk för att stoppa blödningen, men det hjälper inte. Då gör hon ett tryckförband. Det lärde hon sig på en kurs på jobbet.',
 'Efter en stund slutar det att blöda. – Det är bäst att en läkare tittar på fingret, säger Aiko. Erik ringer 1177, och en sjuksköterska säger att han ska komma in samma dag.',
 'På kvällen får Mia näsblod när hon tittar på tv. – Luta huvudet framåt, säger Erik och ger henne papper. Aiko skrattar trött. – Vilken dag! I morgon måste vi köpa fler kompresser.'],
 [ch('q1', 'detail', 'Var får Leo sitt skrubbsår?', ['På knät', 'På armen', 'I ansiktet', 'På handen'],
     'Han får ett stort skrubbsår på knät, och byxorna blir blodiga.', 'レオは{膝|ひざ}に{大|おお}きなすり{傷|きず}を{作|つく}ります。'),
  ch('q2', 'usage', 'Vad gör Aiko först med Leos sår?', ['Hon rengör det med vatten och sårtvätt', 'Hon sätter ett tryckförband', 'Hon ringer 112', 'Hon lägger is på det'],
     'Inne i badrummet rengör hon såret med vatten och lite sårtvätt.', 'アイコはまず{水|みず}と{消毒液|しょうどくえき}で{傷|きず}をきれいにします。'),
  tf('q3', 'detail', 'Handduken räcker för att stoppa blödningen i Eriks finger.', False,
     'Aiko trycker hårt med en ren handduk för att stoppa blödningen, men det hjälper inte.', 'タオルで{押|お}さえても{血|ち}は{止|と}まりませんでした。'),
  tf('q4', 'inference', 'Aiko hade lärt sig att göra ett tryckförband innan den här dagen.', True,
     'Det lärde hon sig på en kurs på jobbet.', 'アイコは{職場|しょくば}の{講習|こうしゅう}で{圧迫包帯|あっぱくほうたい}のやり{方|かた}を{習|なら}っていました。'),
  ch('q5', 'detail', 'Vad säger Erik till Mia när hon får näsblod?', ['Att hon ska luta huvudet framåt', 'Att hon ska ligga ner', 'Att hon ska luta huvudet bakåt', 'Att hon ska ringa 1177'],
     '– Luta huvudet framåt, säger Erik och ger henne papper.', 'エリックはミアに、{頭|あたま}を{前|まえ}に{傾|かたむ}けるように{言|い}います。')])
conv = ('Ni pratar om små olyckor och första hjälpen.',
 ['Vad har du hemma för att ta hand om sår?', 'Vad gör man i Japan när någon får näsblod?',
  'Har du gått en kurs i första hjälpen? Vad lärde du dig?', 'När ska man ringa 112, och när räcker det att ringa 1177?'])
vd(193, 'ta-hand-om-sar-hemma', 'Ta hand om sår hemma', '{家|いえ}でできる{傷|きず}の{手当|てあ}て',
   'Lär dig berätta om små olyckor och förklara hur man tar hand om ett sår som blöder.',
   'ちょっとしたけがについて{話|はな}し、{血|ち}が{出|で}ている{傷|きず}の{手当|てあ}ての{仕方|しかた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hälsa', 'första hjälpen', 'familj'])
