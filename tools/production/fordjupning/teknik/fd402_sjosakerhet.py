import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.frakta.1', examples=[
 {'sv': 'Lastbilarna fraktade mat till soldaterna.', 'ja': 'トラックが{兵士|へいし}たちのところへ{食料|しょくりょう}を{運|はこ}びました。'}])
reading = ('När något går fel till sjöss', [
 'Fartyg fraktar enorma mängder varor över haven. Tankfartyg har stora tankar i skrovet och transporterar olja, gas och andra vätskor. Bulkfartyg transporterar lös last utan förpackning, till exempel vete, kol eller järnmalm från norra Sverige, som hälls rakt ner i stora lastrum.',
 'Lasten måste ligga stilla. Om den flyttar sig när fartyget rullar i vågorna, kommer det mer vikt på ena sidan, och fartyget får slagsida, alltså lutar åt ena sidan. Kraftig slagsida är farlig, eftersom fartyget då kan kantra och lägga sig upp och ner. På färjor surrar besättningen därför fast lastbilarna med kedjor innan färjan lämnar hamnen.',
 'Om fartyget ändå hamnar i fara skickar kaptenen en nödsignal. Man kan ropa i radion, skjuta upp röda raketer eller trycka på en knapp som skickar fartygets position via satellit. Den som tar emot en nödsignal måste hjälpa till om det går.',
 'Om man måste lämna fartyget finns det livbåtar, riktiga båtar av hårt material som ofta har motor. Det finns också räddningsflottar, mjuka och runda båtar av gummi med tak. De förvaras i vita behållare på däck och blåses upp av sig själva när de hamnar i vattnet.',
 'En av de farligaste situationerna är när någon faller i vattnet. Den som ser det ropar ”Man överbord!”, kastar en livboj och håller hela tiden ögonen på personen. Uttrycket används oavsett om den som har fallit i är en man eller en kvinna. I kallt vatten blir kroppen snabbt svag, så varje minut är viktig. Därför övar besättningen på det ofta, med en docka i stället för en människa.'],
 [ch('q1', 'detail', 'Vad transporterar ett tankfartyg?', ['Olja, gas och andra vätskor', 'Vete och kol', 'Containrar', 'Passagerare och bilar'],
     'Tankfartyg har stora tankar i skrovet och transporterar olja, gas och andra vätskor.', 'タンカーは{石油|せきゆ}やガスなどの{液体|えきたい}を{運|はこ}びます。'),
  ch('q2', 'inference', 'Varför surrar man fast lastbilarna på en färja?', ['Så att lasten inte flyttar sig och fartyget får slagsida', 'Så att ingen kan ta dem', 'Så att de kan köra av snabbare', 'Så att färjan går fortare'],
     'Om den flyttar sig när fartyget rullar i vågorna, kommer det mer vikt på ena sidan, och fartyget får slagsida, alltså lutar åt ena sidan.', '{荷物|にもつ}が{動|うご}くと{片側|かたがわ}が{重|おも}くなり、{船|ふね}が{傾|かたむ}くからです。'),
  tf('q3', 'detail', 'En räddningsflotte har ofta en motor.', False,
     'Om man måste lämna fartyget finns det livbåtar, riktiga båtar av hårt material som ofta har motor.', 'モーターがあることが{多|おお}いのは{救命|きゅうめい}ボートで、{救命|きゅうめい}いかだはやわらかいゴム{製|せい}です。'),
  ch('q4', 'usage', 'Vad ropar man när någon har fallit från ett fartyg ner i vattnet?', ['Man överbord!', 'Livbåt!', 'Slagsida!', 'Nödsignal!'],
     'Den som ser det ropar ”Man överbord!”, kastar en livboj och håller hela tiden ögonen på personen.', '{人|ひと}が{海|うみ}に{落|お}ちたら、「Man överbord!」と{叫|さけ}びます。'),
  tf('q5', 'inference', 'Den som faller i kallt vatten måste få hjälp snabbt.', True,
     'I kallt vatten blir kroppen snabbt svag, så varje minut är viktig.', '{冷|つめ}たい{水|みず}の{中|なか}では{体|からだ}がすぐに{弱|よわ}るので、{一分一秒|いっぷんいちびょう}が{大切|たいせつ}です。')])
conv = ('Ni pratar om säkerhet på båtar och fartyg.',
 ['Brukar du ha flytväst när du åker båt?', 'Har du sett en säkerhetsgenomgång på en färja? Vad minns du av den?',
  'Vad skulle du göra om någon föll i vattnet från en båt?', 'Vilka risker finns det för den som arbetar till sjöss?'])
fd(402, 'sjosakerhet', 'Sjösäkerhet', '{海上安全|かいじょうあんぜん}',
   'Lär dig förklara vilka sorters lastfartyg som finns, varför lasten måste sitta fast och hur man räddar människor till sjöss.',
   'どんな{種類|しゅるい}の{貨物船|かもつせん}があるか、なぜ{荷物|にもつ}を{固定|こてい}しなければならないか、そして{海|うみ}でどう{人|ひと}を{救助|きゅうじょ}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['sjöfart', 'säkerhet'])
