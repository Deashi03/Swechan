import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.klimatanpassning.1', examples=[
    {'sv': 'Kommunen arbetar med klimatanpassning av gatorna.', 'ja': '{市|し}は、{通|とお}りを{気候変動|きこうへんどう}に{適応|てきおう}させる{取|と}り{組|く}みをしています。'},
    {'sv': 'Höga kajer och nya parker är exempel på klimatanpassning.', 'ja': '{高|たか}い{岸壁|がんぺき}や{新|あたら}しい{公園|こうえん}は、{気候変動|きこうへんどう}への{適応|てきおう}の{例|れい}です。'}])
reading = ('Ny i Göteborg', [
 'Kenji har fått jobb på kommunen i Göteborg, där han ska arbeta med klimatanpassning. Han ska bo här i minst tre år. Därför måste han bli folkbokförd i Sverige. En morgon går han till Skatteverket med sitt pass och sitt anställningsavtal.',
 'Handläggaren förklarar: – Den som ska bo i Sverige i minst ett år ska vara folkbokförd. Då får man ett personnummer. Om man bara stannar en kortare tid kan man i stället få ett samordningsnummer.',
 'Kenji fyller i en blankett. Han skriver sitt civilstånd: ogift. Han skriver också sin födelseort, Osaka. Eftersom han bor i ett stort hus med många lägenheter måste han också skriva sitt lägenhetsnummer.',
 'Två veckor senare kommer ett brev. Nu är Kenji registrerad och bosatt i Sverige. Han är skriven på sin nya adress och har ett eget personnummer. Med det kan han ansöka om ett id-kort.',
 'Ett år senare flyttar Kenji till en större lägenhet. Han gör en flyttanmälan på nätet samma vecka. När banken vill ha ett personbevis beställer han ett sådant, alltså ett utdrag ur folkbokföringen. Hans kollega Sara är skild sedan i fjol. Hon har ansökt om namnbyte, eftersom hon vill ha tillbaka sitt gamla efternamn.'],
 [ch('q1', 'inference', 'Varför måste Kenji bli folkbokförd?', ['Han ska bo i Sverige i minst ett år', 'Han vill köpa en lägenhet', 'Han ska byta namn', 'Banken bad honom'],
     'Den som ska bo i Sverige i minst ett år ska vara folkbokförd.', 'ケンジは{少|すく}なくとも{一年|いちねん}スウェーデンに{住|す}むので、{住民登録|じゅうみんとうろく}しなければなりません。'),
  ch('q2', 'detail', 'Vad kan man få om man bara stannar en kortare tid?', ['Ett samordningsnummer', 'Ett personnummer', 'Ett personbevis', 'Ett lägenhetsnummer'],
     'Om man bara stannar en kortare tid kan man i stället få ett samordningsnummer.', '{短|みじか}い{期間|きかん}なら{調整番号|ちょうせいばんごう}がもらえます。'),
  ch('q3', 'usage', 'Vad betyder det att Kenji är skriven på sin nya adress?', ['Han är folkbokförd där', 'Han har skrivit adressen i ett brev', 'Han arbetar där', 'Han äger huset'],
     'Han är skriven på sin nya adress och har ett eget personnummer.', 'その{住所|じゅうしょ}に{住民登録|じゅうみんとうろく}しているという{意味|いみ}です。'),
  tf('q4', 'detail', 'Kenji gör sin flyttanmälan flera månader efter flytten.', False,
     'Han gör en flyttanmälan på nätet samma vecka.', '{同|おな}じ{週|しゅう}に{転居届|てんきょとどけ}を{出|だ}しました。'),
  tf('q5', 'inference', 'Sara vill byta efternamn.', True,
     'Hon har ansökt om namnbyte, eftersom hon vill ha tillbaka sitt gamla efternamn.', 'サラは{前|まえ}の{名字|みょうじ}に{戻|もど}したいと{思|おも}っています。')])
conv = ('Ni pratar om att registrera sig när man flyttar till ett nytt land eller en ny adress.',
 ['Har du gjort en flyttanmälan någon gång? Hur gick det till?', 'Vilka nummer och kort behöver man i Sverige för att klara vardagen?',
  'Finns det något som liknar folkbokföring i Japan?', 'Skulle du vilja göra ett namnbyte? Varför eller varför inte?'])
fd(119, 'folkbokforing', 'Folkbokföring', '{住民登録|じゅうみんとうろく}',
   'Lär dig förklara hur folkbokföringen i Sverige fungerar: vad som händer när man blir folkbokförd, vilka uppgifter som finns hos Skatteverket och hur man anmäler en flytt eller beställer ett personbevis.',
   'スウェーデンの{住民登録|じゅうみんとうろく}の{仕組|しく}み、つまり{登録|とうろく}すると{何|なに}が{起|お}こるか、{税務庁|ぜいむちょう}にどんな{情報|じょうほう}があるか、{引|ひ}っ{越|こ}しの{届|とど}け{出|で}や{証明書|しょうめいしょ}の{注文|ちゅうもん}のしかたを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'folkbokföring'])
