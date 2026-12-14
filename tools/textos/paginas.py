# Textos de las páginas que no son de línea: portada, contacto, preguntas frecuentes, sobre mí,
# piezas comunes (cabecera, menú, pie) y la portada en inglés.
# Fuentes: maqueta aprobada (maqueta-src/build.py), 6-textos-contacto-faq.md, 6-textos-sobre-mi.md,
# 5-seo.md §2–§3 y los textos publicados de la web anterior (T en src/template.html, ya borrado).
# Las etiquetas de interfaz en euskera e inglés que no tenían texto aprobado van marcadas con «UI».

# ---------- Piezas comunes ----------
COMUN = {
    'es': {
        'skip': 'Saltar al contenido', 'menu': 'Menú', 'cerrar': 'Cerrar', 'g_trabajos': 'Trabajos', 'g_mas': 'Más',
        'g_idioma': 'Idioma', 'idiomas': 'Idioma', 'inicio': 'Inicio', 'opinion': 'Opinión', 'migas': 'Migas de pan',
        'principal': 'Principal', 'legal': 'Legal', 'inicio_aria': 'Undrlighted, inicio',
        'correo': 'Correo', 'instagram': 'Instagram', 'todas': 'Todas las formas de contacto',
        'aviso': 'Aviso legal', 'privacidad': 'Privacidad', 'cookies': 'Cookies',
        'pie': 'Undrlighted, fotografía de Adur Juaristi. Eibar, Euskal Herria.',
        'sobre': 'Sobre mí', 'faq': 'Preguntas frecuentes', 'contacto': 'Contacto', 'guia': 'Sesiones en Gipuzkoa',
        'clientes': 'Área de clientes', 'de': 'de', 'anio': '2026',
    },
    'eu': {
        'skip': 'Joan edukira', 'menu': 'Menua', 'cerrar': 'Itxi', 'g_trabajos': 'Lanak', 'g_mas': 'Gehiago',  # UI
        'g_idioma': 'Hizkuntza', 'idiomas': 'Hizkuntza', 'inicio': 'Hasiera', 'opinion': 'Iritzia', 'migas': 'Ogi-apurrak',  # UI
        'principal': 'Nagusia', 'legal': 'Legala', 'inicio_aria': 'Undrlighted, hasiera',  # UI
        'correo': 'Posta elektronikoa', 'instagram': 'Instagram', 'todas': 'Harremanetan',
        'aviso': 'Lege oharra', 'privacidad': 'Pribatutasuna', 'cookies': 'Cookieak',
        'pie': 'Undrlighted · Adur Juaristi · Eibar, Euskal Herria',
        'sobre': 'Niri buruz', 'faq': 'Ohiko galderak', 'contacto': 'Harremanetan', 'guia': 'Saioak Gipuzkoan',
        'clientes': 'Bezeroen gunea', 'de': '/', 'anio': '2026',
    },
    'en': {
        'skip': 'Skip to content', 'menu': 'Menu', 'cerrar': 'Close', 'g_trabajos': 'Work', 'g_mas': 'More',  # UI
        'g_idioma': 'Language', 'idiomas': 'Language', 'inicio': 'Home', 'opinion': 'Review', 'migas': 'Breadcrumb',  # UI
        'principal': 'Main', 'legal': 'Legal', 'inicio_aria': 'Undrlighted, home',
        'correo': 'Email', 'instagram': 'Instagram', 'todas': 'Contact',
        'aviso': 'Legal notice', 'privacidad': 'Privacy', 'cookies': 'Cookies',
        'pie': 'Undrlighted · Adur Juaristi · Eibar, Euskal Herria',
        'sobre': 'About', 'faq': 'FAQ', 'contacto': 'Contact', 'guia': '',
        'clientes': 'Client area', 'de': '/', 'anio': '2026',
    },
}

# Tarjetas «Otras sesiones» (6-textos-lineas.md): mismas frases en todas las páginas.
TARJETA = {
    'es': {
        'retrato': ('Book, retrato y moda', 'En estudio o en la calle, con flash o con luz natural.'),
        'parejas': ('Parejas', 'De noche en la ciudad o en la calma de la costa.'),
        'familia': ('Familia', 'Luz natural, juego y algo que pase de verdad.'),
        'deporte': ('Deporte', 'Running con flash y estilo de anuncio.'),
        'naturaleza': ('Naturaleza', 'Bosque, monte o acantilado, con luz natural.'),
        'embarazo': ('Embarazo', 'Sola, en pareja o con tus hijos.'),
        'marcas': ('Marcas', 'Lookbook, producto con modelo y fotos para tus redes.'),
        'eventos': ('Eventos', 'Carreras y competiciones, también con poca luz.'),
    },
    'eu': {
        'retrato': ('Booka, erretratua eta moda', 'Estudioan edo kalean, flasharekin edo argi naturalarekin.'),
        'parejas': ('Bikoteak', 'Gauez hirian edo kostaldeko lasaitasunean.'),
        'familia': ('Familia', 'Argi naturala, jolasa eta benetan gertatzen den zerbait.'),
        'deporte': ('Kirola', 'Runninga flasharekin, iragarki estiloan.'),
        'naturaleza': ('Natura', 'Basoa, mendia edo itsaslabarra, argi naturalarekin.'),
        'embarazo': ('Haurdunaldia', 'Bakarrik, bikotean edo seme-alabekin.'),
        'marcas': ('Markak', 'Lookbooka, produktua modeloarekin eta sareetarako argazkiak.'),
        'eventos': ('Ekitaldiak', 'Lasterketak eta lehiaketak, argi gutxirekin ere.'),
    },
    # Portada EN: textos de T.en.works recortados al formato de la maqueta (una frase)
    'en': {
        'retrato': ('Portrait and fashion', 'In the studio or on the street, with flash or natural light.'),
        'parejas': ('Couples', 'The way you are together, at night in the city or in the calm of the coast.'),
        'familia': ('Family', 'Natural light and fun: playing, exploring and letting something real happen.'),
        'deporte': ('Sport', 'Your discipline shot like an ad.'),
        'naturaleza': ('Nature', 'Forest, mountain or cliff.'),
        'embarazo': ('Pregnancy', 'In the studio, low-key, or in the calm of nature with your partner.'),
        'marcas': ('Brands', 'Lookbook, product with model and photos ready for your online shop and social media.'),
        'eventos': ('Events', 'I capture what happens and also what it feels like.'),
    },
}
# Mosaico de la portada ES: frases de la maqueta
MOSAICO_ES = {
    'retrato': ('Book, retrato y moda', 'En estudio o en la calle, con flash o con luz natural.'),
    'parejas': ('Parejas', 'De noche en la ciudad o en la calma de la costa.'),
    'familia': ('Familia', 'Luz natural, juego y algo que pase de verdad.'),
    'deporte': ('Deporte', 'Tu disciplina contada como un anuncio.'),
    'naturaleza': ('Naturaleza', 'Bosque, monte o acantilado, con la persona en su paisaje.'),
    'embarazo': ('Embarazo', 'En estudio o en la naturaleza. Mejor entre las semanas 28 y 34.'),
    'marcas': ('Marcas', 'Lookbook, producto con modelo y fotos para tus redes.'),
    'eventos': ('Eventos', 'Carreras y competiciones, también con poca luz.'),
}

# ---------- Portadas ----------
INICIO = {
    'es': {  # maqueta
        # Portada: el hero de la web publicada (src/template.html de 58bbc4c, T.es: hero_k = H1 de 5-seo, hero_l1/l2, hero_p, hero_eyebrow, cta, cta2)
        'lema': 'La luz que nace de la oscuridad', 'hero_l': ('La luz que nace', 'de la oscuridad'),
        'entrada': 'Retratos con flash o con luz natural, en la calle, en estudio o en plena naturaleza. Preparo cada sesión al detalle: tú solo tienes que venir.',
        'etiqueta': 'Sesiones de fotos de retrato, moda, pareja, familia y deporte',
        'btn': 'Ver trabajos', 'suelto': 'Contacta conmigo',
        'trabajos_h': 'Trabajos',
        'trabajos_p': 'Ocho tipos de sesión con la misma mirada: de cerca, preparada y a menudo desde abajo.',
        'sobre_h': 'Sobre mí',
        'sobre_p': 'Soy Adur, de Eibar. Vengo de la ingeniería y del deporte. Antes de cada sesión te envío un dossier con la idea, el lugar, la luz y un plan B por si llueve.',
        'cierre': 'Todos tenemos una luz propia. Mi trabajo es encontrarla.',
        'mas_sobre': 'Más sobre Adur',
        'opinion': ('«Te transmite tranquilidad y mucha confianza»', 'Olatz, sesión de retrato'),
        'contacto_h': '¿Tu sesión? Escríbeme.',
        'contacto_p': 'Cuéntame la idea, la fecha y el tipo de sesión.',
        'lugar': 'Desde Eibar, a cualquier rincón de Euskal Herria.',
    },
    'eu': {  # T.js eu (publicado), 5-seo §2 y 6-textos
        'lema': 'Iluntasunetik jaiotzen den argia', 'hero_l': ('Iluntasunetik', 'jaiotzen den argia'),
        'entrada': 'Erretratuak flasharekin edo argi naturalarekin, kalean, estudioan edo naturan. Saio bakoitza xehetasunez prestatzen dut: zuk etorri besterik egin behar ez dezazun.',
        'etiqueta': 'Erretratu, moda, bikote, familia eta kirol argazki saioak',
        'btn': 'Lanak ikusi', 'suelto': 'Jarri nirekin harremanetan',
        'trabajos_h': 'Lanak',
        'trabajos_p': 'Aukeratu bat eta bere argazkietara eramango zaitut.',
        'sobre_h': 'Niri buruz',
        'sobre_p': 'Adur Juaristi naiz, Eibarko argazkilaria. Elkar ikusi aurretik dosier bat jasoko duzu, ideiekin, erreferentziekin eta beharrezko informazio guztiarekin.',
        'cierre': 'Guztiok dugu geure argia. Nire lana aurkitzea da.',
        'mas_sobre': 'Adurri buruz gehiago',
        'opinion': ('«Te transmite tranquilidad y mucha confianza»', 'Olatz, erretratu saioa'),
        'contacto_h': 'Zure saioa? Idatz iezadazu.',
        'contacto_p': 'Idatzi posta elektronikoz edo Instagramen eta kontatu zure ideia, data eta saio mota.',
        'lugar': 'Eibartik, Euskal Herri osora.',
    },
    'en': {  # T.js en (publicado), recortado
        'lema': 'The light born from the dark', 'hero_l': ('The light born', 'from the dark'),
        'entrada': 'Portraits with flash or natural light, on the street, in the studio or out in nature. I plan every session in detail: all you have to do is show up.',
        'etiqueta': 'Portrait, fashion, couples, family and sport',
        'btn': 'See my work', 'suelto': 'Get in touch',
        'trabajos_h': 'Types of work',
        'trabajos_p': "Pick one and I'll take you to its photos.",
        'sobre_h': 'About',
        'sobre_p': "I'm Adur, from Eibar, a town of gunsmiths and bicycles, and I come from engineering, where nothing is left to chance. Before we meet you'll get a dossier with the idea, references and everything you need to know.",
        'cierre': 'We all have a light of our own. My job is to find it.',
        'mas_sobre': '',
        'opinion': ('«Te transmite tranquilidad y mucha confianza»', 'Olatz'),
        'contacto_h': "Let's talk about your session",
        'contacto_p': 'Based in Eibar, I travel anywhere in Euskal Herria.',
        'lugar': '',
        'faq_h': 'Frequently asked questions',
        'faq': [  # 6-textos-contacto-faq.md, bloque EN
            ['How do we prepare the session?', 'You tell me your idea and the date. I send you a dossier with references, what to wear, the place and the time, plus a plan B in case it rains.'],
            ["What if I don't know how to pose?", "You don't need to. I direct you throughout the session, and beforehand you get a dossier with the ideas and poses."],
            ['Where do you shoot?', 'In a rented studio, with portable backdrops or outdoors. I work from Eibar and travel anywhere in Euskal Herria.'],
            ['When will I get my photos?', 'In 2 to 3 weeks, edited, in a private online gallery to download.'],
            ['What languages do you work in?', 'Basque, Spanish and English.'],
            ['How much does it cost?', "It depends on the session. Message me, tell me your idea and we'll talk."],
            ['What if it rains?', 'Every session has a plan B: a covered spot nearby, the studio or a new date.'],
        ],
    },
}

# ---------- Área de clientes (textos publicados, T.js cl_*) ----------
CLIENTES = {
    'es': {'h': 'Área de clientes', 'p': 'Después de la sesión te envío el nombre de tu galería y una contraseña. Escribe aquí el nombre para ver y descargar tus fotos.',
           'l': 'Nombre de la galería', 'go': 'Abrir galería', 'hint': 'La galería te pedirá la contraseña. Si la has perdido, escríbeme.', 'id': 'clientes',
           'vacio': 'Escribe el nombre de tu galería.'},
    'eu': {'h': 'Bezeroen gunea', 'p': 'Saioaren ondoren zure galeriaren izena eta pasahitz bat bidaliko dizkizut. Idatzi hemen izena zure argazkiak ikusi eta deskargatu ditzazun.',
           'l': 'Galeriaren izena', 'go': 'Ireki galeria', 'hint': 'Galeriak pasahitza eskatuko dizu. Galdu baduzu, idatzi iezadazu.', 'id': 'bezeroak',
           'vacio': 'Idatzi zure galeriaren izena.'},
    'en': {'h': 'Client area', 'p': "After your session I'll send you a gallery name and a password. Type the name here to see and download your photos.",
           'l': 'Gallery name', 'go': 'Open gallery', 'hint': 'The gallery will ask for your password. If you have lost it, message me.', 'id': 'clients',
           'vacio': 'Type your gallery name.'},
}

# ---------- Contacto (6-textos-contacto-faq.md §1) ----------
CONTACTO = {
    'es': {'intro': 'Cuéntame qué tipo de sesión tienes en mente, para qué fecha y en qué sitio. Con eso te respondo y empezamos con el dossier.',
           'datos': [('Zona', 'Desde Eibar, a toda Euskal Herria.'), ('Idiomas', 'Te atiendo en euskera, castellano e inglés.')],
           'faq_link': 'Preguntas frecuentes'},
    'eu': {'intro': 'Kontatu zer saio mota duzun buruan, zein datatarako eta non. Horrekin erantzungo dizut eta dosierrarekin hasiko gara.',
           'datos': [('Eremua', 'Eibartik, Euskal Herri osora.'), ('Hizkuntzak', 'Euskaraz, gaztelaniaz edo ingelesez idatz diezadakezu.')],
           'faq_link': 'Ohiko galderak'},
}

# ---------- Preguntas frecuentes (6-textos-contacto-faq.md §2). Enlaces en formato [texto](/ruta/) ----------
FAQ = {
    'es': {
        'items': [
            ['¿Cómo se prepara la sesión?', 'Primero [me escribes](/es/contacto/) con tu idea y la fecha. Después te envío un dossier con las referencias, la ropa recomendada, el lugar y la hora. Lleva también un plan B por si llueve: un sitio cubierto, el estudio u otra fecha.'],
            ['¿Y si no sé posar?', 'No hace falta. Te dirijo durante toda la sesión y antes recibes un dossier con las ideas y las poses.'],
            ['¿Dónde haces las sesiones?', 'En estudio alquilado, con fondos portátiles o en exteriores, en la calle o en la [naturaleza](/es/naturaleza/). Trabajo desde Eibar y me desplazo a cualquier rincón de Euskal Herria.'],
            ['¿Cuándo recibo las fotos?', 'En 2 o 3 semanas, editadas y en una galería privada online para descargar.'],
            ['¿Cuántas fotos recibo?', 'Es orientativo: unas 10 a 15 fotos editadas en una sesión de hora y media, y unas 20 a 25 en una de dos horas y media. Las más cortas, menos.'],
            ['¿Puedo usar las fotos?', 'Para uso personal puedes guardarlas y compartirlas; los derechos de autor siguen siendo míos. Cualquier uso comercial, como publicidad, [marcas](/es/marcas/) o [patrocinadores](/es/deporte/), lo acordamos antes.'],
            ['¿En qué idiomas trabajas?', 'En euskera, castellano e inglés. [Escríbeme](/es/contacto/) en el que prefieras.'],
            ['¿Cuánto cuesta?', 'Depende de la sesión. [Escríbeme](/es/contacto/), me cuentas tu idea y lo hablamos.'],
            ['¿Publicas mis fotos?', 'Solo con tu consentimiento. Si más adelante quieres que retire alguna, [escríbeme](/es/contacto/) y la quito.'],
            ['¿Haces fotos a menores?', 'Sí, por ejemplo en las sesiones de [familia](/es/familia/) o en [eventos](/es/eventos/) de clubes y escuelas. Siempre con el permiso de sus padres o tutores, también para publicar cualquier foto en la que salgan.'],
            ['¿Qué pasa si llueve?', 'Cada sesión lleva un plan B: un sitio cubierto cerca, el estudio o cambiar la fecha.'],
        ],
        'cierre': '¿Tienes otra pregunta? [Escríbeme](/es/contacto/).',
    },
    'eu': {
        'items': [
            ['Nola prestatzen da saioa?', 'Lehenik, [idatz iezadazu](/harremanetan/) eta kontatu zure ideia eta data. Gero dosier bat bidaliko dizut erreferentziekin, gomendatutako arroparekin, lekuarekin eta orduarekin. B plana ere badakar euria egiten badu: leku estali bat, estudioa edo beste data bat.'],
            ['Eta nola jarri ez badakit?', 'Ez da beharrezkoa. Saio osoan gidatuko zaitut, eta aurretik dosier bat jasoko duzu ideiekin eta jarrerekin.'],
            ['Non egiten dituzu saioak?', 'Alokatutako estudioan, hondo eramangarriekin edo kanpoan, kalean edo [naturan](/natura/). Eibartik, Euskal Herriko edozein txokotara.'],
            ['Noiz jasoko ditut argazkiak?', '2-3 aste barru, editatuta, online galeria pribatu batean, deskargatzeko.'],
            ['Zenbat argazki jasoko ditut?', 'Orientagarria da: 10-15 argazki inguru editatuta ordu eta erdiko saio batean, eta 20-25 inguru bi ordu eta erdikoan. Laburragoetan, gutxiago.'],
            ['Erabil ditzaket argazkiak?', 'Erabilera pertsonalerako gorde eta parteka ditzakezu; egile-eskubideak nireak dira. Edozein erabilera komertzial, hala nola publizitatea, [markak](/markak/) edo [babesleak](/kirola/), aurretik adosten dugu.'],
            ['Zein hizkuntzatan lan egiten duzu?', 'Euskaraz, gaztelaniaz eta ingelesez. [Idatz iezadazu](/harremanetan/) nahiago duzun hizkuntzan.'],
            ['Zenbat balio du?', 'Saioaren araberakoa da. [Idatz iezadazu](/harremanetan/), kontatu zure ideia eta hitz egingo dugu.'],
            ['Nire argazkiak argitaratzen dituzu?', 'Zure baimenarekin bakarrik. Geroago bat ken dezadan nahi baduzu, [idatz iezadazu](/harremanetan/) eta kenduko dut.'],
            ['Adingabeei argazkiak ateratzen dizkiezu?', 'Bai, adibidez [familia](/familia/) saioetan edo klub eta eskolen [ekitaldietan](/ekitaldiak/). Beti gurasoen edo tutoreen baimenarekin, baita haiek agertzen diren argazkiak argitaratzeko ere.'],
            ['Zer gertatzen da euria egiten badu?', 'Saio bakoitzak B plan bat du: inguruko leku estali bat, estudioa edo data aldatzea.'],
        ],
        'cierre': 'Beste galderarik baduzu? [Idatz iezadazu](/harremanetan/).',
    },
}

# ---------- Sobre mí (6-textos-sobre-mi.md) ----------
SOBRE = {
    'es': {
        'p': [
            'Soy Adur Juaristi, fotógrafo en Eibar. Desde pequeño hice atletismo y trail de montaña, y ya de mayor, triatlón. Cuando lo dejé, en la pandemia, empecé a ir a eventos con la cámara: era mi forma de seguir cerca del deporte.',
            'De ahí salió Undrlighted. Hoy hago retrato, book y moda, parejas, familia, deporte, naturaleza, embarazo, marcas y eventos, en estudio alquilado, con fondos portátiles o en exteriores, en cualquier rincón de Euskal Herria.',
            'Vengo de la ingeniería: electrónica industrial en la UPV/EHU y energías renovables en la Universidad de Wrexham, en Gales. Llevo 15 años en posventa. De ahí viene mi forma de trabajar: preparar bien cada sesión y cuidar los detalles.',
            'Me he formado con cursos online, cursos presenciales de Olympus y cursos de gestión de la luz de flash con José García Photography.',
        ],
        'equipo_h': 'Equipo',
        'equipo': 'OM System / Olympus E-M1 Mark III · 12-40 f2.8 · 40-150 f2.8 · 45 f1.8 · ojo de pez 8 mm · 70-300 · flashes Godox AD200Pro y AD100Pro',
        'cierre': '¿Hablamos de tu sesión?', 'cierre_link': 'Contacto', 'lineas_h': 'Trabajos',
    },
    'eu': {
        'p': [
            'Adur Juaristi naiz, Eibarko argazkilaria. Umetatik, atletismoa, mendi lasterketak eta nagusiagotan triatloia jorratu ditut. Kirola utzi nuenean, pandemian, ekitaldietara joaten hasi nintzen kamerarekin: kiroletik gertu jarraitzeko modua zen.',
            'Hortik sortu zen Undrlighted. Gaur egun erretratua, booka eta moda, bikoteak, familia, kirola, natura, haurdunaldia, markak eta ekitaldiak egiten ditut, alokatutako estudioan, fondo eramangarriekin edo kanpoan, Euskal Herriko edozein txokotan.',
            'Ingeniaritzatik nator: elektronika industriala UPV/EHUn eta energia berriztagarriak Galesko Wrexham Unibertsitatean. 15 urte daramatzat salmenta osteko zerbitzuan. Hortik dator nire lan egiteko modua: saio bakoitza ondo prestatu eta xehetasunak zaindu.',
            'Online ikastaroekin, Olympusen aurrez aurreko ikastaroekin eta José García Photographyrekin flash-argiaren kudeaketari buruzko ikastaroekin formatu naiz.',
        ],
        'equipo_h': 'Ekipoa',  # UI
        'equipo': 'OM System / Olympus E-M1 Mark III · 12-40 f2.8 · 40-150 f2.8 · 45 f1.8 · arrain-begia 8 mm · 70-300 · Godox AD200Pro eta AD100Pro flashak',  # UI
        'cierre': 'Zure saioaz hitz egingo dugu?', 'cierre_link': 'Harremanetarako', 'lineas_h': 'Lanak',
    },
}

# Alt de la foto de Sobre mí (maqueta; EU y EN: traducción UI) y alt EN de las fotos de la portada EN (traducción UI de 3-fotos)
ALT_EXTRA = {
    'sobre-mi': ['Adur Juaristi con gafas y la mano en la barbilla, sobre fondo negro',
                 'Adur Juaristi betaurrekoekin eta eskua kokotsean, hondo beltzaren gainean',
                 'Adur Juaristi wearing glasses with his hand on his chin, against a black background'],
}
ALT_EN = {
    '77': 'Black and white portrait of a long-haired woman resting her chin on her hand',
    '288': 'Woman seen from behind in a dark brown jumper and a white skirt blowing in the wind, on a cliff above the sea',
    '71': 'Woman in a maroon shirt sitting in a mustard armchair against a black background, side light',
    '133': 'Smiling couple at night looking at the camera, she in a white suit and he in a leather jacket, in front of a red-orange lit grille',
    '333': 'Child in a grey hoodie sitting on top of a large rock, with mountains and a cloudy sky behind',
    '210': 'Runner seen from below looking up, against a reddish dusk sky',
    '282': 'Woman in a dark brown jumper in a meadow against golden backlight, with a blurred lighthouse in the background',
    'embarazo-09': 'Smiling couple with their hands on her belly, in front of the coast',
    '209': 'Legs of a runner leaning on a railing, with white and green trainers and a red sky',
    '358': 'Trail runner in a cap and fluorescent yellow T-shirt climbing a slope of dry leaves with poles, seen from below',
    # Pase de fotos del hero de la portada (ronda de estilo 3; traducción UI)
    'x06': 'Woman in an olive-green leather jacket crouching at night by a metal wall lit in orange, her hand on her cheek',
    'x10': 'Ballet dancer seen from behind on pointe, in a lilac leotard and a white tutu, under an iron sculpture',
    's06': 'Dancer kneeling with her arms raised under a beam of light, against a dark background',
    '153': 'Close-up of a couple at night: he, in profile and wearing a leather jacket, smiles at her; she, in a maroon hat, looks at the camera',
    '396': 'Cyclist in a helmet and yellow jersey jumping a mountain bike off an artificial grass ramp, with yellow barrier tape and a darkening sky',
}

# /en/legal/ (sin fila en 5-seo §3): title, H1 y meta
EN_LEGAL = ('Legal notice, privacy and cookies · Undrlighted', 'Legal notice, privacy and cookies',
            'Owner of the website, terms of use, rights over the photographs, how your data is handled and cookies.')
