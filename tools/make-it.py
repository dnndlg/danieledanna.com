"""Builds it/index.html (Italian) from index.html (English).
Run from the repository root after every change:  python3 tools/make-it.py
Every English text needs its Italian pair below; the script stops if one is missing."""
import re, sys
U = 'https://www.danieledanna.com/'
s = open('index.html', encoding='utf-8').read()

T = [  # English, Italian (longer texts first)
 ("Daniele D'Anna | Photography and Drone Videos from Calabria", "Daniele D'Anna | Fotografie e video con drone dalla Calabria"),
 ("Daniele D'Anna | Personal Website", "Daniele D'Anna | Sito personale"),
 ("Daniele D'Anna logo", "Logo di Daniele D'Anna"),
 ("Photos and drone videos by Daniele D'Anna from Calabria, in the south of Italy: Stromboli sunsets, Tropea, Capo Vaticano, Tonnara di Palmi, Reggio Calabria.", "Foto e video con drone di Daniele D'Anna dalla Calabria: tramonti su Stromboli, Tropea, Capo Vaticano, Tonnara di Palmi, Reggio Calabria."),
 ("Photos and drone videos from the south of Italy.", "Foto e video con drone dal sud Italia."),
 ("Photos by Daniele D'Anna", "Foto di Daniele D'Anna"),
 ('"Photography",\n', '"Fotografia",\n'), ('"Drone videography"', '"Video con drone"'),
 ("I’m just a 37-year-old boy from the south of Italy, passionate about all the lights coming through some sort of lens. I married my Princess in September 2024 and I will never forget those moments.",
  "Sono solo un ragazzo di 37 anni del sud Italia, appassionato di tutte le luci che passano attraverso un obiettivo. A settembre 2024 ho sposato la mia Principessa e non dimenticherò mai quei momenti."),
 ("I’m always trying to do my best in whatever I do, and that’s why I decided to live my life with her :) I feel lucky to have had my Princess, mom, dad and my sister in my life, and I’m really curious about what’s coming next.",
  "Cerco sempre di dare il meglio in tutto quello che faccio, ed è per questo che ho deciso di vivere la mia vita con lei :) Mi sento fortunato ad aver avuto nella mia vita la mia Principessa, mamma, papà e mia sorella, e sono davvero curioso di scoprire cosa verrà dopo."),
 ("<p>Do you know?</p>", "<p>Tu lo sai?</p>"),
 ("We take photos as a return ticket to a moment otherwise gone", "La fotografia è un biglietto di ritorno per un momento altrimenti perduto"),
 ("Photography is putting on the same line of sight head, eye and heart", "Fotografare è porre sulla stessa linea di mira la mente, gli occhi e il cuore"),
 ("The sun setting behind the Stromboli volcano, seen across the sea", "Il sole che tramonta dietro il vulcano Stromboli, oltre il mare"),
 # photo descriptions
 ("A person in front of a bonfire", "Una persona davanti a un falò"),
 ("Sunset behind the Stromboli volcano", "Tramonto dietro il vulcano Stromboli"),
 ("Sunset through the Arcomagno rock arch in Calabria", "Tramonto attraverso l’Arcomagno, in Calabria"),
 ("Rows of red lanterns", "File di lanterne rosse"),
 ("Black and white portrait", "Ritratto in bianco e nero"),
 ("Lightning in the night sky", "Fulmine nel cielo notturno"),
 ("Metal cross against the light", "Croce di metallo in controluce"),
 ("Sailboats in a bay after sunset", "Barche a vela in una baia dopo il tramonto"),
 ("Hands taking a photo of the sunset in Tropea", "Mani che fotografano il tramonto a Tropea"),
 ("Frosted leaf", "Foglia ghiacciata"),
 ("Sunset through the leaves, with a volcano on the horizon", "Tramonto tra le foglie, con un vulcano all’orizzonte"),
 ("Branches of a glass and steel dome", "Rami sotto una cupola di vetro e acciaio"),
 ("Autumn leaves on the ground", "Foglie d’autunno a terra"),
 ("Swing chains against the clouds", "Catene di un’altalena contro le nuvole"),
 ("Rocks and blue sea at Ulivarella beach", "Scogli e mare blu alla spiaggia dell’Ulivarella"),
 ("Flames in the dark", "Fiamme nel buio"),
 ("Woman with a hat and sunglasses", "Donna con cappello e occhiali da sole"),
 ("A basketball shot against the blue sky", "Un tiro a canestro contro il cielo blu"),
 ("Sunset on the sea between two bars", "Tramonto sul mare tra due sbarre"),
 ("Couples by a railing with string lights, facing the sea", "Coppie a una ringhiera con le luci, davanti al mare"),
 ("Old roof tiles", "Vecchie tegole"),
 ("Red sky over a volcano on the horizon", "Cielo rosso sopra un vulcano all’orizzonte"),
 # menu, buttons, labels
 ('<span>Photos</span>', '<span>Foto</span>'), ('<span>About</span>', '<span>Chi sono</span>'), ('<span>Contact</span>', '<span>Contatti</span>'),
 ('<a href="#photos">Photos</a>', '<a href="#photos">Foto</a>'), ('<h2>Photos</h2>', '<h2>Foto</h2>'), ('<h2>About</h2>', '<h2>Chi sono</h2>'),
 ('<h2>Contact me at</h2>', '<h2>Scrivimi a</h2>'), ('</svg>Follow on YouTube', '</svg>Seguimi su YouTube'), ('>To the top<', '>Torna su<'),
 ('>More on YouTube<', '>Altri video su YouTube<'), ('>Watch on YouTube<', '>Guarda su YouTube<'),
 ("['All','All'],['Sea','Sea'],['Night','Night'],['People','People'],['Details','Details']", "['All','Tutte'],['Sea','Mare'],['Night','Notte'],['People','Persone'],['Details','Dettagli']"),
 ('<h3>Fireworks</h3>', '<h3>Fuochi d’artificio</h3>'), ('Cover of the video Fireworks', 'Copertina del video Fuochi d’artificio'), ('Cover of the video', 'Copertina del video'),
 ('aria-label="Main"', 'aria-label="Menu principale"'), ('aria-label="Filter photos"', 'aria-label="Filtra le foto"'), ('aria-label="Photo viewer"', 'aria-label="Foto a tutto schermo"'),
 ('aria-label="Video player"', 'aria-label="Lettore video"'), ('aria-label="Close"', 'aria-label="Chiudi"'), ('aria-label="Previous photo"', 'aria-label="Foto precedente"'), ('aria-label="Next photo"', 'aria-label="Foto successiva"'),
 # language, addresses, files
 ('<a href="license.html">Image rights</a>', '<a href="license.html">Diritti sulle immagini</a>'), (f'"{U}license.html"', f'"{U}it/license.html"'),
 ('<a id="lang" href="it/" hreflang="it" lang="it" aria-label="Versione italiana">Ita</a>', '<a id="lang" href="../" hreflang="en" lang="en" aria-label="English version">Eng</a>'),
 ('<html lang="en">', '<html lang="it">'), ('content="en_US"', 'content="it_IT"'), ('"inLanguage": "en"', '"inLanguage": "it"'),
 (f'<link rel="canonical" href="{U}">', f'<link rel="canonical" href="{U}it/">'), (f'og:url" content="{U}"', f'og:url" content="{U}it/"'),
 (f'"@id": "{U}#page",\n   "url": "{U}"', f'"@id": "{U}it/#page",\n   "url": "{U}it/"'), (f'"@id": "{U}#photos",\n   "url": "{U}#photos"', f'"@id": "{U}it/#photos",\n   "url": "{U}it/#photos"'),
 ('url(futuralight', 'url(../futuralight'), ('href="futuralight', 'href="../futuralight'), ('src="video/', 'src="../video/'),
]
missing = []
for en, it in T:
    if en not in s: missing.append(en)
    s = s.replace(en, it)
s = re.sub(r'((?:src|href|srcset|poster)=")img/', r'\1../img/', s)
s = s.replace(', img/', ', ../img/')  # second file of a srcset
# photo descriptions left in English
known = {it for _, it in T} | {''}
left = [a for a in re.findall(r'alt="([^"$]*)"', s) if a not in known and not a.startswith('Copertina')]
if missing or left:
    sys.exit('Not in index.html any more: %s\nStill to translate: %s' % (missing, left))
open('it/index.html', 'w', encoding='utf-8').write(s)
print('it/index.html written')
