import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('En kurs i livräddning', [
 'Meis klass går en kurs i HLR, alltså hjärt-lungräddning. Läraren förklarar att man gör det när någon har fått hjärtstopp.',
 '– Ring 112 först, säger hon. Sedan gör ni 30 bröstkompressioner mitt på bröstet och två inblåsningar. Om det finns en hjärtstartare ska någon hämta den. Den talar om vad man ska göra.',
 'Varje elev får öva på en docka. Hennes klasskamrat Jonas trycker så hårt att han blir alldeles röd i ansiktet. – Bra, säger läraren. Med snabb hjälp kan man återuppliva en person.',
 'Sedan pratar de om livräddning vid vatten. Varje år dör människor i vatten i Sverige, ofta på sommaren. På många stränder finns det en livräddare som kan hjälpa den som har problem i vattnet.',
 'Till sist övar de på vad man gör om någon sätter i halsen. Först ger man fem ryggslag mellan skulderbladen. Om det inte hjälper gör man fem buktryck.',
 'Läraren berättar om en elev som förra året räddade livet på sin morfar med HLR. – Det kan vara ni nästa gång, säger hon.'],
 [ch('q1', 'detail', 'När gör man HLR?', ['När någon har fått hjärtstopp', 'När någon har näsblod', 'När någon har stukat foten', 'När någon är förkyld'],
     'Läraren förklarar att man gör det när någon har fått hjärtstopp.', '{先生|せんせい}は、{心停止|しんていし}になった{人|ひと}に{心肺蘇生|しんぱいそせい}をすると{説明|せつめい}します。'),
 ch('q2', 'usage', 'Vad betyder det att återuppliva en person?', ['Få personen att börja andas och leva igen', 'Ringa 112 åt personen', 'Köra personen till sjukhuset', 'Ge personen medicin'],
     'Med snabb hjälp kan man återuppliva en person.', '「återuppliva」は「{蘇生|そせい}させる」、つまり{止|と}まった{心臓|しんぞう}や{呼吸|こきゅう}をもう{一度|いちど}{動|うご}かすことです。'),
 tf('q3', 'detail', 'Hjärtstartaren talar om vad man ska göra.', True,
     'Den talar om vad man ska göra.', 'AEDは、{何|なに}をすればいいかを{声|こえ}で{教|おし}えてくれます。'),
 ch('q4', 'detail', 'Vad gör man först om någon har satt något i halsen?', ['Ger fem ryggslag', 'Gör buktryck', 'Ger vatten', 'Lägger personen på rygg'],
     'Först ger man fem ryggslag mellan skulderbladen.', 'まず{肩甲骨|けんこうこつ}の{間|あいだ}を5{回|かい}たたきます。'),
 tf('q5', 'inference', 'HLR kan rädda liv.', True,
     'Läraren berättar om en elev som förra året räddade livet på sin morfar med HLR.', '{去年|きょねん}、ある{生徒|せいと}が{心肺蘇生|しんぱいそせい}でおじいさんの{命|いのち}を{救|すく}いました。')])
conv = ('Ni pratar om HLR och livräddning.',
 ['Har du gått en kurs i HLR?', 'Vet du var närmaste hjärtstartare finns?', 'Vad gör man om någon sätter något i halsen?', 'Hur kan man undvika att drunkna?'])
v3(70, 'hlr-och-livraddning', 'HLR och livräddning', '{心肺蘇生|しんぱいそせい}と{救命|きゅうめい}',
   'Lär dig vad du gör när någon har fått hjärtstopp, håller på att drunkna eller har satt något i halsen, och hur hjärt-lungräddning och en hjärtstartare kan rädda liv.',
   '{心停止|しんていし}になった{人|ひと}、{溺|おぼ}れかけている{人|ひと}、{喉|のど}に{物|もの}を{詰|つ}まらせた{人|ひと}を{助|たす}ける{方法|ほうほう}を{学|まな}び、{心肺蘇生|しんぱいそせい}やAEDがどのように{命|いのち}を{救|すく}うかがわかるようになります。',
   'B1', reading, conv, tags=['hälsa', 'första hjälpen', 'livräddning'])
