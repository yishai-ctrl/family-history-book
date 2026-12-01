# The story chapters. Write one chapter per person, place or turning point, in plain, warm language.
# Every important statement gets a label: D (Documented), P (Probable), X (Possible), F (Family memory), I (Our inference).
# Images are referred to by key (data/images.json). Copy this file to add more (p04_..., p05_...): files load in name order.
from lib import *

def build():
    o = [part("p2", "Part two", "The story", "From the old town to the new country, as the records tell it.", "demo-square",
              "Oldtown, on an invented postcard")]

    o.append(chapter("ch-town", "Oldtown", "demo-square", "Oldtown’s market square about 1905 (demo image).",
                     "For two hundred years the family lived in a small market town on a river. This chapter shows how a template chapter looks.",
                     sub=orig("Altstadt")))
    o.append(f'''
<p>Anna Example was born in Oldtown on 4 March 1880, the daughter of Josef Example, a weaver, and Maria née Sample. {D} The family remembers that her father had a loom in the front room of house number 22. {F}</p>
{pull("A weaver’s daughter from house number 22.", "Register of births, Oldtown, 1880")}
<h3>The town</h3>
<p>In 1885 a gazetteer described Oldtown as a market town of about 1,600 people, with a weekly market and two fairs a year. {D} Most families lived from crafts and small trade. {I}</p>
{fig("demo-birth", "Anna’s birth entry in the Oldtown register, 1880 (demo document).", "wide")}
{END}''')

    o.append(chapter("ch-voyage", "The crossing, 1907", "demo-ship", "An invented ship for the demo.",
                     "In 1907 Anna crossed the ocean alone, to join her brother."))
    o.append(f'''
<p>The passenger list of the SS <i>Demonstration</i> lists “Example, Anna, 27, seamstress”, going to her brother Karl in New City. {D} She paid her own fare. {D}</p>
{callout("A conflict we can’t resolve yet.", "The passenger list gives her age as 27, which fits the 1880 birth entry. Her later census entry says 1882. " + I + " Clerks often rounded ages; both are shown in the open questions.")}
{fig("demo-passenger", "Anna on the passenger list (demo document).", "wide")}
{END}''')
    return o
