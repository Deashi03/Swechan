"""Etapp 11c, del 1: Studiesvenska i femordsmoduler (docs/TRACKS_PLAN_ETAPP11.md avsnitt 3).

Varje tiomodul i R08-A07 delas i två femordsmoduler. Halva A behåller det gamla m.*-ID:t,
halva B får ett nytt ID. Orden och betydelserna är desamma; ordningen inom en halva är den
gamla, utom där ett ord flyttats till den andra halvan för att paren ska hålla ihop (markerat).
SPLIT: gammalt ID -> (A-ord, (B-ID, B-ord)). Orden anges utan 's.' och utan '.n' där n = 1.
"""
SPLIT = {
 'm.definiera-och-beskriva': (['begrepp','beskrivning','innebära','definiera','term'], ('m.sa-kallad-och-det-vill-saga', ['så-kallad','det-vill-säga','kriterium','utgöra','avse'])),
 'm.delar-och-helhet': (['helhet','innehåll.2','struktur','ingå','omfatta'], ('m.enskilda-och-samtliga', ['aspekt','enskild','övrig','samtliga','dels'])),
 'm.exempel-och-precisering': (['exempelvis','bland-annat','främst','framför-allt','nämligen'], ('m.konkret-och-allmant', ['konkret','allmän','specifik','generell','såsom'])),
 'm.mangd-och-omfattning': (['andel.2','grad.4','begränsad','ökad','omfattande'], ('m.i-viss-utstrackning', ['utsträckning','ytterligare','relativt','endast','enbart'])),
 'm.ordning-i-en-text': (['därefter','slutligen','inledningsvis','avslutningsvis','sammanfattningsvis'], ('m.ovan-och-nedan', ['följande','föregående','nuvarande','ovan-adverb','nedan'])),
 'm.forklara-och-tolka': (['förklaring','tolka.2','tolkning','innebörd','uppfatta'], ('m.perspektiv-och-utgangspunkt', ['uppfattning','föreställning','perspektiv','utgångspunkt','utifrån.2'])),
 'm.teorier-och-modeller': (['forskning','vetenskaplig','teori','teoretisk','modell.4'], ('m.hypotes-och-forutsattning', ['verklighet','princip.2','hypotes','förutsättning','förhållningssätt'])),
 'm.orsak-och-foljd': (['orsak','skäl','anledning','följd','konsekvens'], ('m.leda-till-och-bero-pa', ['leda-till','medföra','bero-på','uppstå','därmed'])),
 'm.paverkan-och-samband': (['påverka','samband','faktor.2','effekt.2','avgörande'], ('m.koppling-och-forhallande', ['bidra','förhållande.3','koppling.2','koppla.2','prägla'])),
 'm.jamfora-och-skilja': (['jämförelse','likhet','liknande','i-likhet-med','skilja.2'], ('m.till-skillnad-fran', ['särskilja','till-skillnad-från','däremot','respektive','snarare'])),
 'm.forandring-och-utveckling': (['förändring','successivt','ske','process','övergång'], ('m.trender-och-tendenser', ['tendens.2','trend.2','utvecklas','utveckling','växa.3'])),
 'm.sammanhang-och-ramar': (['sammanhang','kontext','ram.3','utrymme.2','förekomma.2'], ('m.funktion-och-roll', ['dimension.2','betrakta.2','funktion','position.2','roll'])),
 'm.villkor-och-avgransning': (['villkor','avgränsa','i-förhållande-till','i-första-hand','förutom'], ('m.nar-det-galler', ['utöver','beroende-på','när-det-gäller','vad-gäller','med-hänsyn-till'])),
 'm.individ-och-samhalle': (['individ','social.2','ekonomisk','kulturell','identitet'], ('m.normer-och-institutioner', ['norm','värdering','aktör','organisation','institution'])),
 'm.pasta-och-havda': (['påstå','hävda','konstatera','framhålla','betona.2'], ('m.argument-och-fakta', ['påpeka','argument','argumentera','faktum','enligt'])),
 'm.belagg-och-kallor': (['källa','författare','tillförlitlig','belägg','referens.2'], ('m.citera-och-hanvisa', ['hänvisa.2','citat','citera','ange','framgå'])),
 'm.ifragasatta-och-nyansera': (['kritisk','förhålla-sig','ifrågasätta','visserligen','delvis'], ('m.nyansera-ett-resonemang', ['samtidigt.2','hänsyn.2','nyansera','dock','emellertid'])),
 'm.syfte-och-metod': (['syfte','syfta','studie','metod','undersökning.2'], ('m.kvantitativ-och-kvalitativ', ['kvantitativ','kvalitativ','genomföra','tillvägagångssätt','empirisk'])),
 'm.resultat-och-analys': (['resultat','data','analysera','analys','mönster.2'], ('m.visa-sig-och-framtrada', ['framträda','visa-sig','fenomen','underlag','belysa.2'])),
 'm.dra-slutsatser': (['slutsats','anta','tyda-på','sannolikt','påvisa'], ('m.foljaktligen-och-saledes', ['resonemang','bekräfta','följaktligen','således','framstå'])),
 'm.vardera-och-bedoma': (['bedöma','kritik','relevant','lämplig','brist.2'], ('m.rimligt-och-giltigt', ['rimlig','nödvändig','väsentlig','betydande','giltig.2'])),
 'm.instruktioner-i-uppgifter': (['uppgift','besvara','formulera','redogöra','motivera.2'], ('m.utforligt-eller-kortfattat', ['utgå-från','exemplifiera','utförlig','kortfattad','omfång'])),
 'm.forelasningens-sprak': (['föreläsning','avsnitt.2','översikt','övergripande','ta-upp-kropp.2'], ('m.fokusera-och-aterkomma', ['beröra.3','presentera.2','fokusera','fokus','återkomma.3'])),
 'm.seminariet': (['seminarium','diskutera','synpunkt','ståndpunkt','instämma'], ('m.invanda-och-reflektera', ['invända','motargument','resonera','reflektera','inlägg.2'])),
 'm.grupparbetet': (['grupparbete','samarbete','tidsplan','delmoment','ansvara'], ('m.samordna-och-sammanstalla', ['samordna','överenskommelse','organisation.2','hantera','sammanställa'])),
 'm.lasa-kurslitteratur': (['litteratur.2','artikel','tidskrift','kapitel','upplaga.2'], ('m.skumma-och-fordjupa', ['sammanfattning','nyckelord','skumma.2','översiktlig','fördjupa'])),
 'm.kunskap-och-formaga': (['kunskap','förmåga','erfarenhet','upplevelse','uppleva.2'], ('m.insikt-och-forstaelse', ['praktik.2','praktisk.2','förståelse.2','insikt','medveten'])),
 'm.mejla-lararen': (['inlämning','bifoga','bekräftelse','frånvaro','förlängning'], ('m.aterkoppling-och-komplettering', ['komplettering','återkoppling','angående','beträffande','vänliga-hälsningar'])),
}

def sid(w):
    return 's.' + w if '.' in w and w.rsplit('.', 1)[1].isdigit() else 's.' + w + '.1'
