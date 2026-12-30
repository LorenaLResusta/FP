"""Curiosidades («¿Sabías que…?») y casos reales de cada unidad.

Fuente de verdad. `python3 tools/curiosidades.py` genera tools/fp_curiosidades.json
y, si las webs están clonadas al lado (../GBD, ../Docker…), copia a cada una su
data/fp_curiosidades.json con solo sus páginas. Cada unidad lleva parejas de curiosidad
(«sabias») y caso real («caso»), una o más, cada una con una fuente pública que la respalda.
La clave es la carpeta de la unidad; el script elige su primera página de teoría.
"""
import json, os, sys

S, C = "sabias", "caso"


def i(tipo, titulo, texto, fuente, url):
    return {"tipo": tipo, "titulo": titulo, "texto": texto, "fuente": fuente, "url": url}


CURIOSIDADES = {
    "gbd": {
        "tema1-introduccion": [
            i(S, "El modelo relacional cabe en 11 páginas",
              "En 1970 Edgar F. Codd, investigador de IBM, publicó «A Relational Model of Data for Large Shared Data Banks». MySQL, PostgreSQL, Oracle o SQL Server siguen hoy esa idea de guardar los datos en tablas relacionadas.",
              "Wikipedia · Modelo relacional", "https://es.wikipedia.org/wiki/Modelo_relacional"),
            i(C, "La base de datos que llevas en el bolsillo",
              "SQLite está dentro de cada teléfono Android e iPhone, de los navegadores y de muchas aplicaciones de escritorio. Sus autores estiman que hay más de un billón de bases de datos SQLite en uso: probablemente es el motor más desplegado del mundo.",
              "sqlite.org · Most Widely Deployed", "https://www.sqlite.org/mostdeployed.html"),
        ],
        "tema2-diseno-logico": [
            i(S, "El diagrama E/R tiene autor y fecha",
              "Peter Chen presentó el modelo entidad-relación en 1976 en el artículo «The Entity-Relationship Model: Toward a Unified View of Data». Medio siglo después seguimos dibujando entidades, atributos y relaciones casi igual.",
              "Wikipedia · Modelo entidad-relación", "https://es.wikipedia.org/wiki/Modelo_entidad-relaci%C3%B3n"),
            i(C, "Apellidarse «Null»",
              "Personas que se apellidan Null cuentan que muchos formularios rechazan su nombre o lo guardan como vacío, porque el programa confunde el texto «Null» con el valor NULL. Un buen diseño distingue siempre «dato desconocido» de un texto cualquiera.",
              "Wired · Hello, I'm Mr. Null", "https://www.wired.com/2015/11/null/"),
        ],
        "tema3-diseno-fisico": [
            i(S, "La letra del DNI es una comprobación",
              "La letra del NIF no es aleatoria: se divide el número entre 23 y el resto indica la letra en la tabla TRWAGMYFPDXBNJZSQVHLCKE. Es un ejemplo perfecto de restricción CHECK o de dominio que puedes validar en la propia base de datos.",
              "Ministerio del Interior · Dígito de control del NIF", "https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/tramites-y-gestiones/dni/calculo-del-digito-de-control-del-nif-nie/"),
            i(C, "El «utf8» de MySQL que no era UTF-8",
              "Durante años el juego de caracteres utf8 de MySQL guardaba como mucho 3 bytes por carácter, así que los emojis 😀 hacían fallar los INSERT. La solución es utf8mb4, que desde MySQL 8.0 es el juego de caracteres por defecto.",
              "MySQL 8.0 Reference Manual · utf8mb4", "https://dev.mysql.com/doc/refman/8.0/en/charset-unicode-utf8mb4.html"),
        ],
        "tema4-consultas": [
            i(S, "SQL se llamaba SEQUEL",
              "Donald Chamberlin y Raymond Boyce crearon en IBM (1974) el lenguaje SEQUEL, Structured English Query Language. Tuvieron que acortarlo a SQL porque «SEQUEL» era una marca registrada; por eso muchos aún lo pronuncian «síquel».",
              "Wikipedia · SQL", "https://es.wikipedia.org/wiki/SQL"),
            i(C, "Resolver un asesinato con SELECT",
              "El Knight Lab de la Universidad Northwestern publica «SQL Murder Mystery»: una base de datos con testigos, coches y gimnasios donde solo encuentras al culpable encadenando consultas con WHERE, JOIN y subconsultas. Es real, gratis y se juega en el navegador.",
              "Knight Lab · SQL Murder Mystery", "https://mystery.knightlab.com/"),
        ],
        "tema5-modificacion": [
            i(S, "ACID tiene casi 45 años",
              "Las siglas ACID (atomicidad, consistencia, aislamiento y durabilidad) las propusieron Andreas Reuter y Theo Härder en 1983. Son las cuatro promesas que hace una transacción cuando ejecutas un INSERT, UPDATE o DELETE.",
              "Wikipedia · ACID", "https://es.wikipedia.org/wiki/ACID"),
            i(C, "Genes renombrados por culpa de Excel",
              "En 2020 el comité que nombra los genes humanos cambió 27 nombres, como SEPT1 o MARCH1, porque Excel los convertía solos en fechas al importar datos. Con una tabla con tipos bien definidos (VARCHAR frente a DATE) no habría pasado.",
              "The Register · Excel gene names", "https://www.theregister.com/2020/08/06/excel_gene_names/"),
        ],
        "tema6-aseguramiento": [
            i(S, "La contraseña más hackeada",
              "El Centro Nacional de Ciberseguridad británico analizó cuentas filtradas en 2019: «123456» aparecía 23,2 millones de veces. Por eso los SGBD permiten exigir políticas de contraseñas y bloquear usuarios tras varios intentos.",
              "NCSC · Most hacked passwords revealed", "https://www.ncsc.gov.uk/news/most-hacked-passwords-revealed-as-uk-cyber-survey-exposes-gaps-in-online-security"),
            i(C, "Toy Story 2 casi desaparece",
              "En 1998 un comando de borrado lanzado por error en los servidores de Pixar eliminó la mayor parte de los ficheros de Toy Story 2, y las copias de seguridad no funcionaban. La película se salvó porque la directora técnica Galyn Susman tenía una copia en su ordenador de casa.",
              "Wikipedia · Toy Story 2", "https://en.wikipedia.org/wiki/Toy_Story_2"),
        ],
    },
    "bbdd": {
        "ud01-introduccion": [
            i(S, "Una base de datos para ir a la Luna",
              "IMS, uno de los primeros sistemas gestores de bases de datos (jerárquico), lo desarrolló IBM a partir de 1966 para controlar los millones de piezas del cohete Saturno V del programa Apolo. Hoy todavía lo usan bancos y aseguradoras.",
              "Wikipedia · IBM Information Management System", "https://en.wikipedia.org/wiki/IBM_Information_Management_System"),
            i(C, "Oracle debe su nombre a la CIA",
              "Larry Ellison y sus socios trabajaron en un proyecto de base de datos para la CIA cuyo nombre en clave era «Oracle». Les gustó tanto que acabaron poniéndoselo a su producto y, más tarde, a la empresa.",
              "Wikipedia · Oracle Corporation", "https://en.wikipedia.org/wiki/Oracle_Corporation"),
        ],
        "ud02-modelo-er": [
            i(S, "La «pata de gallo» de las relaciones",
              "La notación crow's foot, la que dibuja tres rayitas para indicar «muchos», la propuso Gordon Everest en 1976, el mismo año que Chen publicó el modelo E/R. Hoy la usan herramientas como MySQL Workbench.",
              "Wikipedia · Entity–relationship model", "https://en.wikipedia.org/wiki/Entity%E2%80%93relationship_model"),
            i(C, "El esquema de la Wikipedia es público",
              "MediaWiki, el programa que mueve la Wikipedia, publica el diseño completo de su base de datos: tablas page, revision, user, categorylinks… Es un caso real de modelo de datos usado por millones de personas cada día.",
              "MediaWiki · Database layout", "https://www.mediawiki.org/wiki/Manual:Database_layout"),
        ],
        "ud03-modelo-relacional": [
            i(S, "Las 12 reglas de Codd son 13",
              "En 1985 Codd publicó sus «12 reglas» para decidir si un sistema era de verdad relacional. En realidad son 13, porque empiezan en la regla 0. Ningún SGBD comercial las cumple todas.",
              "Wikipedia · 12 reglas de Codd", "https://es.wikipedia.org/wiki/12_reglas_de_Codd"),
            i(C, "PostgreSQL nació en una universidad",
              "PostgreSQL desciende del proyecto Postgres de Michael Stonebraker en la Universidad de California en Berkeley (1986), sucesor de Ingres. Stonebraker recibió el Premio Turing en 2014 por sus aportaciones a las bases de datos.",
              "Wikipedia · PostgreSQL", "https://es.wikipedia.org/wiki/PostgreSQL"),
        ],
        "ud04-normalizacion": [
            i(S, "La «B» de FNBC es Raymond Boyce",
              "La forma normal de Boyce-Codd (1974) lleva el nombre de Raymond Boyce, cocreador de SQL, y de Codd. Boyce murió ese mismo año, con menos de 30 años.",
              "Wikipedia · Raymond F. Boyce", "https://en.wikipedia.org/wiki/Raymond_F._Boyce"),
            i(C, "16 000 positivos perdidos en una hoja de cálculo",
              "En octubre de 2020 Inglaterra dejó de comunicar casi 16 000 positivos de covid porque los datos se pasaban en un formato antiguo de Excel (XLS) que solo admite unas 65 000 filas. Una base de datos no tiene ese tope.",
              "The Register · Excel and test and trace", "https://www.theregister.com/2020/10/05/excel_england_coronavirus_contact_error/"),
        ],
        "ud05-ddl-dcl": [
            i(S, "El tipo TIMESTAMP caduca en 2038",
              "En MySQL una columna TIMESTAMP solo llega hasta el 19 de enero de 2038 a las 03:14:07 UTC, porque se guarda como segundos en un entero de 32 bits. Para fechas lejanas hay que elegir DATETIME al crear la tabla.",
              "MySQL 8.0 Reference Manual · DATE, DATETIME, TIMESTAMP", "https://dev.mysql.com/doc/refman/8.0/en/datetime.html"),
            i(C, "El efecto 2000",
              "Muchos programas guardaban el año con dos cifras para ahorrar espacio, así que «00» podía leerse como 1900. Corregirlo antes del 1 de enero de 2000 costó en todo el mundo cientos de miles de millones de dólares. Elegir bien el tipo de dato importa.",
              "Wikipedia · Problema del año 2000", "https://es.wikipedia.org/wiki/Problema_del_a%C3%B1o_2000"),
        ],
        "ud06-consultas": [
            i(S, "Tú dices qué; el optimizador decide cómo",
              "SQL es declarativo: no indicas cómo buscar, solo qué quieres. El primer optimizador basado en costes lo describió Patricia Selinger en 1979 para System R, de IBM, y casi todos los SGBD actuales siguen esa idea.",
              "Wikipedia · IBM System R", "https://en.wikipedia.org/wiki/IBM_System_R"),
            i(C, "Consultas reales sobre Stack Overflow",
              "Stack Exchange Data Explorer permite lanzar consultas SQL contra una copia pública de la base de datos de Stack Overflow: preguntas, respuestas, votos y usuarios reales. Es un laboratorio gratuito para practicar JOIN y GROUP BY.",
              "Stack Exchange Data Explorer", "https://data.stackexchange.com/"),
        ],
        "ud07-dml-transacciones": [
            i(S, "Un Premio Turing por las transacciones",
              "Jim Gray recibió el Premio Turing en 1998 por sus trabajos sobre bases de datos y procesamiento de transacciones, la base de lo que hoy hacen COMMIT y ROLLBACK.",
              "Wikipedia · Jim Gray", "https://es.wikipedia.org/wiki/Jim_Gray"),
            i(C, "La migración del banco TSB",
              "En abril de 2018 el banco británico TSB migró los datos de sus clientes a una plataforma nueva y casi dos millones de personas se quedaron días sin poder entrar en su cuenta o vieron datos ajenos. Mover datos sin transacciones y pruebas sólidas sale caro.",
              "Wikipedia · TSB Bank", "https://en.wikipedia.org/wiki/TSB_Bank_(United_Kingdom)"),
        ],
        "ud08-plsql": [
            i(S, "PL/SQL se parece a Ada",
              "La sintaxis de PL/SQL (bloques BEGIN…END, paquetes, excepciones) está inspirada en Ada, el lenguaje que creó el Departamento de Defensa de EE. UU. y que lleva el nombre de Ada Lovelace.",
              "Wikipedia · PL/SQL", "https://en.wikipedia.org/wiki/PL/SQL"),
            i(C, "Un índice bursátil que se hundía solo",
              "En 1982 la Bolsa de Vancouver estrenó un índice que se recalculaba miles de veces al día truncando a tres decimales en vez de redondear. En 22 meses el índice cayó casi a la mitad sin que el mercado bajara. Elegir bien NUMBER y ROUND en un procedimiento importa.",
              "Wikipedia · Vancouver Stock Exchange", "https://en.wikipedia.org/wiki/Vancouver_Stock_Exchange"),
        ],
        "ud09-nosql": [
            i(S, "«NoSQL» nació como nombre de una base de datos SQL",
              "Carlo Strozzi llamó NoSQL en 1998 a una base de datos relacional ligera que no usaba SQL. El término resucitó en 2009 en un encuentro sobre bases de datos distribuidas y no relacionales, y ahí se quedó.",
              "Wikipedia · NoSQL", "https://es.wikipedia.org/wiki/NoSQL"),
            i(C, "Los Papeles de Panamá, en un grafo",
              "El Consorcio Internacional de Periodistas de Investigación (ICIJ) cargó 11,5 millones de documentos filtrados en la base de datos de grafos Neo4j para seguir la pista de empresas, intermediarios y personas. Las relaciones eran justo lo importante.",
              "Neo4j · How the ICIJ used Neo4j", "https://neo4j.com/blog/icij-neo4j-unravel-panama-papers/"),
        ],
    },
    "iaw": {
        "ud01-servidores-web": [
            i(S, "«Este ordenador es un servidor: NO LO APAGUES»",
              "El primer servidor web de la historia fue el NeXT de Tim Berners-Lee en el CERN (1990). Llevaba una pegatina escrita a mano que pedía no apagarlo, porque si lo hacían, la web entera desaparecía.",
              "Wikipedia · CERN httpd", "https://es.wikipedia.org/wiki/CERN_httpd"),
            i(C, "HTTPS gratis para todo el mundo",
              "Let's Encrypt empezó a emitir certificados gratuitos y automáticos en 2015. Hoy firma cientos de millones de sitios y ayudó a que la mayoría de páginas que se cargan en Firefox vayan cifradas, frente a menos de la mitad al empezar.",
              "Let's Encrypt · Estadísticas", "https://letsencrypt.org/stats/"),
        ],
        "ud02-php": [
            i(S, "PHP empezó para contar visitas a un currículum",
              "Rasmus Lerdorf escribió en 1994 unos scripts en C para saber quién visitaba su currículum en línea. Los llamó «Personal Home Page Tools», y de ahí salió PHP.",
              "Wikipedia · PHP", "https://es.wikipedia.org/wiki/PHP"),
            i(C, "Facebook y su propio PHP",
              "Facebook se programó en PHP. Para que aguantara su tamaño, la empresa creó HHVM, una máquina virtual que compila PHP al vuelo, y después el lenguaje Hack, derivado de PHP con tipos.",
              "Wikipedia · HHVM", "https://en.wikipedia.org/wiki/HHVM"),
        ],
        "ud03-php-bases-datos": [
            i(S, "El pequeño Bobby Tables",
              "La tira 327 de xkcd muestra a una madre que llamó a su hijo Robert'); DROP TABLE Students;-- y borró la base de datos del colegio. Es la forma más famosa de explicar la inyección SQL y por qué hay que usar consultas preparadas.",
              "xkcd 327 · Exploits of a Mom", "https://xkcd.com/327/"),
            i(C, "TalkTalk y la multa récord",
              "En 2015 atacantes usaron una inyección SQL contra una web antigua de la operadora británica TalkTalk y obtuvieron datos de unos 157 000 clientes. La autoridad de protección de datos le impuso una multa récord de 400 000 libras.",
              "Wikipedia · 2015 TalkTalk data breach", "https://en.wikipedia.org/wiki/2015_TalkTalk_data_breach"),
        ],
        "ud04-implantacion-cms": [
            i(S, "Más de cuatro de cada diez webs",
              "Según W3Techs, WordPress mueve más del 40 % de todos los sitios web del mundo y más de la mitad de los que usan un gestor de contenidos conocido.",
              "W3Techs · WordPress", "https://w3techs.com/technologies/details/cm-wordpress"),
            i(C, "La Casa Blanca, con gestor de contenidos libre",
              "En 2009 whitehouse.gov pasó a funcionar con Drupal, un CMS de código abierto, y en 2021 cambió a WordPress. Un gestor libre puede soportar uno de los sitios más visitados y atacados del mundo.",
              "Wikipedia · Drupal", "https://en.wikipedia.org/wiki/Drupal"),
        ],
        "ud05-administracion-cms": [
            i(S, "WordPress se actualiza solo",
              "Desde la versión 3.7 (2013) WordPress instala automáticamente las versiones menores y de seguridad. Se puede ajustar en wp-config.php, pero desactivarlo sin un plan de parches es mala idea.",
              "WordPress.org · Configuring automatic background updates", "https://wordpress.org/documentation/article/configuring-automatic-background-updates/"),
            i(C, "Un plugin sin actualizar y los Papeles de Panamá",
              "Tras la filtración de los Papeles de Panamá (2016), la empresa de seguridad Wordfence señaló como posible vía de entrada la web de Mossack Fonseca: un WordPress con el plugin Revolution Slider en una versión vulnerable y sin actualizar.",
              "Wordfence · Mossack Fonseca breach", "https://www.wordfence.com/blog/2016/04/mossack-fonseca-breach-vulnerable-slider-revolution/"),
        ],
        "ud06-adaptacion-cms": [
            i(S, "WordPress es un fork",
              "Matt Mullenweg y Mike Little crearon WordPress en 2003 a partir de b2/cafelog, un programa de blogs que se había quedado sin mantenimiento. Gracias a la licencia GPL pudieron continuarlo.",
              "Wikipedia · WordPress", "https://es.wikipedia.org/wiki/WordPress"),
            i(C, "Gutenberg cambió la forma de editar",
              "En diciembre de 2018 WordPress 5.0 sustituyó el editor clásico por Gutenberg, el editor de bloques que lleva el nombre del inventor de la imprenta. Temas y plugins tuvieron que adaptarse: es el mismo tipo de cambio que te tocará gestionar como administrador.",
              "WordPress.org · Gutenberg", "https://wordpress.org/gutenberg/"),
        ],
        "ud07-ofimatica-web": [
            i(S, "Nextcloud nació de una separación",
              "Frank Karlitschek, creador de ownCloud, dejó el proyecto en 2016 y fundó Nextcloud con buena parte del equipo. Hoy es la nube privada libre más usada en administraciones y universidades.",
              "Wikipedia · Nextcloud", "https://es.wikipedia.org/wiki/Nextcloud"),
            i(C, "Un gobierno regional deja Microsoft",
              "El estado alemán de Schleswig-Holstein anunció en 2024 que pasaría unos 30 000 puestos de trabajo de la administración a software libre, con LibreOffice y Nextcloud, para ganar soberanía digital.",
              "The Register · Schleswig-Holstein ditches Windows", "https://www.theregister.com/2024/04/04/germanys_northernmost_state_ditches_windows/"),
        ],
    },
    "sad": {
        "UD01": [
            i(S, "Hasta el 4 % de lo que factura una empresa",
              "El RGPD permite multas de hasta 20 millones de euros o el 4 % del volumen de negocio anual mundial, lo que sea mayor. Proteger datos personales no es opcional.",
              "EUR-Lex · Reglamento (UE) 2016/679, art. 83", "https://eur-lex.europa.eu/eli/reg/2016/679/oj"),
            i(C, "WannaCry",
              "En mayo de 2017 el ransomware WannaCry infectó más de 200 000 equipos en unos 150 países, entre ellos de Telefónica y del servicio de salud británico. Aprovechaba un fallo de Windows que ya tenía parche desde marzo.",
              "Wikipedia · WannaCry", "https://es.wikipedia.org/wiki/WannaCry"),
            i(S, "El primer virus de PC traía dirección y teléfono",
              "Brain (1986), considerado el primer virus para PC compatibles, lo escribieron dos hermanos de Lahore (Pakistán). Dentro del sector de arranque dejaron sus nombres, la dirección de su tienda y tres números de teléfono, e invitaban a llamarles «para vacunarse».",
              "Wikipedia · Brain (computer virus)", "https://en.wikipedia.org/wiki/Brain_(computer_virus)"),
            i(C, "Uber y el «sí» a la enésima notificación",
              "En septiembre de 2022 un atacante compró en la web oscura la contraseña de una persona contratada por Uber y empezó a pedir accesos sin parar. Cada intento le llegaba como una notificación de doble factor, hasta que la víctima aceptó una. Es la «fatiga de MFA»: el segundo factor también hay que diseñarlo bien (número de verificación, límite de intentos).",
              "Uber Newsroom · Security update (2022)", "https://www.uber.com/newsroom/security-update/"),
        ],
        "UD02": [
            i(S, "La regla 3-2-1",
              "Tres copias de los datos, en dos soportes distintos y una fuera de la oficina. La popularizó el fotógrafo Peter Krogh y hoy es la recomendación básica de casi cualquier plan de copias.",
              "Backblaze · The 3-2-1 backup strategy", "https://www.backblaze.com/blog/the-3-2-1-backup-strategy/"),
            i(C, "El incendio de OVHcloud en Estrasburgo",
              "En marzo de 2021 un incendio destruyó el centro de datos SBG2 de OVHcloud. Muchos clientes que tenían las copias en el mismo edificio que los servidores lo perdieron todo: la copia «fuera de la oficina» de la regla 3-2-1 no era teoría.",
              "Wikipedia · OVHcloud", "https://es.wikipedia.org/wiki/OVHcloud"),
            i(S, "En RAID, la «I» era de «barato»",
              "El artículo de Berkeley que popularizó el RAID (Patterson, Gibson y Katz, 1987-1988) se titulaba «A Case for Redundant Arrays of Inexpensive Disks»: varios discos baratos podían igualar a uno caro y además tolerar fallos. Con los años los fabricantes cambiaron «Inexpensive» por «Independent».",
              "UC Berkeley EECS · A Case for RAID (informe técnico)", "https://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/CSD-87-391.html"),
            i(C, "8 000 bitcoins en un vertedero",
              "En 2013 James Howells tiró a la basura un disco duro viejo que guardaba la cartera con unos 8 000 bitcoins que había minado en 2009. Acabó en el vertedero de Newport (Gales) y nunca lo ha podido recuperar. Un inventario de soportes y un borrado o destrucción controlados evitan tirar (o filtrar) lo que no toca.",
              "Wikipedia · Bitcoin buried in Newport landfill", "https://en.wikipedia.org/wiki/Bitcoin_buried_in_Newport_landfill"),
        ],
        "UD03": [
            i(S, "Antes de Turing, Polonia",
              "La máquina Enigma la descifraron primero los criptólogos polacos, con Marian Rejewski, en 1932. Su trabajo llegó a Bletchley Park, donde Alan Turing y su equipo lo ampliaron durante la Segunda Guerra Mundial.",
              "Wikipedia · Enigma (máquina)", "https://es.wikipedia.org/wiki/Enigma_(m%C3%A1quina)"),
            i(C, "Heartbleed",
              "En 2014 se descubrió un fallo en OpenSSL que permitía leer trozos de memoria de servidores HTTPS, incluidas claves privadas y contraseñas. Afectó a una parte enorme de los servidores seguros de Internet y obligó a renovar certificados en masa.",
              "Wikipedia · Heartbleed", "https://es.wikipedia.org/wiki/Heartbleed"),
            i(S, "La clave pública se inventó en secreto",
              "En 1973 Clifford Cocks, matemático del servicio de inteligencia británico GCHQ, ideó un sistema prácticamente igual a RSA, cuatro años antes que Rivest, Shamir y Adleman. Se mantuvo clasificado y no se reconoció públicamente hasta 1997.",
              "Wikipedia · Clifford Cocks", "https://en.wikipedia.org/wiki/Clifford_Cocks"),
            i(C, "La PlayStation 3 y un número que no era aleatorio",
              "En el congreso de hackers CCC de 2010 el grupo fail0verflow mostró cómo obtener la clave privada ECDSA con la que Sony firmaba el software de la PS3. El fallo no estaba en el algoritmo: Sony usaba el mismo número «aleatorio» en todas las firmas, y con dos firmas basta para despejar la clave.",
              "Wikipedia · PlayStation 3 homebrew", "https://en.wikipedia.org/wiki/PlayStation_3_homebrew"),
        ],
        "UD04": [
            i(S, "El gusano que creó el CERT",
              "En 1988 el gusano de Morris infectó unos 6000 ordenadores, cerca del 10 % de Internet entonces, aprovechando servicios mal configurados. A raíz de él nació el primer equipo de respuesta a incidentes, el CERT.",
              "Wikipedia · Gusano Morris", "https://es.wikipedia.org/wiki/Gusano_Morris"),
            i(C, "Equifax y un parche de dos meses",
              "En 2017 atacantes entraron en Equifax por una vulnerabilidad de Apache Struts que tenía parche desde hacía dos meses. Se expusieron datos de unos 147 millones de personas. Fortificar es, sobre todo, parchear a tiempo.",
              "Wikipedia · 2017 Equifax data breach", "https://en.wikipedia.org/wiki/2017_Equifax_data_breach"),
            i(S, "sudo tiene más de 40 años",
              "sudo nació hacia 1980 en la Universidad de Buffalo (Nueva York), escrito por Bob Coggeshall y Cliff Spencer para que el personal pudiera hacer tareas de administración sin compartir la contraseña de root. Es el principio de mínimo privilegio hecho comando.",
              "Hackaday · Interview: Inventing the Unix sudo command", "https://hackaday.com/2014/05/28/interview-inventing-the-unix-sudo-command/"),
            i(C, "Baron Samedit: diez años de fallo en sudo",
              "En enero de 2021 Qualys publicó CVE-2021-3156: un desbordamiento de memoria en sudo, presente desde 2011, que permitía a cualquier usuario local convertirse en root sin estar en sudoers. Afectaba a Ubuntu, Debian, Fedora y muchas más; por eso las actualizaciones de seguridad no se aplazan.",
              "Qualys · CVE-2021-3156 (Baron Samedit)", "https://blog.qualys.com/vulnerabilities-threat-research/2021/01/26/cve-2021-3156-heap-based-buffer-overflow-in-sudo-baron-samedit"),
        ],
        "UD05": [
            i(S, "Un descuadre de 75 céntimos",
              "En 1986 el astrónomo Cliff Stoll investigó un descuadre de 75 centavos en la contabilidad de su laboratorio y acabó destapando a un intruso que vendía información al KGB. Lo cuenta en el libro «The Cuckoo's Egg»: monitorizar los registros funciona.",
              "Wikipedia · The Cuckoo's Egg", "https://en.wikipedia.org/wiki/The_Cuckoo%27s_Egg_(book)"),
            i(C, "Las alertas que nadie atendió en Target",
              "En 2013 el sistema de detección de la cadena Target avisó del malware que robaba tarjetas, pero nadie reaccionó a tiempo. Se robaron datos de unos 40 millones de tarjetas. Detectar no basta: hay que responder.",
              "CBS News · Target ignored hacking warnings", "https://www.cbsnews.com/news/target-ignored-systems-hacking-warnings-report-says/"),
            i(S, "Wireshark se llamaba Ethereal",
              "Gerald Combs creó Ethereal en 1998. En 2006 cambió de trabajo y la marca «Ethereal» se quedó con su antigua empresa, así que el proyecto pasó a llamarse Wireshark. Hoy es el analizador de protocolos más usado del mundo.",
              "Wireshark · A Brief History Of Wireshark", "https://www.wireshark.org/docs/wsug_html_chunked/ChIntroHistory.html"),
            i(C, "TJX: 45 millones de tarjetas por una wifi WEP",
              "La mayor brecha de tarjetas de su época (TJX, dueña de T.J. Maxx y TK Maxx, 2007) empezó en el aparcamiento de una tienda Marshalls de Minnesota: los atacantes rompieron la wifi protegida con WEP y desde ahí llegaron a la red central. Se llevaron datos de más de 45 millones de tarjetas.",
              "InfoWorld · TJX data heist confirmed as largest ever", "https://www.infoworld.com/article/2662419/tjx-data-heist-confirmed-as-largest-ever.html"),
        ],
        "UD06": [
            i(S, "El nombre viene de la construcción",
              "Un cortafuegos (firewall) es en origen el muro que impide que un incendio pase de un edificio a otro. Los primeros filtros de paquetes en redes aparecieron a finales de los años 80.",
              "Wikipedia · Cortafuegos (informática)", "https://es.wikipedia.org/wiki/Cortafuegos_(inform%C3%A1tica)"),
            i(C, "Colonial Pipeline y una VPN sin doble factor",
              "En 2021 un ransomware paró el mayor oleoducto de combustible de EE. UU. Los atacantes entraron por una cuenta de VPN antigua con una contraseña filtrada y sin autenticación de doble factor.",
              "Wikipedia · Colonial Pipeline ransomware attack", "https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack"),
            i(S, "La DMZ toma su nombre de la geopolítica",
              "Una zona desmilitarizada es una franja entre dos estados donde no se permiten operaciones militares. En redes, la DMZ es esa tierra de nadie entre Internet y la red interna: ahí van los servidores públicos, y un cortafuegos controla lo que cruza hacia cada lado.",
              "Wikipedia · DMZ (computing)", "https://en.wikipedia.org/wiki/DMZ_(computing)"),
            i(C, "Un casino hackeado por el termómetro de una pecera",
              "La directora general de Darktrace contó en 2018 que unos atacantes entraron en la red de un casino a través del termómetro conectado de la pecera del vestíbulo y, desde ahí, se llevaron la base de datos de grandes apostantes. Segmentar la red (los dispositivos IoT en su propia zona) habría cortado el camino.",
              "Security Affairs · Casino hacked through a fish tank", "https://securityaffairs.com/71433/hacking/fish-tank-hack.html"),
        ],
        "UD07": [
            i(S, "Cinco nueves",
              "Una disponibilidad del 99,999 % («cinco nueves») permite solo unos 5 minutos y 15 segundos de caída al año. Con el 99 % serían más de tres días y medio.",
              "Wikipedia · High availability", "https://en.wikipedia.org/wiki/High_availability"),
            i(C, "British Airways y un enchufe",
              "En mayo de 2017 un técnico desconectó y volvió a conectar la alimentación de un centro de datos de British Airways. El pico de tensión dañó servidores y dejó en tierra a unos 75 000 pasajeros. La redundancia también hay que probarla.",
              "Data Center Knowledge · BA power supply", "https://datacenterknowledge.com/energy-power-supply/british-airways-engineer-wrongly-disconnected-data-center-power-supply"),
            i(S, "Ordenadores que no se paran nunca",
              "Tandem Computers (1974) diseñó sus equipos NonStop con procesadores, discos y controladoras duplicados para que un fallo no detuviera el servicio. Cajeros, bancos y bolsas confiaron en ellos: en 2002 procesaban el 95 % de las operaciones bursátiles del mundo.",
              "Wikipedia · Tandem Computers", "https://en.wikipedia.org/wiki/Tandem_Computers"),
            i(C, "73 horas sin Roblox",
              "En octubre de 2021 Roblox estuvo caído 73 horas. Un cambio en Consul, el sistema que usaban para descubrir servicios, guardar secretos y coordinar todo, lo saturó; y como todo dependía de Consul, todo cayó. Su informe lo resume: Consul era un punto único de fallo.",
              "Roblox · Return to Service 10/28-10/31 2021", "https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021"),
        ],
    },
    "asgbd": {
        "tema1-instalacion": [
            i(S, "Oracle nunca tuvo versión 1",
              "El primer Oracle comercial (1979) salió como «Oracle V2»: a sus creadores les pareció que nadie compraría una versión 1. Fue el primer SGBD relacional con SQL a la venta.",
              "Wikipedia · Oracle Database", "https://es.wikipedia.org/wiki/Oracle_Database"),
            i(C, "MariaDB lleva el nombre de una hija",
              "Cuando Oracle compró Sun (y con ella MySQL), Michael «Monty» Widenius, creador de MySQL, inició en 2009 MariaDB. MySQL y MariaDB llevan los nombres de sus hijas My y Maria.",
              "Wikipedia · MariaDB", "https://es.wikipedia.org/wiki/MariaDB"),
        ],
        "tema2-configuracion": [
            i(S, "scott/tiger",
              "El usuario de ejemplo SCOTT de Oracle se llama así por Bruce Scott, uno de los primeros empleados de la empresa, y su contraseña «tiger» era el nombre de la gata de su hija.",
              "OraFAQ · Bruce Scott", "https://orafaq.com/wiki/Bruce_Scott"),
            i(C, "27 000 bases de datos borradas en un día",
              "En enero de 2017 atacantes vaciaron miles de servidores MongoDB expuestos a Internet sin contraseña (la configuración por defecto de versiones antiguas) y pidieron un rescate. En pocos días ya eran más de 27 000.",
              "Krebs on Security · Extortionists wipe thousands of databases", "https://krebsonsecurity.com/2017/01/extortionists-wipe-thousands-of-databases-victims-who-pay-up-get-stiffed/"),
        ],
        "tema3-control-acceso": [
            i(S, "El principio de mínimo privilegio es de 1975",
              "Jerome Saltzer y Michael Schroeder lo describieron en 1975: cada usuario o programa debe tener solo los permisos imprescindibles. Es la idea que hay detrás de GRANT, REVOKE y los roles.",
              "Wikipedia · Principio de mínimo privilegio", "https://es.wikipedia.org/wiki/Principio_de_m%C3%ADnimo_privilegio"),
            i(C, "Las cuentas famosas de Twitter",
              "En julio de 2020 unos atacantes engañaron a empleados de Twitter para entrar en una herramienta interna de administración y publicaron estafas desde cuentas como las de Barack Obama o Elon Musk. Demasiada gente tenía demasiados privilegios.",
              "Wikipedia · 2020 Twitter account hijacking", "https://en.wikipedia.org/wiki/2020_Twitter_account_hijacking"),
        ],
        "tema4-automatizacion": [
            i(S, "cron viene de Cronos",
              "El planificador cron, que ya estaba en la Unix Version 7 (1979), toma el nombre de Cronos, el dios griego del tiempo. Los jobs de Oracle (DBMS_SCHEDULER) son su equivalente dentro de la base de datos.",
              "Wikipedia · Cron", "https://es.wikipedia.org/wiki/Cron_(Unix)"),
            i(C, "Un segundo intercalar tumbó DNS",
              "El 1 de enero de 2017 se añadió un segundo intercalar y parte de los servidores DNS de Cloudflare fallaron: un cálculo de tiempo dio negativo. Las tareas programadas y los cálculos con fechas son una fuente clásica de errores.",
              "Cloudflare Blog · How and why the leap second affected Cloudflare DNS", "https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/"),
        ],
        "tema5-rendimiento": [
            i(S, "Nadie sabe qué significa la B",
              "El árbol B, la estructura de casi todos los índices, lo inventaron Rudolf Bayer y Edward McCreight en Boeing (1970-1972). Nunca aclararon si la B es de Boeing, de Bayer o de «balanced».",
              "Wikipedia · Árbol-B", "https://es.wikipedia.org/wiki/%C3%81rbol-B"),
            i(C, "Discord y billones de mensajes",
              "Discord explicó en 2023 cómo migró sus mensajes de Cassandra a ScyllaDB: con el mismo volumen de datos redujo nodos y la latencia más lenta de lectura bajó de entre 40 y 125 ms a unos 15 ms.",
              "Discord Blog · How Discord stores trillions of messages", "https://discord.com/blog/how-discord-stores-trillions-of-messages"),
        ],
        "tema6-disponibilidad": [
            i(S, "Elige dos de tres",
              "El teorema CAP, que planteó Eric Brewer en 2000 y demostraron Gilbert y Lynch en 2002, dice que ante una partición de red un sistema distribuido no puede ser a la vez consistente y estar disponible.",
              "Wikipedia · Teorema CAP", "https://es.wikipedia.org/wiki/Teorema_CAP"),
            i(C, "43 segundos que duraron 24 horas",
              "En octubre de 2018 GitHub perdió durante 43 segundos la conexión entre dos centros de datos. La replicación de MySQL eligió un nuevo primario en la otra costa y deshacer el lío llevó más de 24 horas de servicio degradado.",
              "GitHub Blog · October 21 post-incident analysis", "https://github.blog/2018-10-30-oct21-post-incident-analysis/"),
        ],
    },
    "curso-docker": {
        "ud01-que-es-docker": [
            i(S, "Docker se presentó en cinco minutos",
              "Solomon Hykes enseñó Docker al mundo en una charla relámpago de cinco minutos en la PyCon de 2013, titulada «The future of Linux Containers». Su empresa, dotCloud, acabó llamándose Docker.",
              "Wikipedia · Docker (software)", "https://es.wikipedia.org/wiki/Docker_(software)"),
            i(C, "El contenedor que cambió el comercio",
              "La idea viene del contenedor de mercancías que popularizó Malcom McLean en 1956: cargar un barco pasó de costar 5,86 dólares por tonelada a unos 16 céntimos. Docker hace lo mismo con el software: una caja estándar que funciona en cualquier puerto.",
              "Wikipedia · Malcom McLean", "https://en.wikipedia.org/wiki/Malcom_McLean"),
        ],
        "ud02-contenedores": [
            i(S, "Un contenedor es Linux con trucos",
              "No hay magia: los contenedores usan namespaces y cgroups del núcleo Linux. Los cgroups los empezaron ingenieros de Google en 2006 y entraron en el kernel 2.6.24, en 2008.",
              "Wikipedia · cgroups", "https://es.wikipedia.org/wiki/Cgroups"),
            i(C, "Escapar del contenedor",
              "En 2019 se publicó CVE-2019-5736: un contenedor malicioso podía sobrescribir el binario runc del anfitrión y conseguir root en la máquina. Un contenedor aísla, pero no es una máquina virtual.",
              "NVD · CVE-2019-5736", "https://nvd.nist.gov/vuln/detail/CVE-2019-5736"),
        ],
        "ud03-imagenes": [
            i(S, "Una distribución en 5 MB",
              "La imagen oficial de Alpine Linux ocupa unos 5 MB, frente a los más de 70 MB de una Ubuntu. Por eso es la base favorita para imágenes pequeñas.",
              "Docker Hub · alpine", "https://hub.docker.com/_/alpine"),
            i(C, "Imágenes con premio (para otros)",
              "En 2018 Docker Hub retiró 17 imágenes que llevaban un minero de criptomonedas oculto. Se habían descargado unos 5 millones de veces. Usa imágenes oficiales o verificadas.",
              "INCIBE-CERT · Docker Hub deletes 17 images", "https://www.incibe.es/en/incibe-cert/publications/cybersecurity-highlights/docker-hub-deletes-17-images-cryptocurrencies-mining-malware"),
        ],
        "ud04-dockerfile": [
            i(S, "Multi-stage desde 2017",
              "Las construcciones multietapa (varios FROM en un Dockerfile) llegaron con Docker 17.05. Permiten compilar en una imagen grande y copiar solo el resultado a una pequeña.",
              "Docker Docs · Multi-stage builds", "https://docs.docker.com/build/building/multi-stage/"),
            i(C, "Una credencial olvidada en una capa",
              "En 2021 atacantes modificaron el script de subida de Codecov y robaron secretos de miles de proyectos. Según Codecov, entraron gracias a una credencial que se podía extraer por un error en el proceso de creación de su imagen Docker.",
              "Codecov · Security update", "https://about.codecov.io/security-update/"),
        ],
        "ud05-datos": [
            i(S, "Capas que se superponen",
              "El driver de almacenamiento overlay2 se apoya en OverlayFS, que entró en el núcleo Linux 3.18 en 2014. Lo que escribes en el contenedor va a una capa que desaparece al borrarlo: por eso existen los volúmenes.",
              "Wikipedia · OverlayFS", "https://en.wikipedia.org/wiki/OverlayFS"),
            i(C, "Los contactos perdidos del Sidekick",
              "En 2009 los usuarios del móvil Sidekick perdieron contactos y fotos que solo estaban en los servidores de Danger, filial de Microsoft, tras un fallo durante una actualización del almacenamiento. Si los datos solo viven en un sitio, no están a salvo.",
              "Wikipedia · 2009 Sidekick data loss", "https://en.wikipedia.org/wiki/2009_Sidekick_data_loss"),
        ],
        "ud06-redes": [
            i(S, "172.17.0.1",
              "Al instalar Docker se crea el puente docker0, normalmente con la red 172.17.0.0/16. Por eso tantos contenedores tienen IP 172.17.0.x.",
              "Docker Docs · Bridge network driver", "https://docs.docker.com/engine/network/drivers/bridge/"),
            i(C, "Docker se salta UFW",
              "Mucha gente descubre que un puerto publicado con -p es accesible aunque el cortafuegos UFW lo bloquee: Docker añade sus propias reglas de iptables. La documentación oficial lo advierte.",
              "Docker Docs · Packet filtering and firewalls", "https://docs.docker.com/engine/network/packet-filtering-firewalls/"),
        ],
        "ud07-compose": [
            i(S, "Compose se llamaba Fig",
              "Docker Compose nació como Fig, una herramienta de la pequeña empresa Orchard. Docker la compró en 2014 y la convirtió en Compose.",
              "InfoQ · Docker acquires Orchard", "https://www.infoq.com/news/2014/07/docker-acquires-orchard"),
            i(C, "Del guion al espacio",
              "Compose V1 (docker-compose, en Python) dejó de recibir actualizaciones en 2023. Compose V2 está escrito en Go y se usa como «docker compose», con espacio. Muchos scripts antiguos tuvieron que cambiar.",
              "Docker Docs · Migrate to Compose V2", "https://docs.docker.com/compose/releases/migrate/"),
        ],
        "ud08-buenas-practicas": [
            i(S, "Docker sin root",
              "Desde Docker 20.10 el modo rootless es estable: el demonio y los contenedores se ejecutan sin privilegios de root, de modo que escapar del contenedor da mucho menos poder.",
              "Docker Docs · Rootless mode", "https://docs.docker.com/engine/security/rootless/"),
            i(C, "El día que Docker Hub puso límites",
              "En noviembre de 2020 Docker Hub empezó a limitar las descargas anónimas. Muchas pipelines de CI que descargaban imágenes en cada ejecución empezaron a fallar. Desde entonces se recomienda autenticarse y cachear imágenes.",
              "Docker Docs · Usage and limits", "https://docs.docker.com/docker-hub/usage/"),
        ],
    },
    "curso-git": {
        "ud01-que-es-git": [
            i(S, "Git se escribió en unos diez días",
              "Linus Torvalds empezó Git en abril de 2005 y, unos diez días después, ya lo usaba para el núcleo Linux. El primer commit de Git, hecho con el propio Git, es del 7 de abril de 2005.",
              "GitHub Blog · Git turns 20: a Q&A with Linus Torvalds", "https://github.blog/open-source/git/git-turns-20-a-qa-with-linus-torvalds/"),
            i(C, "Nació porque se acabó una licencia",
              "De 2002 a 2005 el núcleo Linux usó BitKeeper, un sistema distribuido privativo que se podía usar gratis. En 2005 la empresa retiró ese uso gratuito y la comunidad de Linux decidió crear su propia herramienta: Git.",
              "Pro Git · Una breve historia de Git", "https://git-scm.com/book/es/v2/Inicio---Sobre-el-Control-de-Versiones-Una-breve-historia-de-Git"),
        ],
        "ud02-primeros-commits": [
            i(S, "El hash de tu commit se está jubilando",
              "Los identificadores de commit son resúmenes SHA-1. Como SHA-1 ya no se considera seguro, Git tiene un plan para pasar a SHA-256 y convivir con repositorios antiguos durante la transición.",
              "Git · Hash function transition", "https://git-scm.com/docs/hash-function-transition"),
            i(C, "Dos PDF distintos con la misma huella",
              "En 2017 un equipo de investigadores publicó SHAttered: dos ficheros diferentes con el mismo resumen SHA-1. GitHub empezó a detectar y rechazar contenido con señales de ese ataque, y la detección se incorporó al propio Git.",
              "GitHub Blog · SHA-1 collision detection on GitHub.com", "https://github.blog/news-insights/company-news/sha-1-collision-detection-on-github-com/"),
        ],
        "ud03-historia": [
            i(S, "checkout se partió en dos",
              "Hasta 2019, git checkout servía para cambiar de rama y para recuperar ficheros, y confundía a todo el mundo. Git 2.23 añadió git switch (ramas) y git restore (ficheros) para separar las dos tareas.",
              "GitHub Blog · Highlights from Git 2.23", "https://github.blog/open-source/git/highlights-from-git-2-23/"),
            i(C, "186 repositorios rebobinados de golpe",
              "En noviembre de 2013 un complemento mal configurado de un desarrollador de Jenkins hizo push forzado de copias antiguas de 186 repositorios y dejó commits recientes sin rama. Se recuperaron gracias a los clones al día de otros desarrolladores y al soporte de GitHub.",
              "Jenkins · Summary report: git repository disruption incident of Nov 10th", "https://www.jenkins.io/blog/2013/11/25/summary-report-git-repository-disruption-incident-of-nov-10th/"),
        ],
        "ud04-ramas": [
            i(S, "De master a main",
              "Desde el 1 de octubre de 2020, los repositorios nuevos de GitHub se crean con la rama principal llamada main en lugar de master. Los repositorios existentes no cambiaron, y cada cuenta puede elegir otro nombre.",
              "GitHub Changelog · The default branch for newly-created repositories is now main", "https://github.blog/changelog/2020-10-01-the-default-branch-for-newly-created-repositories-is-now-main/"),
            i(C, "Windows, en ramas",
              "En 2017 Microsoft pasó el código de Windows a Git: unos 3,5 millones de ficheros y 300 GB, con 4.352 ramas de trabajo activas y más de 8.000 push al día. Tuvo que crear un sistema de ficheros virtual (GVFS) para que Git aguantara.",
              "Microsoft DevBlogs · The largest Git repo on the planet", "https://devblogs.microsoft.com/bharry/the-largest-git-repo-on-the-planet/"),
        ],
        "ud05-remotos": [
            i(S, "GitHub ya no acepta tu contraseña",
              "Desde el 13 de agosto de 2021, GitHub no admite la contraseña de la cuenta para operaciones de Git. Hay que usar un token, una clave SSH o un gestor de credenciales.",
              "GitHub Changelog · Git password authentication is shutting down", "https://github.blog/changelog/2021-08-12-git-password-authentication-is-shutting-down/"),
            i(C, "Código guardado en el Ártico",
              "El 2 de febrero de 2020 GitHub tomó una foto de todos los repositorios públicos activos y guardó 21 TB en 186 bobinas de película en una antigua mina de Svalbard (Noruega), bajo el permafrost, pensada para durar mil años.",
              "GitHub Blog · GitHub Archive Program: the journey to the Arctic", "https://github.blog/news-insights/company-news/github-archive-program-the-journey-of-the-worlds-open-source-code-to-the-arctic/"),
        ],
        "ud06-equipo": [
            i(S, "GitHub Flow tiene fecha",
              "Scott Chacon describió GitHub Flow en agosto de 2011, cuando GitHub tenía unas 35 personas y publicaba varias veces al día: main siempre desplegable, una rama por cambio y una pull request para revisarlo.",
              "Scott Chacon · GitHub Flow", "https://scottchacon.com/2011/08/31/github-flow/"),
            i(C, "La puerta trasera que llegó por la confianza",
              "Durante más de dos años, alguien que firmaba como «Jia Tan» se ganó la confianza del proyecto XZ Utils hasta poder publicar versiones con una puerta trasera (CVE-2024-3094). La descubrió en marzo de 2024 Andres Freund al notar que SSH gastaba demasiada CPU.",
              "Wikipedia · XZ Utils backdoor", "https://en.wikipedia.org/wiki/XZ_Utils_backdoor"),
        ],
        "ud07-reescribir": [
            i(S, "El reflog caduca",
              "Por defecto Git guarda 90 días las entradas del reflog, pero solo 30 las de commits que ya no están en ninguna rama. Pasado ese tiempo, la limpieza automática puede borrarlos para siempre.",
              "Git · git-reflog", "https://git-scm.com/docs/git-reflog"),
            i(C, "Prohibido forzar en master",
              "En 2014 alguien hizo por error un push forzado de una rama sobre master en el repositorio de Chef, y todas las pull requests abiertas se llenaron de cambios ajenos. Tras deshacerlo, el equipo pidió a GitHub bloquear los push forzados en la rama principal de sus 221 repositorios.",
              "Chef Blog · Chef Client repo force push to master: post-mortem follow-up", "https://www.chef.io/blog/2014/12/08/chef-client-repo-force-push-to-master-post-mortem-followup/"),
        ],
        "ud08-herramientas": [
            i(S, "Semver lo escribió un fundador de GitHub",
              "La especificación de versionado semántico (MAYOR.MENOR.PARCHE) la escribió Tom Preston-Werner, cofundador de GitHub e inventor de Gravatar.",
              "semver.org · Semantic Versioning 2.0.0", "https://semver.org/"),
            i(C, "Un clon que ejecutaba código",
              "En mayo de 2024 se corrigió CVE-2024-32002: un repositorio con submódulos preparado a propósito podía colocar un hook en .git y ejecutarlo durante el propio git clone, antes de que pudieras revisar nada. Mantener Git actualizado importa.",
              "Ubuntu Security · CVE-2024-32002", "https://ubuntu.com/security/CVE-2024-32002"),
        ],
        "ud09-buenas-practicas": [
            i(S, "El autor de Git Flow recomienda algo más simple",
              "Vincent Driessen publicó Git Flow en 2010. En 2020 añadió una nota: si tu equipo hace entrega continua, mejor un flujo mucho más sencillo como GitHub Flow; Git Flow encaja en software con versiones explícitas.",
              "nvie.com · A successful Git branching model", "https://nvie.com/posts/a-successful-git-branching-model/"),
            i(C, "Una clave pública durante cinco años",
              "Una empresa subcontratada subió en 2017 parte del código de la aplicación T-Connect de Toyota a un repositorio público de GitHub, con una clave de acceso dentro. Estuvo visible hasta septiembre de 2022 y daba acceso a datos de unos 296.000 clientes.",
              "GitGuardian · Toyota exposed a secret key on GitHub for five years", "https://blog.gitguardian.com/toyota-accidently-exposed-a-secret-key-publicly-on-github-for-five-years/"),
        ],
    },
    "curso-kubernetes": {
        "ud01-que-es-kubernetes": [
            i(S, "El timonel de siete radios",
              "Kubernetes significa «timonel» en griego, y K8s abrevia las 8 letras del medio. El timón del logo tiene siete radios en homenaje a su nombre en clave interno, «Project Seven».",
              "Wikipedia · Kubernetes", "https://es.wikipedia.org/wiki/Kubernetes"),
            i(C, "Borg, el abuelo de Kubernetes",
              "Google gestionó durante más de una década sus servicios con un sistema interno llamado Borg. En 2015 publicó cómo funcionaba, y muchas ideas de Kubernetes (pods, etiquetas, planificador) vienen de ahí.",
              "Google Research · Large-scale cluster management at Google with Borg", "https://research.google/pubs/large-scale-cluster-management-at-google-with-borg/"),
            i(S, "¿Por qué K8s?",
              "Es un numerónimo: entre la «K» y la «s» de Kubernetes hay ocho letras. Lo mismo pasa con i18n (internationalization) o a11y (accessibility).",
              "kubernetes.io · Overview", "https://kubernetes.io/docs/concepts/overview/"),
            i(C, "Un clúster de 7 500 nodos para entrenar IA",
              "OpenAI contó en 2021 cómo había escalado un único clúster de Kubernetes hasta 7 500 nodos para entrenar modelos como GPT-3, CLIP o DALL·E. Para llegar ahí tuvo que ajustar etcd, el servidor de API y la monitorización.",
              "OpenAI · Scaling Kubernetes to 7,500 nodes", "https://openai.com/index/scaling-kubernetes-to-7500-nodes/"),
        ],
        "ud02-pods": [
            i(S, "Un pod es una manada de ballenas",
              "En inglés «pod» es un grupo de ballenas: un guiño a la ballena de Docker. Igual que una manada, un pod agrupa uno o varios contenedores que viven juntos y comparten red.",
              "Kubernetes Docs · Pods", "https://kubernetes.io/docs/concepts/workloads/pods/"),
            i(C, "Pokémon GO",
              "En 2016 Pokémon GO funcionaba sobre Google Kubernetes Engine. El tráfico del lanzamiento fue unas 50 veces mayor que el previsto y el clúster tuvo que crecer sobre la marcha.",
              "Google Cloud Blog · Bringing Pokémon GO to life", "https://cloud.google.com/blog/products/containers-kubernetes/bringing-pokemon-go-to-life-on-google-cloud"),
            i(S, "En cada pod hay un contenedor que no hace nada",
              "Cada pod arranca un contenedor mínimo, «pause», que solo crea y mantiene los espacios de nombres (red, IPC…) que comparten los demás contenedores del pod. Por eso todos los contenedores de un pod tienen la misma IP y se hablan por localhost.",
              "Ian Lewis · The Almighty Pause Container", "https://www.ianlewis.org/en/almighty-pause-container"),
            i(C, "El CERN analiza el LHC con Kubernetes",
              "El CERN, que genera petabytes de datos con el Gran Colisionador de Hadrones, usa Kubernetes para lanzar sus trabajos de análisis: aprovisionar un nuevo clúster pasó de horas a minutos y puede añadir capacidad en la nube pública cuando la necesita.",
              "kubernetes.io · Case study: CERN", "https://kubernetes.io/case-studies/cern/"),
        ],
        "ud03-deployments": [
            i(S, "Despliegues canario",
              "El nombre viene de los mineros, que bajaban un canario a la mina para detectar gases: si el pájaro enfermaba, salían. Un despliegue canario envía la versión nueva a unos pocos usuarios primero.",
              "Wikipedia · Sentinel species", "https://en.wikipedia.org/wiki/Sentinel_species"),
            i(C, "440 millones en 45 minutos",
              "En 2012 Knight Capital desplegó a mano código nuevo en 7 de sus 8 servidores. El octavo reactivó una función antigua que lanzó millones de órdenes de bolsa por error. Perdió 440 millones de dólares en 45 minutos.",
              "Wikipedia · Knight Capital Group", "https://en.wikipedia.org/wiki/Knight_Capital_Group"),
            i(S, "Un Deployment recuerda 10 versiones",
              "Cada vez que cambias la plantilla de un Deployment se crea un ReplicaSet nuevo y el anterior se queda con 0 réplicas. Por defecto se guardan 10 (.spec.revisionHistoryLimit): son las versiones a las que puedes volver con kubectl rollout undo.",
              "kubernetes.io · Deployments", "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/"),
            i(C, "Un cambio a todo el planeta a la vez",
              "El 12 de junio de 2025 una política con campos vacíos se replicó en segundos a todas las regiones de Google Cloud y provocó un fallo en Service Control que tumbó durante horas servicios de Google y de sus clientes. El código nuevo no estaba tras un feature flag ni se desplegó de forma gradual: justo lo que hace un rolling update o un canario.",
              "Google Cloud Service Health · Incident report (jun. 2025)", "https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW"),
        ],
        "ud04-services": [
            i(S, "Cada Service tiene nombre DNS",
              "Dentro del clúster un Service se encuentra como nombre.espacio.svc.cluster.local. Desde Kubernetes 1.13, CoreDNS es el DNS por defecto que resuelve esos nombres.",
              "Kubernetes Docs · DNS for Services and Pods", "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/"),
            i(C, "Seis horas sin Facebook",
              "El 4 de octubre de 2021 un cambio de configuración retiró las rutas BGP de los servidores DNS de Facebook. Facebook, Instagram y WhatsApp desaparecieron de Internet unas seis horas. Sin nombres que resolver, nadie encuentra el servicio.",
              "Engineering at Meta · Outage details", "https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/"),
            i(S, "Los NodePort viven entre 30000 y 32767",
              "Si no eliges puerto, un Service de tipo NodePort recibe uno del rango 30000-32767, que se puede cambiar con la opción --service-node-port-range del servidor de API. Así no choca con los puertos habituales de los nodos.",
              "kubernetes.io · Service", "https://kubernetes.io/docs/concepts/services-networking/service/"),
            i(C, "Monzo: un banco caído por el descubrimiento de servicios",
              "En octubre de 2017 el banco británico Monzo se quedó sin pagos. Un fallo de Kubernetes impidió que linkerd (su malla de servicios) supiera dónde estaban los pods y, al reiniciarlo, una incompatibilidad de versiones extendió el problema a toda la plataforma. Lo contaron en abierto en la KubeCon de 2018.",
              "InfoQ · Monzo Outage Post Mortem", "https://www.infoq.com/news/2017/11/Monzo-Outage-Post-Mortem"),
        ],
        "ud05-configuracion": [
            i(S, "Un Secret no está cifrado",
              "Por defecto un Secret de Kubernetes solo está codificado en base64, que cualquiera puede decodificar. Para protegerlo de verdad hay que cifrarlo en etcd y limitar quién puede leerlo con RBAC.",
              "Kubernetes Docs · Secrets", "https://kubernetes.io/docs/concepts/configuration/secret/"),
            i(C, "La consola de Tesla",
              "En 2018 investigadores de RedLock encontraron una consola de Kubernetes de Tesla sin contraseña. Dentro había credenciales de AWS, y alguien ya las usaba para minar criptomonedas.",
              "CNBC · Hackers hijack Tesla's cloud", "https://www.cnbc.com/2018/02/21/hackers-hijack-teslas-cloud-system-to-mine-cryptocurrency-redlock.html"),
            i(S, "Un ConfigMap no pasa de 1 MiB",
              "Los datos de un ConfigMap no pueden superar 1 MiB, porque se guardan en etcd junto al resto del estado del clúster. Para ficheros grandes hay que montar un volumen o usar un almacén externo.",
              "kubernetes.io · ConfigMaps", "https://kubernetes.io/docs/concepts/configuration/configmap/"),
            i(C, "Codecov y las variables de entorno",
              "En 2021 unos atacantes modificaron el script de subida de Codecov que miles de proyectos ejecutaban en su integración continua. Durante dos meses envió a un servidor ajeno las variables de entorno de cada ejecución, con tokens y claves dentro. Por eso los secretos se limitan a lo que cada proceso necesita y se rotan.",
              "Codecov · Security update (abril 2021)", "https://about.codecov.io/security-update/"),
        ],
        "ud06-almacenamiento": [
            i(S, "StatefulSet se llamaba PetSet",
              "Hasta Kubernetes 1.5 (2016) el objeto para aplicaciones con estado se llamaba PetSet, de «mascota»: pods con nombre propio que no se sustituyen a la ligera, como una base de datos.",
              "Kubernetes Blog · StatefulSet", "https://kubernetes.io/blog/2016/12/statefulset-run-scale-stateful-applications-in-kubernetes/"),
            i(C, "Mascotas o ganado",
              "La metáfora «pets vs cattle» (servidores mascota, que se cuidan uno a uno, frente a ganado, que se sustituye) la popularizó Randy Bias a partir de una charla de Bill Baker. Los volúmenes persistentes existen para que los datos sobrevivan aunque el pod sea «ganado».",
              "Cloudscaling · The history of pets vs cattle", "https://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/"),
            i(S, "Borrar el PVC puede borrar el disco",
              "Los volúmenes creados de forma dinámica por una StorageClass heredan su reclaimPolicy, que por defecto es Delete: al borrar el PersistentVolumeClaim se borra también el disco. Para datos importantes conviene Retain.",
              "kubernetes.io · Persistent Volumes", "https://kubernetes.io/docs/concepts/storage/persistent-volumes/"),
            i(C, "Zalando y cientos de PostgreSQL en Kubernetes",
              "La tienda online Zalando publicó como software libre su operador de PostgreSQL, que crea clústeres con réplicas, copias y conmutación por error a partir de un manifiesto. Lo usa para gestionar sus propias bases de datos dentro de Kubernetes.",
              "GitHub · zalando/postgres-operator", "https://github.com/zalando/postgres-operator"),
        ],
        "ud07-ingress": [
            i(S, "Gateway API, el sucesor de Ingress",
              "En octubre de 2023 la Gateway API llegó a su versión 1.0. Separa responsabilidades (quien gestiona la infraestructura y quien publica rutas) y es la evolución oficial de Ingress.",
              "Kubernetes Blog · Gateway API v1.0", "https://kubernetes.io/blog/2023/10/31/gateway-api-ga/"),
            i(C, "IngressNightmare",
              "En marzo de 2025 se publicó CVE-2025-1974, una vulnerabilidad crítica (9,8) del controlador ingress-nginx que permitía ejecutar código y leer los Secrets de todo el clúster. Miles de clústeres expuestos tuvieron que actualizar con urgencia.",
              "Kubernetes Blog · ingress-nginx CVE-2025-1974", "https://kubernetes.io/blog/2025/03/24/ingress-nginx-cve-2025-1974/"),
            i(S, "Ingress NGINX se jubila",
              "En noviembre de 2025 Kubernetes anunció la retirada del controlador Ingress NGINX, uno de los más usados: mantenimiento mínimo hasta marzo de 2026 y después ni parches de seguridad. La recomendación es migrar a Gateway API o a otro controlador.",
              "kubernetes.io · Ingress NGINX Retirement", "https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/"),
            i(C, "Let's Encrypt revoca 3 millones de certificados",
              "En marzo de 2020 Let's Encrypt descubrió un fallo al comprobar los registros CAA y tuvo que revocar unos 3 millones de certificados en pocos días. Quien usaba renovación automática (como cert-manager en un Ingress) apenas lo notó; quien los renovaba a mano tuvo prisas.",
              "Let's Encrypt · 2020.02.29 CAA Rechecking Bug", "https://community.letsencrypt.org/t/2020-02-29-caa-rechecking-bug/114591"),
        ],
        "ud08-salud-recursos": [
            i(S, "¿Por qué el código 137?",
              "Cuando un contenedor supera su límite de memoria el núcleo lo mata con SIGKILL (señal 9), y el código de salida es 128 + 9 = 137. Por eso «OOMKilled» y «137» van siempre juntos.",
              "Kubernetes Docs · Assign memory resources", "https://kubernetes.io/docs/tasks/configure-pod-container/assign-memory-resource/"),
            i(C, "Una expresión regular al 100 % de CPU",
              "El 2 de julio de 2019 una regla con una expresión regular mal escrita disparó al 100 % la CPU de los servidores de Cloudflare en todo el mundo durante 27 minutos. Los límites y las sondas existen para contener estos fallos.",
              "Cloudflare Blog · Details of the July 2, 2019 outage", "https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/"),
            i(S, "Primero se desaloja a los BestEffort",
              "Según sus requests y limits, cada pod tiene una clase de calidad de servicio: Guaranteed, Burstable o BestEffort. Cuando un nodo se queda sin recursos, Kubernetes desaloja primero los BestEffort (sin requests ni limits), luego los Burstable.",
              "kubernetes.io · Pod Quality of Service Classes", "https://kubernetes.io/docs/concepts/workloads/pods/pod-qos/"),
            i(C, "Una actualización de systemd apagó Datadog",
              "El 8 de marzo de 2023 una actualización de seguridad de systemd se instaló sola en decenas de miles de nodos de Datadog. Al reiniciarse la red se borraron las rutas que necesitaba Cilium, la red de sus clústeres de Kubernetes, y la plataforma tardó más de un día en recuperarse.",
              "Datadog · 2023-03-08 Incident", "https://www.datadoghq.com/blog/2023-03-08-multiregion-infrastructure-connectivity-issue/"),
        ],
        "ud09-helm-buenas-practicas": [
            i(S, "Helm 3 eliminó Tiller",
              "Helm nació en 2015 en un hackathon de la empresa Deis. Helm 2 necesitaba Tiller, un componente dentro del clúster con muchos permisos; Helm 3 (2019) lo eliminó, sobre todo por seguridad.",
              "Helm Blog · Helm 3 released", "https://helm.sh/blog/helm-3-released/"),
            i(C, "El día de Pi que se cayó Reddit",
              "El 14 de marzo de 2023 Reddit estuvo caído más de cinco horas tras actualizar Kubernetes a la 1.24: una etiqueta de nodo había cambiado de nombre y una configuración antigua dejó de funcionar. Prueba las actualizaciones en un entorno de pruebas.",
              "r/RedditEng · You broke Reddit: the Pi-Day outage", "https://www.reddit.com/r/RedditEng/comments/11xx5o0/you_broke_reddit_the_piday_outage/"),
            i(S, "Helm nació en 2015",
              "Helm nació el 15 de octubre de 2015 en la empresa Deis y se presentó en la primera KubeCon, en San Francisco. Su nombre sigue la metáfora náutica de Kubernetes: el timón con el que se maneja el barco.",
              "Helm blog · A History of Helm", "https://helm.sh/blog/helm-3-preview-pt1/"),
            i(C, "Spotify borró su clúster de producción (dos veces)",
              "En la KubeCon Europe de 2019 un ingeniero de Spotify contó cómo habían borrado por error casi todos sus clústeres de producción, y dos veces. Casi nadie lo notó porque la plataforma anterior seguía funcionando en paralelo. Después pasaron a describir los clústeres con Terraform y a practicar copias y restauraciones con Velero.",
              "KubeCon EU 2019 · How Spotify Accidentally Deleted All its Kube Clusters (diapositivas)", "https://raw.githack.com/sbueringer/kubecon-slides/master/slides/2019-kubecon-eu/Keynote%20How%20Spotify%20Accidentally%20Deleted%20All%20its%20Kube%20Clusters%20with%20No%20User%20Impact%20-%20David%20Xia,%20Infrastructure%20Engineer,%20Spotify%20-%20KubeCon%20Europe%202019%20Keynote%20-%20David%20Xia%20-%20How%20Spotify%20Accidentally%20Deleted%20All%20Its%20Kube%20Clusters%20with%20No%20User%20Impac.pdf"),
        ],
        "ud10-proyecto": [
            i(S, "Un examen de Kubernetes con la terminal abierta",
              "La certificación CKA (Certified Kubernetes Administrator) de la Linux Foundation y la CNCF no es un test: se resuelve en una terminal, arreglando y desplegando cosas en clústeres reales con tiempo limitado. Un proyecto como este es el mejor entrenamiento.",
              "CNCF · Certified Kubernetes Administrator (CKA)", "https://www.cncf.io/training/certification/cka/"),
            i(C, "Una colección de desastres para aprender",
              "Henning Jacobs (Zalando) reunió en k8s.af decenas de informes públicos de fallos con Kubernetes: DNS, límites de CPU, etcd, actualizaciones… Leer cómo fallaron otros es la forma más barata de no repetirlo en tu proyecto.",
              "Kubernetes Failure Stories (k8s.af)", "https://k8s.af/"),
        ],
    },
    "despliegue": {
        "ud01-virtualizacion-ligera": [
            i(S, "Los contenedores son anteriores a Docker",
              "FreeBSD tenía jails en 2000, Solaris sus Zones en 2004 y Linux LXC en 2008. Docker (2013) no inventó los contenedores: los hizo fáciles de usar.",
              "Wikipedia · LXC", "https://es.wikipedia.org/wiki/LXC"),
            i(C, "Máquinas virtuales que arrancan en milisegundos",
              "AWS creó Firecracker (2018) para su servicio Lambda: microVM que arrancan en unos 125 ms y combinan el aislamiento de una máquina virtual con la ligereza de un contenedor.",
              "Firecracker", "https://firecracker-microvm.github.io/"),
        ],
        "ud02-motores-contenedores": [
            i(S, "Un estándar para todos",
              "En 2015 Docker, CoreOS, Google y otras empresas crearon la Open Container Initiative (OCI) para estandarizar el formato de las imágenes y del runtime. Por eso una imagen creada con Docker funciona en Podman o containerd.",
              "Open Container Initiative · About", "https://opencontainers.org/about/overview/"),
            i(C, "«Don't panic»: Kubernetes deja Docker",
              "En 2020 Kubernetes anunció que retiraría dockershim, y en la versión 1.24 (2022) dejó de usar Docker como runtime. Las imágenes siguieron funcionando igual gracias a OCI, pero muchos administradores tuvieron que cambiar a containerd o CRI-O.",
              "Kubernetes Blog · Don't panic: Kubernetes and Docker", "https://kubernetes.io/blog/2020/12/02/dont-panic-kubernetes-and-docker/"),
        ],
        "ud03-kubernetes": [
            i(S, "Kubernetes se regaló",
              "Google publicó Kubernetes como código abierto en 2014 y, al sacar la versión 1.0 en 2015, lo donó a la recién creada Cloud Native Computing Foundation (CNCF).",
              "Wikipedia · Kubernetes", "https://es.wikipedia.org/wiki/Kubernetes"),
            i(C, "Spotify se pasa a Kubernetes",
              "Spotify tenía su propio orquestador, Helios. Entre 2018 y 2019 migró a Kubernetes y, según cuenta, mejoró el aprovechamiento de las máquinas y redujo el tiempo de crear un servicio nuevo de horas a minutos.",
              "Kubernetes · Case study Spotify", "https://kubernetes.io/case-studies/spotify/"),
        ],
        "ud04-redes-almacenamiento": [
            i(S, "Ceph empezó en una tesis",
              "Ceph, el almacenamiento distribuido más usado con Kubernetes (por ejemplo con Rook), nació de la tesis doctoral de Sage Weil en la Universidad de California en Santa Cruz (2007).",
              "Wikipedia · Ceph", "https://es.wikipedia.org/wiki/Ceph"),
            i(C, "El lunes que Slack no arrancó",
              "El 4 de enero de 2021, primer día laborable del año, Slack se cayó: el pico de tráfico saturó los Transit Gateway de AWS que conectaban sus redes y el autoescalado no pudo reaccionar a tiempo.",
              "Slack Engineering · Slack's outage on January 4th 2021", "https://slack.engineering/slacks-outage-on-january-4th-2021/"),
        ],
        "ud05-seguridad-monitorizacion": [
            i(S, "Prometheus salió de SoundCloud",
              "Prometheus lo crearon ingenieros de SoundCloud en 2012, inspirados en Borgmon, el sistema de monitorización de Google. Fue el segundo proyecto en graduarse en la CNCF, después de Kubernetes.",
              "Prometheus · Overview", "https://prometheus.io/docs/introduction/overview/"),
            i(C, "Log4Shell",
              "En diciembre de 2021 apareció Log4Shell (CVE-2021-44228), un fallo en la biblioteca de logs de Java Log4j que permitía ejecutar código con solo escribir un texto. Escanear las imágenes de contenedor permitió saber en horas qué servicios eran vulnerables.",
              "Wikipedia · Log4Shell", "https://es.wikipedia.org/wiki/Log4Shell"),
        ],
    },
    "mantenimiento": {
        "ud01-monitorizacion-alarmas": [
            i(S, "Las cuatro señales doradas",
              "El libro de SRE de Google resume qué vigilar en cualquier servicio: latencia, tráfico, errores y saturación. Si solo puedes medir cuatro cosas, que sean esas.",
              "Google SRE Book · Monitoring distributed systems", "https://sre.google/sre-book/monitoring-distributed-systems/"),
            i(C, "Fastly: detectado en un minuto",
              "El 8 de junio de 2021 un cliente de Fastly cambió una configuración válida que activó un fallo latente: el 85 % de su red devolvió errores y cayeron webs de medios y gobiernos. La monitorización lo detectó en un minuto y en 49 estaba resuelto.",
              "Fastly · Summary of June 8 outage", "https://www.fastly.com/blog/summary-of-june-8-outage"),
        ],
        "ud02-validacion-sistema": [
            i(S, "Pruebas de humo",
              "El nombre viene del hardware: enciendes el aparato y miras si sale humo. En software es la prueba rápida que confirma que lo básico funciona antes de seguir validando.",
              "Wikipedia · Smoke testing (software)", "https://en.wikipedia.org/wiki/Smoke_testing_(software)"),
            i(C, "Una actualización y 8,5 millones de pantallas azules",
              "El 19 de julio de 2024 una actualización de contenido de CrowdStrike bloqueó unos 8,5 millones de equipos Windows: aeropuertos, bancos y hospitales. Se publicó para todos a la vez, sin validación escalonada.",
              "TechCrunch · Microsoft says 8.5M devices affected", "https://techcrunch.com/2024/07/20/microsoft-says-8-5m-windows-devices-were-affected-by-crowdstrike-outage/"),
        ],
        "ud03-extraccion-datos": [
            i(S, "syslog nació con el correo",
              "Eric Allman creó syslog en los años 80 como parte del servidor de correo Sendmail. Acabó siendo el estándar de registro en Unix y redes.",
              "Wikipedia · Syslog", "https://es.wikipedia.org/wiki/Syslog"),
            i(C, "Una sonda perdida por las unidades",
              "En 1999 la NASA perdió la Mars Climate Orbiter porque un equipo entregaba datos en libras-fuerza y otro los esperaba en newtons. Al extraer y pasar datos entre sistemas, el formato y las unidades importan.",
              "Wikipedia · Mars Climate Orbiter", "https://es.wikipedia.org/wiki/Mars_Climate_Orbiter"),
        ],
        "ud04-backup-actualizaciones": [
            i(S, "El martes de parches",
              "Desde 2003 Microsoft publica sus actualizaciones de seguridad el segundo martes de cada mes («Patch Tuesday»), para que los administradores puedan planificarlas.",
              "Wikipedia · Patch Tuesday", "https://es.wikipedia.org/wiki/Patch_Tuesday"),
            i(C, "Dos semanas para restaurar",
              "En abril de 2022 un script de mantenimiento de Atlassian borró por error los sitios de 775 clientes. Tenían copias, pero restaurarlas una a una llevó hasta 14 días. Una copia que no sabes restaurar rápido no basta.",
              "Atlassian · Post-incident review April 2022", "https://www.atlassian.com/engineering/post-incident-review-april-2022-outage"),
        ],
        "ud05-terminacion": [
            i(S, "30 segundos para despedirse",
              "Al parar un pod, Kubernetes le envía SIGTERM y espera 30 segundos por defecto (terminationGracePeriodSeconds) antes de forzar con SIGKILL. Ese tiempo sirve para cerrar conexiones y guardar el estado.",
              "Kubernetes Docs · Pod termination", "https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination"),
            i(C, "El cierre de Google+",
              "Google cerró la versión para consumidores de Google+ en abril de 2019 y adelantó la fecha tras descubrir un fallo de su API que exponía datos de millones de usuarios. Dar de baja un servicio también se planifica: avisos, exportación de datos y borrado.",
              "Wikipedia · Google+", "https://es.wikipedia.org/wiki/Google%2B"),
        ],
    },
    "bbdd-nube": {
        "ud01-seleccion-almacenamiento": [
            i(S, "S3 cumple 20 años",
              "Amazon S3 se abrió al público el 14 de marzo de 2006 y fue de los primeros servicios de AWS. Hoy guarda cientos de billones de objetos.",
              "Wikipedia · Amazon S3", "https://en.wikipedia.org/wiki/Amazon_S3"),
            i(C, "Estadísticas reales de discos que fallan",
              "Backblaze publica cada trimestre la tasa de fallos de los cientos de miles de discos de sus centros de datos, por modelo. Son datos reales para decidir qué almacenamiento comprar.",
              "Backblaze · Hard drive test data", "https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data"),
        ],
        "ud02-almacenamiento-objetos": [
            i(S, "Once nueves",
              "AWS diseña S3 para una durabilidad del 99,999999999 % («once nueves»): si guardas 10 millones de objetos, de media perderías uno cada 10 000 años.",
              "AWS · S3 storage classes", "https://aws.amazon.com/s3/storage-classes/"),
            i(C, "Un error al teclear tumbó media Internet",
              "El 28 de febrero de 2017 un técnico de AWS escribió mal un comando y retiró más servidores de S3 de los previstos en us-east-1. Durante unas cuatro horas fallaron miles de webs y servicios que dependían de esa región.",
              "AWS · Summary of the Amazon S3 service disruption", "https://aws.amazon.com/message/41926/"),
        ],
        "ud03-bloques-ficheros": [
            i(S, "NFS tiene 40 años",
              "Sun Microsystems creó NFS en 1984 para compartir ficheros por red como si fueran locales. Los servicios de ficheros en la nube (EFS, Azure Files, Filestore) siguen hablando NFS o SMB.",
              "Wikipedia · Network File System", "https://es.wikipedia.org/wiki/Network_File_System"),
            i(C, "Volúmenes atascados en us-east-1",
              "En abril de 2011 un cambio de red mal hecho provocó que miles de volúmenes EBS de AWS se quedaran bloqueados en us-east-1. Reddit, Quora y otros estuvieron caídos durante horas o días.",
              "AWS · Summary of the EC2 and EBS service event", "https://aws.amazon.com/message/65648/"),
        ],
        "ud04-bases-datos": [
            i(S, "Bases de datos sin servidor que cuidar",
              "Amazon RDS apareció en 2009 y Aurora en 2014. Con un servicio administrado el proveedor se ocupa de parches, copias y réplicas; tú te ocupas del diseño y las consultas.",
              "Wikipedia · Amazon RDS", "https://en.wikipedia.org/wiki/Amazon_Relational_Database_Service"),
            i(C, "Amazon apaga su último Oracle",
              "En 2019 la parte de comercio de Amazon terminó de migrar unas 7500 bases de datos Oracle (75 petabytes) a servicios de AWS como Aurora y DynamoDB.",
              "AWS News Blog · Amazon turned off its final Oracle database", "https://aws.amazon.com/blogs/aws/migration-complete-amazons-consumer-business-just-turned-off-its-final-oracle-database/"),
        ],
        "ud05-transferencia-sincronizacion": [
            i(S, "Un camión con 100 petabytes",
              "AWS Snowmobile era un contenedor de 14 metros en un camión que transportaba hasta 100 PB de datos. A veces la carretera es más rápida que la fibra. AWS lo retiró en 2024.",
              "AWS News Blog · AWS Snowmobile", "https://aws.amazon.com/blogs/aws/aws-snowmobile-move-exabytes-of-data-to-the-cloud-in-weeks/"),
            i(C, "La foto del agujero negro viajó en avión",
              "Para la primera imagen de un agujero negro (2019), el Event Horizon Telescope reunió unos 5 petabytes. Era más rápido enviar los discos duros en avión que mandar los datos por Internet.",
              "Wikipedia · Event Horizon Telescope", "https://es.wikipedia.org/wiki/Event_Horizon_Telescope"),
        ],
        "ud06-nube-hibrida": [
            i(S, "La nube en tu propio centro de datos",
              "Con AWS Outposts (2019), Azure Stack o Google Distributed Cloud el proveedor instala su hardware en tu centro de datos y lo gestionas con las mismas herramientas que la nube pública.",
              "AWS · Outposts", "https://aws.amazon.com/outposts/"),
            i(C, "Dropbox se va (en parte) de AWS",
              "En 2016 Dropbox pasó cerca del 90 % de los datos de sus usuarios de Amazon S3 a su propia infraestructura, Magic Pocket, y siguió usando AWS para otras partes. Es un ejemplo real de modelo híbrido.",
              "Dropbox Tech · Magic Pocket infrastructure", "https://dropbox.tech/infrastructure/magic-pocket-infrastructure"),
        ],
        "ud07-analitica-olap": [
            i(S, "OLAP lo bautizó Codd",
              "El término OLAP (procesamiento analítico en línea) lo acuñó Codd en 1993, el mismo que inventó el modelo relacional, para distinguir el análisis del día a día transaccional (OLTP).",
              "Wikipedia · OLAP", "https://es.wikipedia.org/wiki/OLAP"),
            i(C, "Pop-Tarts antes de un huracán",
              "Analizando el historial de ventas, Walmart descubrió que antes de un huracán no solo se vendían linternas: las Pop-Tarts de fresa multiplicaban por siete sus ventas. Lo contó The New York Times en 2004.",
              "The New York Times · What Wal-Mart knows about customers' habits", "https://www.nytimes.com/2004/11/14/business/yourmoney/what-walmart-knows-about-customers-habits.html"),
        ],
    },
    "digitalizacion": {
        "ud01": [
            i(S, "«Industria 4.0» nació en una feria",
              "El término se presentó en la feria de Hannover de 2011 como parte de una estrategia del Gobierno alemán para digitalizar sus fábricas.",
              "Wikipedia · Industria 4.0", "https://es.wikipedia.org/wiki/Industria_4.0"),
            i(C, "Kodak inventó la cámara digital",
              "Un ingeniero de Kodak, Steven Sasson, construyó la primera cámara digital en 1975. La empresa no apostó por ella para no perjudicar su negocio de carretes y en 2012 se declaró en quiebra.",
              "Wikipedia · Kodak", "https://es.wikipedia.org/wiki/Kodak"),
        ],
        "ud02": [
            i(S, "El primer objeto conectado fue una máquina de refrescos",
              "En 1982 estudiantes de la Universidad Carnegie Mellon conectaron su máquina de Coca-Cola a la red ARPANET para saber desde su despacho si quedaban latas frías. Se considera el primer dispositivo del Internet de las cosas.",
              "IBM · The story of the first IoT device", "https://www.ibm.com/think/topics/iot-first-device"),
            i(C, "Apolo 13 y el primer gemelo digital",
              "Cuando el Apolo 13 sufrió una explosión en 1970, la NASA usó en tierra simuladores sincronizados con los datos de la nave para ensayar cómo traer a los astronautas de vuelta. Se considera un precursor del gemelo digital.",
              "Siemens · Apollo 13: the first digital twin", "https://blogs.sw.siemens.com/simcenter/apollo-13-the-first-digital-twin/"),
        ],
        "ud03": [
            i(S, "¿Quién dijo «cloud computing»?",
              "Según MIT Technology Review, la expresión aparece ya en un documento interno de Compaq de 1996. El nombre viene del dibujo de una nube con que se representaba Internet en los esquemas de red.",
              "MIT Technology Review · Who coined cloud computing?", "https://www.technologyreview.com/2011/10/31/257406/who-coined-cloud-computing/"),
            i(C, "Netflix se muda a la nube",
              "Tras una corrupción de su base de datos en 2008 que paró los envíos de DVD tres días, Netflix decidió migrar a AWS. Terminó en enero de 2016, siete años después.",
              "Netflix · Completing the Netflix cloud migration", "https://about.netflix.com/en/news/completing-the-netflix-cloud-migration"),
        ],
        "ud04": [
            i(S, "La IA tiene fecha de nacimiento",
              "El término «inteligencia artificial» aparece en la propuesta de John McCarthy y otros para un taller de verano en Dartmouth College en 1956, considerado el nacimiento del campo.",
              "Wikipedia · Conferencia de Dartmouth", "https://es.wikipedia.org/wiki/Conferencia_de_Dartmouth"),
            i(C, "Un Nobel para una IA",
              "AlphaFold, de Google DeepMind, predice la forma 3D de las proteínas. En 2024 sus creadores Demis Hassabis y John Jumper compartieron el Premio Nobel de Química con David Baker.",
              "NobelPrize.org · Chemistry 2024", "https://www.nobelprize.org/prizes/chemistry/2024/summary/"),
        ],
        "ud05": [
            i(S, "Hadoop es un elefante de peluche",
              "Doug Cutting llamó Hadoop a su sistema de procesamiento distribuido por el elefante de peluche amarillo de su hijo. Por eso el logo es un elefante.",
              "Wikipedia · Apache Hadoop", "https://es.wikipedia.org/wiki/Apache_Hadoop"),
            i(C, "Cuando los macrodatos se equivocan",
              "Google Flu Trends estimaba la gripe a partir de las búsquedas. En la temporada 2012-2013 sobrestimó el pico casi al doble que los datos oficiales y se cerró en 2015. Más datos no siempre es mejor análisis.",
              "Wikipedia · Google Flu Trends", "https://en.wikipedia.org/wiki/Google_Flu_Trends"),
        ],
        "ud06": [
            i(S, "El primer ransomware llegó en disquete",
              "En 1989 se repartieron por correo unos 20 000 disquetes con un supuesto programa sobre el sida. Tras unos reinicios cifraba nombres de archivos y pedía pagar 189 dólares: fue el primer ransomware conocido.",
              "Wikipedia · AIDS (Trojan horse)", "https://en.wikipedia.org/wiki/AIDS_(Trojan_horse)"),
            i(C, "Maersk y el servidor de Ghana",
              "En 2017 el malware NotPetya paralizó a la naviera Maersk, que tuvo que reinstalar unos 45 000 PC y 4000 servidores. Se salvó gracias a un controlador de dominio en Ghana que estaba desconectado por un apagón.",
              "Wired · The untold story of NotPetya", "https://www.wired.com/story/notpetya-cyberattack-ukraine-russia-code-crashed-the-world/"),
        ],
        "ud07": [
            i(S, "La ley de Conway",
              "En 1967 Melvin Conway observó que las organizaciones diseñan sistemas que copian su propia estructura de comunicación. Por eso transformar digitalmente una empresa suele exigir cambiar también cómo se organiza.",
              "Wikipedia · Ley de Conway", "https://es.wikipedia.org/wiki/Ley_de_Conway"),
            i(C, "Estonia, un país digital",
              "Desde 2001 Estonia conecta las bases de datos de su administración con X-Road, una capa segura de intercambio de datos. Casi todos sus trámites públicos se pueden hacer por Internet.",
              "Wikipedia · X-Road", "https://en.wikipedia.org/wiki/X-Road"),
        ],
    },
    "devops": {
        "ud01-metodologias": [
            i(S, "El manifiesto ágil cabe en una página",
              "En 2001, 17 desarrolladores reunidos en una estación de esquí de Utah escribieron el Manifiesto Ágil: cuatro valores y doce principios. DevOps lleva esas ideas también a la operación.",
              "Manifiesto por el Desarrollo Ágil de Software", "https://agilemanifesto.org/iso/es/manifesto.html"),
            i(C, "10 despliegues al día en Flickr",
              "En 2009 John Allspaw y Paul Hammond contaron en la conferencia Velocity cómo Flickr desplegaba más de 10 veces al día gracias a la colaboración entre desarrollo y sistemas. Inspiró a Patrick Debois a organizar las primeras DevOpsDays, de donde viene el nombre.",
              "Wikipedia · DevOps", "https://en.wikipedia.org/wiki/DevOps"),
        ],
        "ud02-infraestructura": [
            i(S, "AWS empezó por necesidad interna",
              "Amazon construyó herramientas para que sus equipos no tuvieran que montar servidores cada vez, y en 2006 empezó a venderlas: primero S3 y después EC2.",
              "Wikipedia · Amazon Web Services", "https://es.wikipedia.org/wiki/Amazon_Web_Services"),
            i(C, "37signals deja la nube",
              "La empresa de Basecamp y HEY sacó sus aplicaciones de la nube pública en 2023 y las llevó a servidores propios. Calcula un ahorro de más de 10 millones de dólares en cinco años. Nube o infraestructura propia depende de cada caso.",
              "DHH · Our cloud-exit savings will now top ten million", "https://world.hey.com/dhh/our-cloud-exit-savings-will-now-top-ten-million-over-five-years-c7d9b5bd"),
        ],
        "ud03-modelos-nube": [
            i(S, "La definición oficial de nube",
              "El NIST de EE. UU. publicó en 2011 una definición de computación en la nube con cinco características, tres modelos de servicio (IaaS, PaaS y SaaS) y cuatro de despliegue. Es la que usan casi todos los libros.",
              "NIST · SP 800-145", "https://csrc.nist.gov/pubs/sp/800/145/final"),
            i(C, "El fin del Heroku gratuito",
              "El 28 de noviembre de 2022 Heroku eliminó sus planes gratuitos. Miles de proyectos de estudiantes y aficionados tuvieron que migrar o pagar: depender de un PaaS significa depender de sus condiciones.",
              "Heroku Blog · Heroku's next chapter", "https://www.heroku.com/blog/next-chapter/"),
        ],
        "ud04-repositorios": [
            i(S, "Adiós a las contraseñas en Git",
              "Desde agosto de 2021 GitHub no acepta contraseñas para operaciones Git: hay que usar tokens o claves SSH.",
              "GitHub Blog · Token authentication requirements", "https://github.blog/2020-12-15-token-authentication-requirements-for-git-operations/"),
            i(C, "11 líneas que rompieron Internet",
              "En 2016 un desarrollador retiró de npm sus paquetes, entre ellos left-pad, de solo 11 líneas. Miles de proyectos, incluidos Babel y React, dejaron de compilar. Controlar de qué repositorios dependes es parte del trabajo.",
              "Wikipedia · npm left-pad incident", "https://en.wikipedia.org/wiki/Npm_left-pad_incident"),
        ],
        "ud05-entornos-codigo": [
            i(S, "Servidores copo de nieve",
              "Martin Fowler llama «snowflake server» al servidor configurado a mano durante años: único, como un copo de nieve, e imposible de reproducir. La infraestructura como código existe para evitarlos.",
              "Martin Fowler · Snowflake server", "https://martinfowler.com/bliki/SnowflakeServer.html"),
            i(C, "Terraform cambia de licencia y nace OpenTofu",
              "En agosto de 2023 HashiCorp cambió la licencia de Terraform a una no libre (BSL). La comunidad creó OpenTofu, un fork libre que hoy mantiene la Linux Foundation.",
              "OpenTofu", "https://opentofu.org/"),
        ],
        "ud06-automatizacion": [
            i(S, "Ansible viene de la ciencia ficción",
              "Ansible toma el nombre del comunicador instantáneo que inventó Ursula K. Le Guin en su novela «El mundo de Rocannon» (1966): un aparato para dar órdenes a distancia al momento.",
              "Wikipedia · Ansible (software)", "https://es.wikipedia.org/wiki/Ansible_(software)"),
            i(C, "Netflix rompe sus servidores a propósito",
              "Desde 2011 Netflix usa Chaos Monkey, un programa que apaga al azar servidores en producción para comprobar que el sistema aguanta. Es el origen de la ingeniería del caos.",
              "Wikipedia · Chaos engineering", "https://en.wikipedia.org/wiki/Chaos_engineering"),
        ],
    },
    "integracion": {
        "ud01-repositorios": [
            i(S, "Git se escribió en unos diez días",
              "En abril de 2005 el núcleo Linux se quedó sin su herramienta de control de versiones, BitKeeper. Linus Torvalds escribió la primera versión de Git en unos días y a los dos meses ya gestionaba el código del kernel.",
              "Wikipedia · Git", "https://es.wikipedia.org/wiki/Git"),
            i(C, "Código guardado mil años en el Ártico",
              "En 2020 GitHub archivó 21 TB de repositorios públicos en película especial dentro de una mina en Svalbard (Noruega), diseñada para durar mil años.",
              "GitHub Archive Program · Arctic Code Vault", "https://archiveprogram.github.com/arctic-vault/"),
        ],
        "ud02-validacion": [
            i(S, "«Lint» es pelusa",
              "Stephen Johnson escribió lint en Bell Labs en 1978 para encontrar errores en programas en C. Le puso el nombre de la pelusa que se queda en la ropa: pequeños fallos que conviene quitar.",
              "Wikipedia · Lint", "https://es.wikipedia.org/wiki/Lint"),
            i(C, "goto fail",
              "En 2014 Apple tuvo que corregir un fallo grave de SSL en iOS y macOS: una línea «goto fail;» duplicada hacía saltar la verificación de certificados. Un linter que avisa de código inalcanzable lo habría detectado.",
              "ImperialViolet · Apple's SSL/TLS bug", "https://www.imperialviolet.org/2014/02/22/applebug.html"),
        ],
        "ud03-pipelines": [
            i(S, "«Integración continua» es de 1991",
              "Grady Booch usó la expresión en 1991, y Extreme Programming la convirtió en práctica a finales de los 90: integrar el trabajo de todos varias veces al día.",
              "Wikipedia · Integración continua", "https://es.wikipedia.org/wiki/Integraci%C3%B3n_continua"),
            i(C, "Una acción de GitHub comprometida",
              "En marzo de 2025 atacantes modificaron la acción tj-actions/changed-files, usada por miles de repositorios, para que imprimiera los secretos de la pipeline en los logs. La CISA recomendó fijar las acciones por su hash de commit.",
              "CISA · Supply chain compromise of tj-actions/changed-files", "https://cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066"),
        ],
        "ud04-artefactos": [
            i(S, "MAYOR.MENOR.PARCHE",
              "El versionado semántico lo propuso Tom Preston-Werner, cofundador de GitHub: subes la versión mayor si rompes compatibilidad, la menor si añades funciones y el parche si solo corriges.",
              "Semantic Versioning", "https://semver.org/lang/es/"),
            i(C, "SolarWinds: el artefacto envenenado",
              "En 2020 atacantes entraron en el sistema de compilación de SolarWinds e insertaron una puerta trasera en las actualizaciones firmadas de su producto Orion. Unos 18 000 clientes descargaron el artefacto infectado.",
              "Dark Reading · 18,000 organizations possibly compromised", "https://www.darkreading.com/attacks-breaches/18000-organizations-possibly-compromised-in-massive-supply-chain-cyberattack-/d/d-id/1339716"),
        ],
        "ud05-rama-estable": [
            i(S, "De master a main",
              "En octubre de 2020 GitHub cambió el nombre por defecto de la rama principal de los repositorios nuevos de master a main.",
              "GitHub · Renaming the default branch", "https://github.com/github/renaming"),
            i(C, "Medio segundo que salvó Linux",
              "En marzo de 2024 el ingeniero Andres Freund notó que SSH tardaba medio segundo más de lo normal. Investigando descubrió una puerta trasera en xz utils que iba a llegar a las versiones estables de varias distribuciones.",
              "Wikipedia · XZ Utils backdoor", "https://en.wikipedia.org/wiki/XZ_Utils_backdoor"),
        ],
        "ud06-comunicacion": [
            i(S, "Postmortems sin culpables",
              "Google describe en su libro de SRE la cultura de postmortem sin culpa (blameless): tras un incidente se busca qué falló en el sistema, no a quién castigar, para que la gente cuente lo que pasó.",
              "Google SRE Book · Postmortem culture", "https://sre.google/sre-book/postmortem-culture/"),
            i(C, "GitLab retransmitió su peor día",
              "En enero de 2017 un administrador de GitLab borró por error la base de datos de producción y cinco sistemas de copia fallaron. La empresa retransmitió en directo la recuperación y publicó un informe detallado.",
              "GitLab · Postmortem of database outage of January 31", "https://about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/"),
        ],
    },
    "redes": {
        "ud01-redes": [
            i(S, "Ethernet nació en una oficina de Xerox",
              "Robert Metcalfe describió Ethernet en 1973 en el centro de investigación Xerox PARC para unir los ordenadores y las impresoras láser de la oficina por un cable coaxial compartido. Aquella red de 2,94 Mb/s es la antepasada directa del cable que hoy llega a tu PC.",
              "Wikipedia · Ethernet", "https://es.wikipedia.org/wiki/Ethernet"),
            i(C, "Medio continente sin Internet por unos cables cortados",
              "Entre enero y febrero de 2008 se dañaron varios cables submarinos en el Mediterráneo, cerca de Alejandría, y en Oriente Medio. Egipto, India, Pakistán y los países del golfo perdieron gran parte de su conexión internacional durante días: los medios físicos también fallan.",
              "Wikipedia · 2008 submarine cable disruption", "https://en.wikipedia.org/wiki/2008_submarine_cable_disruption"),
        ],
        "ud02-integracion": [
            i(S, "Las direcciones IPv4 se acabaron en 2011",
              "El 3 de febrero de 2011 la IANA entregó los últimos bloques /8 de IPv4 a los registros regionales. Desde entonces conseguir direcciones nuevas es cada vez más difícil, y por eso existen las privadas, NAT e IPv6.",
              "Wikipedia · Agotamiento de las direcciones IPv4", "https://es.wikipedia.org/wiki/Agotamiento_de_las_direcciones_IPv4"),
            i(C, "KRACK: el día que WPA2 dejó de ser intocable",
              "En 2017 el investigador Mathy Vanhoef publicó KRACK, un ataque contra el saludo de cuatro pasos de WPA2 que permitía descifrar tráfico wifi en casi cualquier dispositivo. Los fabricantes tuvieron que parchear móviles, portátiles y puntos de acceso, y el fallo impulsó WPA3.",
              "KRACK Attacks", "https://www.krackattacks.com/"),
        ],
        "ud03-conmutadores": [
            i(S, "Spanning Tree tiene hasta un poema",
              "Radia Perlman inventó el algoritmo de Spanning Tree en 1985, cuando trabajaba en DEC. Lo explicó con un poema, «Algorhyme», que empieza: «I think that I shall never see a graph more lovely than a tree». La llaman a menudo «la madre de Internet».",
              "Wikipedia · Radia Perlman", "https://en.wikipedia.org/wiki/Radia_Perlman"),
            i(C, "Un hospital, cuatro días en papel por un bucle",
              "En noviembre de 2002 la red del Beth Israel Deaconess Medical Center de Boston se colapsó durante cuatro días por un bucle de Spanning Tree en una red plana de capa 2 que había crecido sin diseño. El hospital volvió a las recetas y los historiales en papel.",
              "CIO · All Systems Down", "https://community.cisco.com/legacyfs/online/legacy/0/9/8/140890-All%20Systems%20Down%20-%20Scott%20Berinato(CIO).pdf"),
        ],
        "ud04-routers": [
            i(S, "Cisco nació de dos redes que no se entendían",
              "Leonard Bosack y Sandy Lerner trabajaban en la Universidad de Stanford, en departamentos con redes distintas. Para conectarlas desarrollaron un router multiprotocolo y en 1984 fundaron Cisco, cuyo nombre viene de San Francisco.",
              "Wikipedia · Cisco Systems", "https://es.wikipedia.org/wiki/Cisco_Systems"),
            i(C, "Pakistán dejó sin YouTube a medio mundo",
              "El 24 de febrero de 2008 Pakistan Telecom creó una ruta para bloquear YouTube en su país, pero la anunció a su proveedor y este al resto de Internet. Durante unas dos horas el tráfico de YouTube de medio mundo acabó en Pakistán. Una ruta mal filtrada se propaga muy lejos.",
              "RIPE NCC · YouTube Hijacking", "https://www.ripe.net/publications/news/youtube-hijacking-a-ripe-ncc-ris-case-study/"),
        ],
        "ud05-vlan": [
            i(S, "Por qué hay 4094 VLAN",
              "La etiqueta 802.1Q reserva 12 bits para el número de VLAN: 2¹² = 4096 valores, de los que el 0 y el 4095 están reservados. Por eso un conmutador admite como mucho 4094 VLAN.",
              "Wikipedia · IEEE 802.1Q", "https://es.wikipedia.org/wiki/IEEE_802.1Q"),
            i(C, "Del aire acondicionado a las cajas registradoras",
              "En 2013 los atacantes que robaron 40 millones de tarjetas a la cadena Target entraron con las credenciales de una empresa de climatización. Una red sin segmentar les permitió llegar desde ahí a los terminales de pago: separar redes con VLAN y filtros lo habría puesto mucho más difícil.",
              "Computerworld · Target breach and network segmentation", "https://www.computerworld.com/article/1517305/target-breach-happened-because-of-a-basic-network-segmentation-error.html"),
        ],
        "ud06-enrutamiento": [
            i(S, "El algoritmo de OSPF se inventó en una terraza",
              "Edsger Dijkstra contó que diseñó su algoritmo del camino más corto en 1956 en unos veinte minutos, sentado en la terraza de un café de Ámsterdam y sin lápiz ni papel. OSPF lo ejecuta cada vez que cambia la red.",
              "Wikipedia · Dijkstra's algorithm", "https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm"),
            i(C, "Facebook desapareció de Internet seis horas",
              "El 4 de octubre de 2021 un comando de mantenimiento desconectó toda la red troncal de Facebook. Sus servidores DNS retiraron sus anuncios BGP y Facebook, Instagram y WhatsApp dejaron de existir para el resto de Internet durante unas seis horas.",
              "Meta Engineering · More details about the October 4 outage", "https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/"),
        ],
        "ud07-acceso-internet": [
            i(S, "NAT iba a ser algo temporal",
              "NAT se describió en 1994 en el RFC 1631 como una solución a corto plazo mientras llegaba un protocolo con más direcciones. Tres décadas después casi todas las casas y empresas siguen saliendo a Internet con PAT.",
              "RFC Editor · RFC 1631", "https://www.rfc-editor.org/rfc/rfc1631"),
            i(C, "7,5 millones de dólares por direcciones IP",
              "En 2011 Microsoft compró a la quebrada Nortel 666 624 direcciones IPv4 por 7,5 millones de dólares, unos 11 dólares cada una. Fue la prueba de que las direcciones públicas ya eran un recurso escaso con precio de mercado.",
              "The Next Web · Microsoft buys 666,624 IPv4 addresses", "https://thenextweb.com/news/microsoft-just-scooped-up-666624-ipv4-addresses-for-7-5-million"),
        ],
    },
    "acceso": {
        "ud01-ficheros": [
            i(S, "JSON cabe en una tarjeta",
              "JSON no lo diseñó ningún comité: es un subconjunto de la sintaxis de objetos de JavaScript que Douglas Crockford describió a principios de los 2000. Su gramática completa cabe en una página de json.org y hoy está normalizada como ECMA-404.",
              "json.org · Introducción a JSON", "https://www.json.org/json-es.html"),
            i(C, "Una biblioteca, cinco servidores abiertos",
              "En 2015 se publicó cómo deserializar un objeto preparado con la biblioteca Apache Commons Collections permitía ejecutar código sin autenticarse en WebLogic, WebSphere, JBoss y Jenkins. Por eso nunca se deserializa con ObjectInputStream lo que llega de fuera.",
              "FoxGlove Security · Java deserialization (2015)", "https://foxglovesecurity.com/2015/11/06/what-do-weblogic-websphere-jboss-jenkins-opennms-and-your-application-have-in-common-this-vulnerability/"),
        ],
        "ud02-conectores": [
            i(S, "JDBC tiene casi la edad de Java",
              "JDBC llegó con el JDK 1.1 en febrero de 1997, apenas un año después de la primera versión de Java. Casi treinta años después, Hibernate, Spring Data o cualquier pool de conexiones siguen hablando con la base de datos a través de esa misma API.",
              "Wikipedia · Java Database Connectivity", "https://en.wikipedia.org/wiki/Java_Database_Connectivity"),
            i(C, "Tres páginas viejas y una inyección SQL",
              "En 2015 unos adolescentes robaron datos de unos 157 000 clientes de la operadora británica TalkTalk aprovechando una inyección SQL en tres páginas web heredadas de una empresa comprada años antes. El regulador la multó con 400 000 libras.",
              "Wikipedia · 2015 TalkTalk data breach", "https://en.wikipedia.org/wiki/2015_TalkTalk_data_breach"),
        ],
        "ud03-orm": [
            i(S, "Hibernate nació contra los EJB",
              "Gavin King empezó Hibernate en 2001 como alternativa a los entity beans de EJB 2, que obligaban a escribir mucho código para guardar un objeto. Su éxito inspiró la especificación JPA, que hoy implementan Hibernate y otros proveedores.",
              "Wikipedia · Hibernate (framework)", "https://en.wikipedia.org/wiki/Hibernate_(framework)"),
            i(C, "Stack Overflow se escribió su propio mini-ORM",
              "En 2011 los servidores web de Stack Overflow llegaban al 100 % de CPU y el perfilador señaló al ORM que mapeaba los resultados. Escribieron Dapper, un mapeador mínimo de SQL a objetos, casi tan rápido como el SQL a mano. Moraleja: un ORM ahorra código, pero hay que medir.",
              "Sam Saffron · How I learned to stop worrying and write my own ORM", "https://samsaffron.com/archive/2011/03/30/How+I+learned+to+stop+worrying+and+write+my+own+ORM"),
        ],
        "ud04-bd-objetos": [
            i(S, "El «post» de PostgreSQL",
              "PostgreSQL viene del proyecto POSTGRES, que Michael Stonebraker empezó a programar en Berkeley en 1986 como sucesor de Ingres: de ahí «post-Ingres». Ya entonces buscaba añadir al modelo relacional tipos y objetos definidos por el usuario.",
              "PostgreSQL · A Brief History of PostgreSQL", "https://www.postgresql.org/docs/current/history.html"),
            i(C, "La base de objetos que se quedó sin dueño",
              "db4o fue durante años la base de datos de objetos para Java y .NET más popular en las aulas. Tras pasar por Versant y Actian, en 2014 dejó de comercializarse y su última versión es de 2012. Elegir un almacén es también elegir quién lo mantendrá.",
              "Wikipedia · db4o", "https://en.wikipedia.org/wiki/Db4o"),
        ],
        "ud05-bd-documentales": [
            i(S, "MongoDB salió en 2009",
              "La primera versión de MongoDB se publicó en febrero de 2009. En pocos años se convirtió en la base documental más usada, y su formato BSON (JSON binario con fechas, enteros largos y decimales) es el que manejas desde el driver de Java.",
              "Wikipedia · MongoDB", "https://en.wikipedia.org/wiki/MongoDB"),
            i(C, "El «apocalipsis» de MongoDB",
              "En enero de 2017 miles de servidores MongoDB abiertos a Internet sin contraseña de administrador fueron vaciados y sustituidos por una nota de rescate; se llegó a hablar de 28 000. Activar la autenticación y no exponer el puerto 27017 lo habría evitado.",
              "BleepingComputer · MongoDB Apocalypse (2017)", "https://www.bleepingcomputer.com/news/security/mongodb-apocalypse-is-here-as-ransom-attacks-hit-10-000-servers/"),
        ],
        "ud06-componentes": [
            i(S, "Componentes fabricados en serie, desde 1968",
              "En la conferencia de ingeniería del software de la OTAN de 1968, Doug McIlroy defendió en «Mass Produced Software Components» que el software debía construirse con componentes intercambiables, como la industria. Es la idea que hay detrás de cada biblioteca Maven.",
              "Doug McIlroy · Mass Produced Software Components", "https://mcilroy.cs.dartmouth.edu/components.txt"),
            i(C, "Once líneas que rompieron Internet",
              "En marzo de 2016 su autor retiró de npm left-pad, un paquete de 11 líneas que rellenaba cadenas por la izquierda. Miles de proyectos que dependían de él, como Babel o React, dejaron de instalarse. Los componentes ahorran trabajo, pero sus dependencias también son tuyas.",
              "Wikipedia · npm left-pad incident", "https://en.wikipedia.org/wiki/Npm_left-pad_incident"),
        ],
    },
    "incidentes": {
        "ud01-prevencion": [
            i(S, "«Phishing» viene de «phreaking»",
              "Los primeros ataques de phishing se dirigieron en 1995 contra cuentas de AOL, y la palabra ya salía en la prensa en 1997. Se escribe con «ph» por los «phreakers», que manipulaban las redes telefónicas.",
              "Wikipedia · Phishing", "https://en.wikipedia.org/wiki/Phishing"),
            i(C, "Una paga extra que era un simulacro",
              "En diciembre de 2020 GoDaddy envió a su plantilla un correo que prometía una paga de Navidad de 650 dólares. Era una prueba de phishing: unas 500 personas hicieron clic y tuvieron que repetir la formación. La polémica enseña que un simulacro también debe respetar a quien lo recibe.",
              "Engadget · GoDaddy phishing test with fake holiday bonus", "https://www.engadget.com/godaddy-sent-fake-phising-email-promising-holiday-bonus-220756457.html"),
        ],
        "ud02-deteccion": [
            i(S, "ATT&CK nació en un laboratorio",
              "MITRE creó el primer modelo ATT&CK en septiembre de 2013 en FMX, una red de pruebas donde emulaba atacantes para mejorar la detección tras una intrusión. Lo publicó en mayo de 2015 y hoy es el idioma común de los SOC.",
              "MITRE · ATT&CK: Design and Philosophy", "https://attack.mitre.org/docs/ATTACK_Design_and_Philosophy_March_2020.pdf"),
            i(C, "Una falta de ortografía frenó un robo de 1 000 millones",
              "En 2016 unos atacantes usaron SWIFT para ordenar desde el banco central de Bangladesh transferencias por casi 1 000 millones de dólares. Una iba a una «fandation» en lugar de «foundation»: la errata levantó sospechas y se pararon la mayoría, aunque 81 millones se perdieron.",
              "CNBC · How a hacker's typo helped stop a billion dollar bank heist", "https://www.cnbc.com/2016/03/10/how-a-hackers-typo-helped-stop-a-billion-dollar-bank-heist.html"),
        ],
        "ud03-investigacion": [
            i(S, "Los metadatos de un disquete",
              "El asesino en serie BTK envió en 2005 un disquete a la policía de Wichita (EE. UU.). Los metadatos del documento Word que contenía indicaban «Christ Lutheran Church» y el nombre «Dennis»: bastó para llegar a Dennis Rader. Una evidencia digital siempre dice más de lo que parece.",
              "CBS News · Computer trail led to BTK suspect", "https://www.cbsnews.com/news/computer-trail-led-to-btk-suspect"),
            i(C, "Code Spaces: las copias estaban en la misma consola",
              "En 2014 un atacante entró en la consola de AWS de Code Spaces, que alojaba repositorios de código, y pidió un rescate. Mientras la empresa intentaba recuperar el control, borró servidores, datos y también las copias, que estaban en la misma cuenta. La empresa no sobrevivió.",
              "InfoWorld · Murder in the Amazon cloud", "https://www.infoworld.com/article/2608076/murder-in-the-amazon-cloud.html"),
        ],
        "ud04-respuesta": [
            i(S, "Descifradores gratis antes de pagar",
              "No More Ransom, iniciativa de la policía de los Países Bajos, Europol, Kaspersky y McAfee, ofrece gratis herramientas para descifrar ficheros de muchas familias de ransomware. Antes de pensar en pagar, toca mirar si tu variante tiene solución.",
              "No More Ransom · About the project", "https://www.nomoreransom.org/en/about-the-project.html"),
            i(C, "La universidad que recuperó su rescate con beneficios",
              "La Universidad de Maastricht pagó en 2019 unos 197 000 € en bitcoins para recuperar sus sistemas. La policía neerlandesa congeló parte de ese pago, que entonces valía unos 40 000 €; cuando se lo devolvió en 2022, gracias a la subida del bitcoin, valía unos 500 000 €.",
              "Fortune · University of Maastricht recovered bitcoin ransom", "https://fortune.com/2022/07/06/university-of-maastricht-recovered-bitcoin-paid-in-ransomware-attackand-worth-510000-twice-value-at-time/"),
        ],
        "ud05-notificacion": [
            i(S, "La primera ley de notificar brechas fue de California",
              "La ley SB 1386 de California (aprobada en 2002, en vigor en 2003) fue la primera en obligar a avisar a las personas cuyos datos personales se habían filtrado. Inspiró leyes en casi todos los estados de EE. UU. y, años después, el artículo 34 del RGPD.",
              "Wikipedia · California Senate Bill 1386 (2002)", "https://en.wikipedia.org/wiki/California_Senate_Bill_1386_(2002)"),
            i(C, "Yahoo calló dos años y le costó 35 millones",
              "Yahoo sufrió en 2014 el robo de datos de cientos de millones de cuentas, pero no lo contó hasta 2016, en plena venta a Verizon. La SEC estadounidense le impuso en 2018 una multa de 35 millones de dólares por no informar a tiempo a sus inversores.",
              "SEC · Altaba (Yahoo) to pay $35 million (2018)", "https://www.sec.gov/news/press-release/2018-71"),
        ],
    },
    "normativa": {
        "ud01-cumplimiento": [
            i(S, "El buen gobierno corporativo tiene informe fundacional",
              "El Informe Cadbury («Financial Aspects of Corporate Governance», Reino Unido, 1992) recomendó que ninguna persona concentrara el poder de decisión, consejeros independientes y comisiones de auditoría. Sus ideas están en los códigos de buen gobierno de medio mundo.",
              "Wikipedia · Cadbury Report", "https://en.wikipedia.org/wiki/Cadbury_Report"),
            i(C, "Un ingeniero de Volkswagen, 40 meses de cárcel",
              "En el escándalo de las emisiones (2015), Volkswagen instaló un software que detectaba cuándo el coche estaba en el banco de pruebas para contaminar menos solo entonces. En 2017 un ingeniero que participó, James Liang, fue condenado en EE. UU. a 40 meses de prisión: obedecer órdenes no exime de la ética profesional.",
              "U.S. Department of Justice · Volkswagen engineer sentenced", "https://www.justice.gov/opa/pr/volkswagen-engineer-sentenced-his-role-conspiracy-cheat-us-emissions-tests"),
        ],
        "ud02-sistema": [
            i(S, "ISO 31000 vino de las antípodas",
              "La norma ISO 31000 se publicó el 13 de noviembre de 2009 tomando como base una norma de Australia y Nueva Zelanda, la AS/NZS 4360:2004. Se revisó en 2018 y es la referencia para gestionar cualquier tipo de riesgo.",
              "Wikipedia · ISO 31000", "https://en.wikipedia.org/wiki/ISO_31000"),
            i(C, "Fukushima: un muro para 5,7 metros",
              "La central de Fukushima Daiichi estaba diseñada para resistir un tsunami de unos 5,7 metros; el de marzo de 2011 superó los 14. La operadora TEPCO reconoció en 2012 que había subestimado ese riesgo por miedo a los costes y a la reacción pública.",
              "World Nuclear News · Fukushima faced 14-metre tsunami", "https://world-nuclear-news.org/Articles/Fukushima-faced-14-metre-tsunami"),
        ],
        "ud03-penal": [
            i(S, "Un índice para medir la corrupción",
              "Transparency International publica desde 1995 el Índice de Percepción de la Corrupción, que puntúa a 182 países y territorios de 0 (muy corrupto) a 100 (muy limpio). Es uno de los datos que miran las empresas al evaluar el riesgo de soborno de un mercado.",
              "Transparency International · Corruption Perceptions Index", "https://www.transparency.org/en/cpi"),
            i(C, "LuxLeaks: condenado y después reconocido como denunciante",
              "Antoine Deltour, empleado de PwC, filtró en 2014 cientos de acuerdos fiscales de multinacionales con Luxemburgo. Fue condenado, pero en 2018 el tribunal supremo luxemburgués anuló la condena al reconocerlo como denunciante. Casos así impulsaron la directiva europea de protección de informantes.",
              "Phys.org · LuxLeaks whistleblower's conviction overturned", "https://phys.org/news/2018-01-luxleaks-whistleblower-conviction-overturned.html"),
        ],
        "ud04-datos": [
            i(S, "La primera ley de protección de datos es de 1970",
              "El estado alemán de Hesse aprobó en 1970 la Hessisches Datenschutzgesetz, considerada la primera ley de protección de datos del mundo. Alemania tuvo ley federal en 1977; España no tuvo la suya hasta la LORTAD de 1992.",
              "IAPP · Privacy Law and History: WWII-Forward", "https://iapp.org/news/a/2013-03-01-privacy-law-and-history-wwii-forward"),
            i(C, "LaLiga y el micrófono del móvil",
              "En 2019 la AEPD multó a LaLiga con 250 000 € porque su app activaba el micrófono y la ubicación de los móviles para detectar bares que emitían partidos sin licencia. No se sancionó la tecnología, sino que no informara con claridad a los usuarios cada vez que el micrófono escuchaba.",
              "Xataka · LaLiga, multada con 250.000 euros", "https://www.xataka.com/privacidad/laliga-multada-250-000-euros-su-forma-comunicar-uso-microfono-para-detectar-emisiones-ilegales"),
        ],
        "ud05-ciberseguridad": [
            i(S, "ISO 27001 empezó siendo británica",
              "La norma BS 7799, publicada por la British Standards Institution en 1995, es el origen de la familia ISO 27000: su segunda parte se convirtió en la ISO/IEC 27001 en noviembre de 2005.",
              "Wikipedia · BS 7799", "https://en.wikipedia.org/wiki/BS_7799"),
            i(C, "El primer apagón causado por un ciberataque",
              "El 23 de diciembre de 2015 unos atacantes tomaron el control remoto de sistemas de tres distribuidoras eléctricas ucranianas y dejaron sin luz a unos 230 000 clientes durante varias horas. Es el primer ciberataque con éxito reconocido contra una red eléctrica, y el motivo de normas como NIS2 para infraestructuras críticas.",
              "Wikipedia · 2015 Ukraine power grid hack", "https://en.wikipedia.org/wiki/2015_Ukraine_power_grid_hack"),
        ],
    },
    "hacking": {
        "ud01-fundamentos": [
            i("sabias", "«Hacker» naci\u00f3 en un club de maquetas de tren",
              "La palabra, en su sentido original de resolver un problema de forma ingeniosa, se populariz\u00f3 en los a\u00f1os 60 en el Tech Model Railroad Club del MIT, cuyos miembros \u00abhackeaban\u00bb los rel\u00e9s del circuito de trenes antes de pasarse a los primeros ordenadores.",
              "Wikipedia \u00b7 Tech Model Railroad Club", "https://en.wikipedia.org/wiki/Tech_Model_Railroad_Club"),
            i("caso", "El joven que fren\u00f3 WannaCry y acab\u00f3 detenido",
              "En mayo de 2017 el investigador Marcus Hutchins par\u00f3 el ransomware WannaCry registrando por 10 d\u00f3lares el dominio \u00abinterruptor\u00bb que el gusano consultaba. Meses despu\u00e9s fue detenido en EE. UU. por un malware que hab\u00eda escrito a\u00f1os antes. El mismo conocimiento salva y condena: lo que marca la diferencia es el permiso y la intenci\u00f3n.",
              "BBC News \u00b7 Marcus Hutchins, the WannaCry hero", "https://www.bbc.com/news/technology-49397626"),
        ],
        "ud02-reconocimiento": [
            i("sabias", "Un buscador solo para dispositivos conectados",
              "John Matherly lanz\u00f3 Shodan en 2009: en vez de p\u00e1ginas web, indexa los servicios que responden en Internet (c\u00e1maras, routers, SCADA). Permite ver, sin tocar nada, qu\u00e9 expone una organizaci\u00f3n, y por eso se le ha llamado \u00abel buscador m\u00e1s aterrador de Internet\u00bb.",
              "Wikipedia \u00b7 Shodan (website)", "https://en.wikipedia.org/wiki/Shodan_(website)"),
            i("caso", "Una app de deporte revel\u00f3 bases militares secretas",
              "En 2018 el mapa de calor p\u00fablico de Strava, hecho con los recorridos de sus usuarios, dibuj\u00f3 las rondas de soldados en bases militares no reconocidas de zonas en conflicto. Nadie \u00abatac\u00f3\u00bb nada: toda la informaci\u00f3n era p\u00fablica. Es la mejor lecci\u00f3n de hasta d\u00f3nde llega el reconocimiento pasivo.",
              "The Guardian \u00b7 Strava heatmap reveals secret US army bases", "https://www.theguardian.com/world/2018/jan/28/fitness-tracking-app-gives-away-location-of-secret-us-army-bases"),
        ],
        "ud03-explotacion": [
            i("sabias", "Metasploit empez\u00f3 como el proyecto de una sola persona",
              "H. D. Moore cre\u00f3 Metasploit en 2003 para reunir exploits en una herramienta com\u00fan; en 2009 lo adquiri\u00f3 Rapid7. Hoy es el marco de explotaci\u00f3n m\u00e1s usado, tanto por atacantes como por los equipos que prueban sus propias defensas.",
              "Wikipedia \u00b7 Metasploit", "https://en.wikipedia.org/wiki/Metasploit"),
            i("caso", "El servidor FTP que vino con puerta trasera de f\u00e1brica",
              "En 2011 alguien alter\u00f3 el c\u00f3digo fuente del servidor vsftpd 2.3.4 en su web oficial: si el usuario de acceso conten\u00eda una carita \u00ab:)\u00bb, se abr\u00eda una consola en el puerto 6200. Es el ejemplo cl\u00e1sico de ataque a la cadena de suministro, y la vulnerabilidad que se practica en el laboratorio.",
              "Wikipedia \u00b7 vsftpd (puerta trasera de 2011)", "https://en.wikipedia.org/wiki/Vsftpd"),
        ],
        "ud04-postexplotacion": [
            i("sabias", "La lista de contrase\u00f1as m\u00e1s usada sali\u00f3 de una brecha real",
              "El fichero \u00abrockyou.txt\u00bb que viene en Kali son los millones de contrase\u00f1as que quedaron al descubierto cuando en 2009 se filtr\u00f3, en texto plano, la base de datos de la empresa RockYou. Desde entonces es el diccionario de referencia para auditar contrase\u00f1as.",
              "Wikipedia \u00b7 RockYou", "https://en.wikipedia.org/wiki/RockYou"),
            i("caso", "LinkedIn guard\u00f3 millones de contrase\u00f1as sin sal",
              "En 2012 se filtraron los hashes de contrase\u00f1as de LinkedIn, guardados con SHA-1 y sin sal. Al no haber sal, bast\u00f3 compararlos con tablas precalculadas para recuperar millones en poco tiempo. Es la demostraci\u00f3n perfecta de por qu\u00e9 la sal y una funci\u00f3n lenta no son opcionales.",
              "Wikipedia \u00b7 2012 LinkedIn hack", "https://en.wikipedia.org/wiki/2012_LinkedIn_hack"),
        ],
        "ud05-web": [
            i("sabias", "La inyecci\u00f3n SQL se document\u00f3 en una revista underground",
              "El primer art\u00edculo que explic\u00f3 la inyecci\u00f3n SQL lo firm\u00f3 Jeff Forristal (\u00abrain.forest.puppy\u00bb) en la revista Phrack en 1998. M\u00e1s de 25 a\u00f1os despu\u00e9s sigue en lo m\u00e1s alto de OWASP: el fallo se conoce desde hace d\u00e9cadas, pero se repite en cada proyecto que no lo tiene en cuenta.",
              "Wikipedia \u00b7 SQL injection (historia)", "https://en.wikipedia.org/wiki/SQL_injection"),
            i("caso", "Una comilla y una multa de 400 000 libras",
              "En 2015 un ataque de inyecci\u00f3n SQL contra TalkTalk expuso datos de unos 157 000 clientes. La autoridad brit\u00e1nica de protecci\u00f3n de datos impuso a la empresa una multa de 400 000 libras por no haber protegido una web con una vulnerabilidad conocida y corregible.",
              "ICO \u00b7 TalkTalk cyber attack fine (2016)", "https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2016/10/talktalk-gets-record-400-000-fine-for-failing-to-prevent-october-2015-attack/"),
        ],
        "ud06-inalambricas": [
            i("sabias", "WEP se rompi\u00f3 a los dos a\u00f1os de nacer",
              "En 2001, Fluhrer, Mantin y Shamir publicaron un ataque que recupera la clave WEP capturando suficiente tr\u00e1fico, porque su vector de inicializaci\u00f3n se repite. Por eso WEP est\u00e1 muerto desde hace m\u00e1s de veinte a\u00f1os, aunque todav\u00eda aparezca en alg\u00fan router olvidado.",
              "Wikipedia \u00b7 Wired Equivalent Privacy", "https://en.wikipedia.org/wiki/Wired_Equivalent_Privacy"),
            i("caso", "El mayor robo de tarjetas de su \u00e9poca entr\u00f3 por el Wi-Fi",
              "El robo de datos de TJX (la matriz de tiendas como TK Maxx), descubierto en 2007, comprometi\u00f3 unos 45 millones de tarjetas. Los atacantes entraron aprovechando el cifrado WEP, ya d\u00e9bil, de la red inal\u00e1mbrica de una tienda. Fue durante a\u00f1os la mayor brecha conocida.",
              "Wikipedia \u00b7 TJX Companies (brecha de seguridad)", "https://en.wikipedia.org/wiki/TJX_Companies"),
        ],
    },
    "ia-aa": {
        "ud01-sistemas-inteligentes": [
            {
                "tipo": "sabias",
                "titulo": "La IA tiene fecha de nacimiento",
                "texto": "El término «inteligencia artificial» aparece por primera vez en la propuesta de un taller de verano en el Dartmouth College escrita en 1955 por John McCarthy, Marvin Minsky, Nathaniel Rochester y Claude Shannon. Pedían dos meses y diez personas para avanzar en que las máquinas usaran el lenguaje y mejoraran por sí mismas.",
                "fuente": "Wikipedia · Conferencia de Dartmouth",
                "url": "https://es.wikipedia.org/wiki/Conferencia_de_Dartmouth"
            },
            {
                "tipo": "caso",
                "titulo": "MYCIN acertaba más que muchos médicos",
                "texto": "MYCIN, un sistema experto de la Universidad de Stanford de los años 70 con unas 600 reglas, recomendaba antibióticos para infecciones de la sangre. En una evaluación a ciegas sus propuestas se valoraron igual o mejor que las de especialistas, pero nunca se usó en hospitales: nadie sabía quién respondería si se equivocaba.",
                "fuente": "Wikipedia · Mycin",
                "url": "https://es.wikipedia.org/wiki/Mycin"
            }
        ],
        "ud02-lenguaje-natural": [
            {
                "tipo": "sabias",
                "titulo": "ELIZA engañó a su propia creadora… o casi",
                "texto": "En 1966 Joseph Weizenbaum programó ELIZA, que imitaba a una psicoterapeuta devolviendo las frases del usuario en forma de pregunta. Su secretaria le pidió salir de la sala para «hablar en privado» con el programa. Weizenbaum pasó el resto de su vida advirtiendo de lo fácil que es atribuir comprensión a una máquina.",
                "fuente": "Wikipedia · ELIZA",
                "url": "https://es.wikipedia.org/wiki/ELIZA"
            },
            {
                "tipo": "caso",
                "titulo": "Un abogado citó sentencias que no existían",
                "texto": "En 2023 un juez federal de Nueva York sancionó a dos abogados que presentaron un escrito con seis sentencias inventadas por ChatGPT, con nombres, números y citas que sonaban perfectamente reales. Ninguno las había comprobado.",
                "fuente": "The New York Times · Avianca case",
                "url": "https://www.nytimes.com/2023/06/22/nyregion/lawyers-chatgpt-schwartz-loduca.html"
            }
        ],
        "ud03-etica-y-ley": [
            {
                "tipo": "sabias",
                "titulo": "La IA ya tiene su propia agencia de supervisión en España",
                "texto": "España creó en 2023 la Agencia Española de Supervisión de la Inteligencia Artificial (AESIA), con sede en A Coruña, la primera de su tipo en la Unión Europea. Es la autoridad que vigila que se cumpla el Reglamento europeo de IA en España.",
                "fuente": "AESIA · Qué es la AESIA",
                "url": "https://aesia.digital.gob.es/"
            },
            {
                "tipo": "caso",
                "titulo": "El algoritmo que penalizaba la palabra «women's»",
                "texto": "Amazon abandonó en 2018 una herramienta experimental que puntuaba currículos: entrenada con diez años de contrataciones, mayoritariamente de hombres, había aprendido a restar puntos a los currículos que contenían la palabra «women's», como en «capitana del club de ajedrez femenino».",
                "fuente": "Reuters · Amazon scraps secret AI recruiting tool",
                "url": "https://www.reuters.com/article/us-amazon-com-jobs-automation-insight-idUSKCN1MK08G"
            }
        ],
        "ud04-ia-debil-y-fuerte": [
            {
                "tipo": "sabias",
                "titulo": "Deep Blue no sabía jugar a las damas",
                "texto": "En 1997 el ordenador Deep Blue de IBM ganó una partida a seis al campeón mundial de ajedrez Gari Kaspárov. Era una IA débil en estado puro: evaluaba unos 200 millones de posiciones por segundo, pero no habría sabido mover una ficha de damas ni explicar por qué una jugada era bella.",
                "fuente": "Wikipedia · Deep Blue",
                "url": "https://es.wikipedia.org/wiki/Deep_Blue_(computadora)"
            },
            {
                "tipo": "caso",
                "titulo": "AlphaFold resolvió un problema de 50 años",
                "texto": "AlphaFold, de DeepMind, predice la forma tridimensional de las proteínas a partir de su secuencia, un problema abierto desde los años 70. Sus creadores recibieron el Premio Nobel de Química de 2024. Sigue siendo IA débil: hace una sola cosa, extraordinariamente bien.",
                "fuente": "NobelPrize.org · Nobel de Química 2024",
                "url": "https://www.nobelprize.org/prizes/chemistry/2024/press-release/"
            }
        ],
        "ud05-tipos-de-aprendizaje": [
            {
                "tipo": "sabias",
                "titulo": "AlphaGo Zero aprendió solo, desde cero",
                "texto": "En 2017 AlphaGo Zero aprendió a jugar al go únicamente jugando contra sí mismo, sin ver ni una partida humana: aprendizaje por refuerzo puro. En tres días superó a la versión que había ganado a Lee Sedol, entrenada con millones de jugadas de profesionales.",
                "fuente": "DeepMind · AlphaGo Zero: Starting from scratch",
                "url": "https://deepmind.google/discover/blog/alphago-zero-starting-from-scratch/"
            },
            {
                "tipo": "caso",
                "titulo": "El premio de un millón de dólares que nunca se usó",
                "texto": "Netflix pagó en 2009 un millón de dólares al equipo que mejoró un 10 % su recomendador de películas. Nunca lo puso en producción completo: la mejora no compensaba la complejidad de mantener cientos de modelos combinados. Un modelo más preciso no siempre es un modelo mejor.",
                "fuente": "Wired · Why Netflix never implemented the algorithm",
                "url": "https://www.wired.com/2012/04/netflix-prize-costs/"
            }
        ]
    },
    "etl": {
        "ud01-fuentes-de-datos": [
            {
                "tipo": "sabias",
                "titulo": "CSV no tuvo norma hasta 2005",
                "texto": "El formato CSV se usaba desde los años 70, pero no tuvo una especificación pública hasta la RFC 4180, de octubre de 2005. Por eso todavía hoy hay CSV con punto y coma, con comas decimales o con comillas raras: cada programa lo interpretaba a su manera.",
                "fuente": "IETF · RFC 4180",
                "url": "https://www.rfc-editor.org/rfc/rfc4180"
            },
            {
                "tipo": "caso",
                "titulo": "Un gen rebautizado por culpa de Excel",
                "texto": "En 2020 el comité que nombra los genes humanos cambió el nombre de 27 genes, como MARCH1 o SEPT1, porque Excel los convertía automáticamente en fechas al abrir los ficheros. Un estudio de 2016 había encontrado errores de este tipo en una de cada cinco publicaciones de genética con hojas de cálculo.",
                "fuente": "The Verge · Scientists rename human genes",
                "url": "https://www.theverge.com/2020/8/6/21355674/human-genes-rename-microsoft-excel-misreading-dates"
            }
        ],
        "ud02-extraer-sql": [
            {
                "tipo": "sabias",
                "titulo": "SQL iba a llamarse SEQUEL",
                "texto": "El lenguaje SQL nació en IBM a principios de los 70 con el nombre SEQUEL (Structured English Query Language). Tuvieron que acortarlo porque SEQUEL era una marca registrada de una empresa aeronáutica británica. Por eso mucha gente sigue pronunciándolo «sícuel».",
                "fuente": "Wikipedia · SQL",
                "url": "https://es.wikipedia.org/wiki/SQL"
            },
            {
                "tipo": "caso",
                "titulo": "Bobby Tables",
                "texto": "La tira cómica xkcd número 327 muestra a una madre que llamó a su hijo «Robert'); DROP TABLE Students;--». El colegio borró su base de datos de alumnos al guardar el nombre sin parametrizar. Es la forma más famosa de explicar la inyección de SQL, y la web bobby-tables.com enseña a evitarla en cada lenguaje.",
                "fuente": "xkcd · Exploits of a Mom",
                "url": "https://xkcd.com/327/"
            }
        ],
        "ud03-cargar-sql": [
            {
                "tipo": "sabias",
                "titulo": "El almacén de datos tiene padre y madre",
                "texto": "Bill Inmon defendió en 1990 un almacén corporativo normalizado del que se alimentan los análisis; Ralph Kimball, en 1996, construir el almacén a base de esquemas en estrella por áreas de negocio. Treinta años después, las dos escuelas siguen inspirando el diseño de casi todos los almacenes de datos.",
                "fuente": "Wikipedia · Almacén de datos",
                "url": "https://es.wikipedia.org/wiki/Almac%C3%A9n_de_datos"
            },
            {
                "tipo": "caso",
                "titulo": "Una carga que publicó contraseñas",
                "texto": "En 2019 se descubrió que Facebook había guardado durante años cientos de millones de contraseñas de sus usuarios en texto plano en registros internos accesibles a miles de empleados. Los permisos y lo que se carga en cada tabla importan tanto como la consulta.",
                "fuente": "Krebs on Security · Facebook stored passwords in plain text",
                "url": "https://krebsonsecurity.com/2019/03/facebook-stored-hundreds-of-millions-of-user-passwords-in-plain-text-for-years/"
            }
        ],
        "ud04-nosql": [
            {
                "tipo": "sabias",
                "titulo": "El nombre NoSQL salió de una quedada",
                "texto": "El término NoSQL se popularizó en 2009 como etiqueta para convocar en Twitter un encuentro en San Francisco sobre bases de datos distribuidas no relacionales. Hoy se interpreta como «Not only SQL», porque muchas bases NoSQL acabaron añadiendo lenguajes parecidos a SQL.",
                "fuente": "Wikipedia · NoSQL",
                "url": "https://es.wikipedia.org/wiki/NoSQL"
            },
            {
                "tipo": "caso",
                "titulo": "Miles de MongoDB secuestradas",
                "texto": "En enero de 2017 atacantes borraron y pidieron rescate por los datos de decenas de miles de bases de datos MongoDB expuestas en internet sin contraseña, porque las versiones antiguas escuchaban en todas las interfaces sin autenticación por defecto. Activar la autenticación y no exponer el puerto 27017 lo habría evitado.",
                "fuente": "BleepingComputer · MongoDB ransom attacks",
                "url": "https://www.bleepingcomputer.com/news/security/mongodb-apocalypse-is-here-as-ransom-attacks-hit-10-000-servers/"
            }
        ],
        "ud05-ficheros": [
            {
                "tipo": "sabias",
                "titulo": "JSON se definió en una página",
                "texto": "Douglas Crockford popularizó JSON a principios de los 2000 como subconjunto de la sintaxis de objetos de JavaScript. Toda su gramática cabe en la portada de json.org, y hoy está normalizado como ECMA-404 y RFC 8259.",
                "fuente": "json.org · Introducción a JSON",
                "url": "https://www.json.org/json-es.html"
            },
            {
                "tipo": "caso",
                "titulo": "La hoja de cálculo que perdió 16 000 positivos",
                "texto": "En octubre de 2020 Inglaterra dejó de comunicar casi 16 000 casos positivos de covid porque la agencia de salud pasaba los resultados de los laboratorios a una plantilla en el antiguo formato .xls, que admite como máximo 65 536 filas. Las filas que no cabían se perdieron sin aviso.",
                "fuente": "BBC · Excel: Why using Microsoft's tool caused Covid-19 results to be lost",
                "url": "https://www.bbc.com/news/technology-54423988"
            }
        ],
        "ud06-semantica-iot": [
            {
                "tipo": "sabias",
                "titulo": "La web semántica tiene más de veinte años",
                "texto": "Tim Berners-Lee, el creador de la web, publicó en 2001 con James Hendler y Ora Lassila el artículo «The Semantic Web» en Scientific American: una web en la que los datos tuvieran significado para las máquinas. Wikidata, con más de cien millones de elementos, es hoy uno de sus grandes logros.",
                "fuente": "Wikipedia · Web semántica",
                "url": "https://es.wikipedia.org/wiki/Web_sem%C3%A1ntica"
            },
            {
                "tipo": "caso",
                "titulo": "Un acuario por el que entraron a un casino",
                "texto": "En 2017 unos atacantes accedieron a la red de un casino de Estados Unidos a través de un termómetro conectado del acuario del vestíbulo y extrajeron 10 GB de datos. Un sensor IoT mal aislado es una puerta de entrada a toda la red.",
                "fuente": "Security Affairs · Casino hacked through a fish tank",
                "url": "https://securityaffairs.com/71433/hacking/fish-tank-hack.html"
            }
        ],
        "ud07-masivos-y-automatizacion": [
            {
                "tipo": "sabias",
                "titulo": "MapReduce nació para indexar la web",
                "texto": "Google publicó en 2004 el artículo de MapReduce, el modelo con el que repartía el procesamiento de la web entre miles de máquinas baratas. Hadoop lo copió en código abierto y Spark, nacido en la Universidad de California en Berkeley en 2009, lo hizo hasta cien veces más rápido trabajando en memoria.",
                "fuente": "Google Research · MapReduce",
                "url": "https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/"
            },
            {
                "tipo": "caso",
                "titulo": "Un error de carga que hundió una bolsa",
                "texto": "En 2012 la empresa Knight Capital perdió 440 millones de dólares en 45 minutos porque un despliegue dejó código antiguo activo en uno de sus ocho servidores. Sin una ejecución automatizada, repetible y vigilada de los procesos, un solo paso olvidado puede ser catastrófico.",
                "fuente": "SEC · Knight Capital Americas LLC",
                "url": "https://www.sec.gov/newsroom/press-releases/2013-222"
            }
        ]
    },
    "depuracion": {
        "ud01-conjuntos-y-aed": [
            {
                "tipo": "sabias",
                "titulo": "Cuatro conjuntos con las mismas medias",
                "texto": "En 1973 el estadístico Francis Anscombe publicó cuatro conjuntos de 11 puntos con la misma media, varianza, correlación y recta de regresión. Dibujados, no se parecen en nada: uno es una recta, otro una curva y otros dos dependen de un único punto atípico. Es el argumento clásico para mirar los datos antes de calcular.",
                "fuente": "Wikipedia · Cuarteto de Anscombe",
                "url": "https://es.wikipedia.org/wiki/Cuarteto_de_Anscombe"
            },
            {
                "tipo": "caso",
                "titulo": "Una sonda perdida por las unidades",
                "texto": "En 1999 la NASA perdió la sonda Mars Climate Orbiter, de 125 millones de dólares, porque un equipo calculaba el impulso de los motores en libras-fuerza y otro lo leía como newtons. Nadie había documentado ni comprobado las unidades de esa variable. Una ficha de datos con unidades lo habría evitado.",
                "fuente": "NASA · Mars Climate Orbiter",
                "url": "https://science.nasa.gov/mission/mars-climate-orbiter/"
            }
        ],
        "ud02-calidad-estadistica": [
            {
                "tipo": "sabias",
                "titulo": "Reforzar los aviones donde no había agujeros",
                "texto": "En la Segunda Guerra Mundial, el estadístico Abraham Wald estudió los impactos de bala de los aviones que volvían de las misiones. En vez de reforzar las zonas con más agujeros, recomendó reforzar las que no tenían ninguno: los aviones alcanzados ahí no habían vuelto. Es el sesgo de supervivencia: los datos que faltan también hablan.",
                "fuente": "Wikipedia · Sesgo de supervivencia",
                "url": "https://es.wikipedia.org/wiki/Sesgo_del_superviviente"
            },
            {
                "tipo": "caso",
                "titulo": "Reconocimiento facial que fallaba con unas caras más que con otras",
                "texto": "En 2018 el estudio Gender Shades, de Joy Buolamwini y Timnit Gebru, comprobó que tres sistemas comerciales de clasificación facial fallaban menos del 1 % con hombres de piel clara y hasta un 35 % con mujeres de piel oscura. Los conjuntos de entrenamiento tenían muy poca cobertura de esos grupos.",
                "fuente": "Gender Shades · MIT Media Lab",
                "url": "http://gendershades.org/"
            }
        ],
        "ud03-limpieza": [
            {
                "tipo": "sabias",
                "titulo": "Null Island, la isla que no existe",
                "texto": "En el golfo de Guinea, en la latitud 0 y longitud 0, hay una «isla» muy visitada en los mapas digitales: Null Island. Allí acaban los registros cuyas coordenadas ausentes se guardaron como cero. Es el ejemplo perfecto de por qué un ausente nunca debe convertirse en un 0 sin pensarlo.",
                "fuente": "Wikipedia · Null Island",
                "url": "https://en.wikipedia.org/wiki/Null_Island"
            },
            {
                "tipo": "caso",
                "titulo": "Unas filas olvidadas en una hoja de cálculo",
                "texto": "En 2013 un estudiante de doctorado, Thomas Herndon, intentó reproducir un influyente artículo de los economistas Reinhart y Rogoff sobre deuda pública y crecimiento. Encontró que la hoja de cálculo dejaba fuera varias filas de países en una media, además de otras decisiones discutibles. Corregido, el resultado principal cambiaba bastante.",
                "fuente": "BBC · Reinhart, Rogoff... and Herndon",
                "url": "https://www.bbc.com/news/magazine-22223190"
            }
        ],
        "ud04-variables-y-particiones": [
            {
                "tipo": "sabias",
                "titulo": "Un millón de dólares y un test que nadie veía",
                "texto": "Entre 2006 y 2009 Netflix ofreció un millón de dólares a quien mejorara un 10 % su sistema de recomendación. Para que nadie hiciera trampas, los equipos solo recibían la puntuación sobre una parte de las valoraciones ocultas; el ganador se decidió con otra parte que nadie había podido usar para ajustar. Es la idea de un conjunto de test que no se toca.",
                "fuente": "Wikipedia · Netflix Prize",
                "url": "https://en.wikipedia.org/wiki/Netflix_Prize"
            },
            {
                "tipo": "caso",
                "titulo": "La fuga de datos llega a la ciencia",
                "texto": "En 2023 Sayash Kapoor y Arvind Narayanan, de la Universidad de Princeton, recopilaron cientos de artículos científicos de 17 disciplinas cuyos resultados con aprendizaje automático estaban afectados por fugas de datos: información del test o del futuro que se había colado en el entrenamiento y hacía parecer los modelos mucho mejores de lo que eran.",
                "fuente": "Princeton · Leakage and the reproducibility crisis in ML-based science",
                "url": "https://reproducible.cs.princeton.edu/"
            }
        ]
    },
    "modelos-aa": {
        "ud01-correlaciones": [
            {
                "tipo": "sabias",
                "titulo": "El queso y las sábanas",
                "texto": "La web Spurious Correlations de Tyler Vigen colecciona correlaciones altísimas entre cosas que no tienen nada que ver, como el consumo de queso por persona y las muertes por enredarse en las sábanas en Estados Unidos. Con suficientes variables, siempre aparecen parejas que se mueven juntas por casualidad.",
                "fuente": "Tyler Vigen · Spurious Correlations",
                "url": "https://www.tylervigen.com/spurious-correlations"
            },
            {
                "tipo": "caso",
                "titulo": "El asma que «protegía» de la neumonía",
                "texto": "En un estudio de los años 90 sobre riesgo de muerte por neumonía, un modelo aprendió que los pacientes con asma tenían menos riesgo. Era una correlación real en los datos, pero se debía a que a los asmáticos se les ingresaba directamente en cuidados intensivos. Rich Caruana lo contó en 2015 como ejemplo de por qué hay que entender las relaciones antes de usar un modelo.",
                "fuente": "Caruana et al. · Intelligible Models for HealthCare (KDD 2015)",
                "url": "https://dl.acm.org/doi/10.1145/2783258.2788613"
            }
        ],
        "ud02-reduccion-dimension": [
            {
                "tipo": "sabias",
                "titulo": "PCA tiene más de cien años",
                "texto": "El análisis de componentes principales lo propuso Karl Pearson en 1901 en un artículo sobre las líneas y planos que mejor se ajustan a un conjunto de puntos, y Harold Hotelling le dio su forma moderna en 1933. Es una de las técnicas de aprendizaje automático más antiguas que se siguen usando a diario.",
                "fuente": "Wikipedia · Análisis de componentes principales",
                "url": "https://es.wikipedia.org/wiki/An%C3%A1lisis_de_componentes_principales"
            },
            {
                "tipo": "caso",
                "titulo": "Caras hechas de componentes",
                "texto": "En 1991 Matthew Turk y Alex Pentland, del MIT, aplicaron PCA a fotos de caras: cada cara se podía describir como una combinación de unas pocas «caras propias» (eigenfaces). Fue uno de los primeros sistemas de reconocimiento facial que funcionaban de forma automática.",
                "fuente": "Wikipedia · Eigenface",
                "url": "https://en.wikipedia.org/wiki/Eigenface"
            }
        ],
        "ud03-visualizar": [
            {
                "tipo": "sabias",
                "titulo": "Un gráfico que cambió los hospitales",
                "texto": "Florence Nightingale presentó en 1858 unos diagramas de áreas polares que mostraban que en la guerra de Crimea morían muchos más soldados por enfermedades evitables en los hospitales que por las heridas de batalla. Sus gráficos ayudaron a convencer al gobierno británico de reformar la sanidad militar.",
                "fuente": "Wikipedia · Florence Nightingale",
                "url": "https://es.wikipedia.org/wiki/Florence_Nightingale"
            },
            {
                "tipo": "caso",
                "titulo": "Los gráficos de la víspera del Challenger",
                "texto": "La noche antes del lanzamiento del transbordador Challenger, en enero de 1986, los ingenieros discutieron si el frío afectaba a las juntas de los cohetes. Los gráficos que se presentaron no mostraban con claridad la relación entre temperatura y daños. Edward Tufte lo analizó después como ejemplo de cómo una mala representación puede ocultar una correlación decisiva.",
                "fuente": "Wikipedia · Desastre del Challenger",
                "url": "https://es.wikipedia.org/wiki/Desastre_del_transbordador_espacial_Challenger"
            }
        ],
        "ud04-disenar-modelos": [
            {
                "tipo": "sabias",
                "titulo": "No hay almuerzo gratis",
                "texto": "El teorema «No free lunch», de David Wolpert, demuestra que, promediado sobre todos los problemas posibles, ningún algoritmo de aprendizaje es mejor que otro. En la práctica significa que no existe el mejor modelo: hay que ensayar varios con los datos de cada problema.",
                "fuente": "Wikipedia · No free lunch theorem",
                "url": "https://en.wikipedia.org/wiki/No_free_lunch_theorem"
            },
            {
                "tipo": "caso",
                "titulo": "El algoritmo que compraba casas demasiado caras",
                "texto": "En noviembre de 2021 la inmobiliaria Zillow cerró su negocio de compra de viviendas, Zillow Offers, y anunció el despido de alrededor de una cuarta parte de su plantilla. Su modelo de precios había llevado a comprar miles de casas por más de lo que después podía venderlas.",
                "fuente": "CNBC · Zillow to close home-buying business",
                "url": "https://www.cnbc.com/2021/11/02/zillow-shares-plunge-after-announcing-it-will-close-home-buying-business.html"
            }
        ],
        "ud05-evaluar-modelos": [
            {
                "tipo": "sabias",
                "titulo": "La curva ROC viene del radar",
                "texto": "La curva ROC (Receiver Operating Characteristic) nació en la Segunda Guerra Mundial para medir lo bien que los operadores de radar distinguían los aviones enemigos del ruido. Después pasó a la medicina y la psicología y hoy es una de las métricas más usadas en clasificación.",
                "fuente": "Wikipedia · Curva ROC",
                "url": "https://es.wikipedia.org/wiki/Curva_ROC"
            },
            {
                "tipo": "caso",
                "titulo": "Google Flu Trends se pasó de largo",
                "texto": "Google Flu Trends estimaba la gripe a partir de las búsquedas. En la temporada 2012-2013 llegó a pronosticar aproximadamente el doble de consultas médicas por gripe de las que registraron los centros de control de enfermedades de Estados Unidos. Un estudio en Science de 2014 lo atribuyó, entre otras cosas, al sobreajuste y a no revisar el modelo con datos nuevos.",
                "fuente": "Lazer et al. · The Parable of Google Flu (Science, 2014)",
                "url": "https://www.science.org/doi/10.1126/science.1248506"
            }
        ]
    },
    "componentes-aa": {
        "ud01-algoritmos": [
            {
                "tipo": "sabias",
                "titulo": "La palabra «algoritmo» viene de un nombre propio",
                "texto": "«Algoritmo» deriva del nombre del matemático persa Al-Juarismi, que en el siglo IX escribió en Bagdad un tratado sobre el cálculo con las cifras indias. Su obra, traducida al latín, difundió en Europa el sistema de numeración que usamos hoy.",
                "fuente": "Wikipedia · Al-Juarismi",
                "url": "https://es.wikipedia.org/wiki/Al-Juarismi"
            },
            {
                "tipo": "caso",
                "titulo": "Un algoritmo de 1959 que sigue en los navegadores",
                "texto": "Edsger Dijkstra ideó en 1956 su algoritmo del camino más corto en unos veinte minutos, sentado en una terraza de Ámsterdam y sin papel, y lo publicó en 1959. Sus variantes, como A*, siguen siendo la base del cálculo de rutas en mapas y videojuegos.",
                "fuente": "Wikipedia · Algoritmo de Dijkstra",
                "url": "https://es.wikipedia.org/wiki/Algoritmo_de_Dijkstra"
            }
        ],
        "ud02-objetos": [
            {
                "tipo": "sabias",
                "titulo": "Python se llama así por un grupo de humor",
                "texto": "Guido van Rossum empezó a programar Python en las Navidades de 1989 y le puso el nombre por el grupo de humor británico Monty Python, no por la serpiente. Por eso en muchos ejemplos de la documentación aparecen las palabras spam y eggs.",
                "fuente": "Python · Preguntas frecuentes generales",
                "url": "https://docs.python.org/es/3/faq/general.html#why-is-it-called-python"
            },
            {
                "tipo": "caso",
                "titulo": "El primer «bicho» informático era real",
                "texto": "En 1947 el equipo de Grace Hopper encontró una polilla atrapada en un relé del ordenador Mark II de Harvard y la pegó en el cuaderno de registro con la nota «primer caso real de bug encontrado». El término ya se usaba en ingeniería, pero aquella página es la más famosa de la historia de la depuración.",
                "fuente": "Smithsonian · Log book with computer bug",
                "url": "https://americanhistory.si.edu/collections/object/nmah_334663"
            }
        ],
        "ud03-bibliotecas-y-paquetes": [
            {
                "tipo": "sabias",
                "titulo": "Once líneas que rompieron internet",
                "texto": "En 2016 un programador retiró del registro npm sus paquetes, entre ellos left-pad, de solo once líneas, que rellenaba cadenas con espacios. Miles de proyectos que dependían de él, directa o indirectamente, dejaron de compilarse. Desde entonces, npm no permite retirar paquetes de los que dependen otros.",
                "fuente": "Wikipedia · npm left-pad incident",
                "url": "https://en.wikipedia.org/wiki/Npm_left-pad_incident"
            },
            {
                "tipo": "caso",
                "titulo": "Una puerta trasera en una biblioteca de compresión",
                "texto": "En marzo de 2024 Andres Freund, un ingeniero que investigaba por qué SSH tardaba medio segundo más, descubrió una puerta trasera escondida en las versiones 5.6.0 y 5.6.1 de xz, una biblioteca de compresión presente en muchas distribuciones Linux. Alguien se había ganado durante años la confianza del proyecto para colarla. Elegir dependencias también es una cuestión de seguridad.",
                "fuente": "Wikipedia · XZ Utils backdoor",
                "url": "https://en.wikipedia.org/wiki/XZ_Utils_backdoor"
            }
        ],
        "ud04-analisis-datos": [
            {
                "tipo": "sabias",
                "titulo": "NumPy ayudó a fotografiar un agujero negro",
                "texto": "La primera imagen de un agujero negro, publicada en 2019 por el Event Horizon Telescope, se procesó con software científico de Python como NumPy, SciPy, Matplotlib y Astropy. El artículo que presentó NumPy en Nature en 2020 lo cita como ejemplo de su papel en la ciencia.",
                "fuente": "Nature · Array programming with NumPy (2020)",
                "url": "https://www.nature.com/articles/s41586-020-2649-2"
            },
            {
                "tipo": "caso",
                "titulo": "Snow y el mapa del cólera",
                "texto": "En 1854 el médico John Snow marcó en un mapa de Londres las muertes por cólera de un barrio y vio que se concentraban alrededor de una fuente pública de Broad Street. Convenció a las autoridades de quitar la palanca de la bomba. Es uno de los primeros ejemplos de descubrir conocimiento cruzando datos de distintas fuentes.",
                "fuente": "Wikipedia · John Snow",
                "url": "https://es.wikipedia.org/wiki/John_Snow"
            }
        ],
        "ud05-redes-neuronales": [
            {
                "tipo": "sabias",
                "titulo": "Un libro que congeló las redes neuronales",
                "texto": "En 1969 Marvin Minsky y Seymour Papert publicaron «Perceptrons», donde demostraban que un perceptrón de una capa no puede aprender la función XOR. El libro contribuyó a que el interés por las redes neuronales cayera durante más de una década, hasta que en los años 80 se popularizó la retropropagación para entrenar redes multicapa.",
                "fuente": "Wikipedia · Perceptrons (libro)",
                "url": "https://en.wikipedia.org/wiki/Perceptrons_(book)"
            },
            {
                "tipo": "caso",
                "titulo": "Hopfield y Hinton, Nobel de Física",
                "texto": "El Premio Nobel de Física de 2024 fue para John Hopfield y Geoffrey Hinton por sus descubrimientos fundamentales que permiten el aprendizaje automático con redes neuronales artificiales. A Hopfield se le reconoció precisamente la red asociativa que lleva su nombre, que verás en esta unidad.",
                "fuente": "NobelPrize.org · Premio Nobel de Física 2024",
                "url": "https://www.nobelprize.org/prizes/physics/2024/summary/"
            }
        ],
        "ud06-documentacion": [
            {
                "tipo": "sabias",
                "titulo": "El código se lee más que se escribe",
                "texto": "Una de las ideas que guían Python, recogida en la PEP 8, es que el código se lee muchas más veces de las que se escribe. Por eso la guía de estilo da tanta importancia a los nombres, la sangría y los comentarios: están pensados para quien lo lea después, que muchas veces es uno mismo.",
                "fuente": "Python · PEP 8",
                "url": "https://peps.python.org/pep-0008/"
            },
            {
                "tipo": "caso",
                "titulo": "La sonda que se perdió por un guion",
                "texto": "En 1962 la NASA destruyó la sonda Mariner 1 a los pocos minutos del lanzamiento porque se desvió de su rumbo. La investigación atribuyó el fallo a un error en la transcripción de una fórmula al programa de guiado: faltaba una barra sobre un símbolo en la especificación. Documentación y código deben coincidir.",
                "fuente": "Wikipedia · Mariner 1",
                "url": "https://es.wikipedia.org/wiki/Mariner_1"
            }
        ]
    },
    "analitica": {
        "ud01-plataforma": [
            {
                "tipo": "sabias",
                "titulo": "El origen de la expresión «computación en la nube»",
                "texto": "Según una investigación de MIT Technology Review, la expresión «cloud computing» aparece ya en un plan de negocio interno de Compaq de 1996, que imaginaba vender servidores para los proveedores de servicios de internet. Se hizo popular una década después, cuando Amazon y Google empezaron a alquilar su capacidad de cálculo.",
                "fuente": "MIT Technology Review · Who coined «cloud computing»?",
                "url": "https://www.technologyreview.com/2011/10/31/257406/who-coined-cloud-computing/"
            },
            {
                "tipo": "caso",
                "titulo": "Una orden mal escrita que paró media internet",
                "texto": "El 28 de febrero de 2017 una persona del equipo de Amazon S3 ejecutó una orden de mantenimiento con un parámetro equivocado y retiró muchos más servidores de los previstos en la región us-east-1. Durante unas cuatro horas fallaron miles de webs y servicios que dependían de ese almacenamiento. Amazon añadió después límites para que una sola orden no pudiera retirar tanta capacidad de golpe.",
                "fuente": "AWS · Summary of the Amazon S3 service disruption",
                "url": "https://aws.amazon.com/message/41926/"
            }
        ],
        "ud02-automl": [
            {
                "tipo": "sabias",
                "titulo": "FLAML: AutoML pensando en el coste",
                "texto": "FLAML, la biblioteca de AutoML que usas en esta unidad, la presentó Microsoft Research en la conferencia MLSys de 2021. Su idea principal es que el coste de probar cada configuración importa: empieza por modelos baratos y solo explora los caros cuando parecen prometedores, por eso da buenos resultados con presupuestos de pocos minutos.",
                "fuente": "Microsoft Research · FLAML: A Fast and Lightweight AutoML Library",
                "url": "https://www.microsoft.com/en-us/research/publication/flaml-a-fast-and-lightweight-automl-library/"
            },
            {
                "tipo": "caso",
                "titulo": "El modelo que aprendió a descartar currículos de mujeres",
                "texto": "En 2018 Reuters reveló que Amazon había abandonado una herramienta experimental de selección de personal que puntuaba currículos. Como se había entrenado con los currículos recibidos en diez años, mayoritariamente de hombres, penalizaba palabras como «women's». Un buen resultado en las métricas no basta: hay que revisar qué ha aprendido el modelo y con qué datos.",
                "fuente": "Reuters · Amazon scraps secret AI recruiting tool",
                "url": "https://www.reuters.com/article/us-amazon-com-jobs-automation-insight-idUSKCN1MK08G"
            }
        ],
        "ud03-series-temporales": [
            {
                "tipo": "sabias",
                "titulo": "Seis semanas para predecir seis horas",
                "texto": "El matemático Lewis Fry Richardson hizo el primer pronóstico meteorológico numérico a mano, durante la Primera Guerra Mundial. Calcular la previsión de seis horas para una zona de Europa le llevó unas seis semanas, y el resultado fue muy erróneo. Aun así, su método es la base de los modelos que hoy se ejecutan en superordenadores.",
                "fuente": "Wikipedia · Lewis Fry Richardson",
                "url": "https://en.wikipedia.org/wiki/Lewis_Fry_Richardson"
            },
            {
                "tipo": "caso",
                "titulo": "Cuando los métodos sencillos ganaron",
                "texto": "En la competición de pronóstico M4 de 2018, organizada por Spyros Makridakis con 100 000 series reales, los métodos estadísticos y sus combinaciones superaron a la mayoría de los métodos de aprendizaje automático puro. El ganador fue un híbrido de suavizado exponencial y red neuronal. Por eso en esta unidad siempre se compara con modelos de referencia sencillos.",
                "fuente": "Wikipedia · Makridakis Competitions",
                "url": "https://en.wikipedia.org/wiki/Makridakis_Competitions"
            }
        ],
        "ud04-vision": [
            {
                "tipo": "sabias",
                "titulo": "Resolver la visión en un verano",
                "texto": "En 1966 Seymour Papert, del MIT, propuso a un grupo de estudiantes el «Summer Vision Project»: construir durante el verano un sistema que reconociera objetos en imágenes. El problema resultó tan difícil que la visión artificial no empezó a funcionar de verdad hasta las redes convolucionales profundas, casi cincuenta años después.",
                "fuente": "MIT DSpace · The Summer Vision Project (AIM-100)",
                "url": "https://dspace.mit.edu/handle/1721.1/6125"
            },
            {
                "tipo": "caso",
                "titulo": "Una etiqueta ofensiva que se arregló borrándola",
                "texto": "En 2015 Google Fotos etiquetó como «gorilas» las fotos de dos personas negras. Google pidió disculpas y, según comprobó Wired en 2018, la solución fue impedir que el sistema usara las etiquetas de gorila, chimpancé o mono. Los sesgos de los datos de entrenamiento se convierten en errores graves cuando el modelo llega a producción.",
                "fuente": "Wired · When it comes to gorillas, Google Photos remains blind",
                "url": "https://www.wired.com/story/when-it-comes-to-gorillas-google-photos-remains-blind/"
            }
        ],
        "ud05-voz-y-lenguaje": [
            {
                "tipo": "sabias",
                "titulo": "Audrey, la máquina que reconocía números",
                "texto": "En 1952 los Laboratorios Bell construyeron Audrey, un sistema que reconocía los dígitos del cero al nueve dichos en voz alta por una sola persona. Ocupaba un armario entero. Setenta años después, un modelo como Whisper transcribe decenas de idiomas en un portátil.",
                "fuente": "Wikipedia · Speech recognition (historia)",
                "url": "https://en.wikipedia.org/wiki/Speech_recognition#History"
            },
            {
                "tipo": "caso",
                "titulo": "Transcripciones que inventan frases",
                "texto": "En 2024 una investigación de Associated Press recogió que varios investigadores habían encontrado frases inventadas, algunas con comentarios violentos o tratamientos médicos inexistentes, en transcripciones hechas con Whisper, incluso en herramientas usadas en hospitales. Por eso en esta unidad se mide el error de la transcripción y se revisan los tramos dudosos.",
                "fuente": "Fortune (AP) · Whisper hallucinations in hospitals",
                "url": "https://fortune.com/2024/10/26/openai-transcription-tool-whisper-hallucination-rate-ai-tools-hospitals-patients-doctors/"
            }
        ],
        "ud06-asistentes": [
            {
                "tipo": "sabias",
                "titulo": "ELIZA, el primer asistente conversacional",
                "texto": "Entre 1964 y 1966 Joseph Weizenbaum programó en el MIT ELIZA, que imitaba a un psicoterapeuta con reglas sencillas que reformulaban las frases de la persona. Le sorprendió que muchas personas, incluida su secretaria, le atribuyeran comprensión y quisieran hablar con ella a solas. Era un asistente basado en reglas, como los de esta unidad.",
                "fuente": "Wikipedia · ELIZA",
                "url": "https://es.wikipedia.org/wiki/ELIZA"
            },
            {
                "tipo": "caso",
                "titulo": "La aerolínea que respondió por su chatbot",
                "texto": "En febrero de 2024 un tribunal civil de la Columbia Británica obligó a Air Canada a compensar a un cliente al que el asistente de su web había informado mal sobre las tarifas por duelo. La aerolínea alegó que el chatbot era responsable de sus propias respuestas, y el tribunal lo rechazó: la empresa responde de toda la información de su web.",
                "fuente": "CTV News · Air Canada's chatbot gave a B.C. man the wrong information",
                "url": "https://www.ctvnews.ca/vancouver/article/air-canadas-chatbot-gave-a-bc-man-the-wrong-information-now-the-airline-has-to-pay-for-the-mistake/"
            }
        ]
    },
    "pro": {
        "ud01-toma-de-contacto": [
            i(S, "El primer «Hola, mundo»",
              "La costumbre de empezar con un programa que escribe «Hola, mundo» viene de Brian Kernighan: lo usó en 1972 en un tutorial del lenguaje B, y el libro de C de 1978 lo hizo famoso. Tu primer programa en C# sigue esa tradición.",
              "Wikipedia · \"Hello, World!\" program", "https://en.wikipedia.org/wiki/%22Hello,_World!%22_program"),
            i(C, "Un «bug» de verdad",
              "El 9 de septiembre de 1947, el equipo del ordenador Harvard Mark II encontró una polilla atrapada en un relé. La pegaron en el cuaderno con la nota «primer caso real de un bicho encontrado». La palabra «bug» ya se usaba antes para los fallos, y por eso les hizo gracia.",
              "Smithsonian · Log Book With Computer Bug", "https://www.si.edu/object/log-book-computer-bug:nmah_334663"),
        ],
        "ud02-estructuras-de-control": [
            i(S, "La carta que arrinconó al goto",
              "En 1968 Edsger Dijkstra publicó una carta titulada «Go To Statement Considered Harmful». Defendía que los saltos hacen los programas difíciles de seguir. Hoy casi todo se escribe con if, while y for.",
              "Wikipedia · Considered harmful", "https://en.wikipedia.org/wiki/Considered_harmful"),
            i(C, "Un if sin llaves en millones de iPhone",
              "En 2014 Apple corrigió un fallo grave de seguridad en iOS: una línea «goto fail;» estaba repetida debajo de un if sin llaves. La segunda se ejecutaba siempre y se saltaba una comprobación de la conexión segura. Por eso conviene poner siempre las llaves.",
              "ImperialViolet · Apple's SSL/TLS bug", "https://www.imperialviolet.org/2014/02/22/applebug.html"),
        ],
        "ud03-tipos-de-datos": [
            i(S, "0,1 + 0,2 no es 0,3",
              "En C#, 0.1 + 0.2 con double da 0.30000000000000004. No es un fallo del lenguaje: esos números no se pueden escribir de forma exacta en binario. Hay una web dedicada solo a esto, con el resultado en decenas de lenguajes.",
              "0.30000000000000004.com", "https://0.30000000000000004.com/"),
            i(C, "Un cohete perdido por una conversión",
              "En 1996 el primer Ariane 5 se destruyó unos 40 segundos después de despegar. El programa intentó guardar un número de 64 bits con decimales en un entero de 16 bits, y no cabía. El código venía del Ariane 4, donde ese valor nunca era tan grande.",
              "Wikipedia · Ariane flight V88", "https://en.wikipedia.org/wiki/Ariane_flight_V88"),
        ],
        "ud04-arrays-y-cadenas": [
            i(S, "¿Por qué se empieza a contar en cero?",
              "Dijkstra lo explicó en 1982 en una nota manuscrita: si un intervalo incluye el principio y excluye el final, al empezar en 0 los índices de N elementos cumplen 0 ≤ i < N. Es justo la condición que escribes en el for.",
              "E. W. Dijkstra · Why numbering should start at zero", "https://www.cs.utexas.edu/~EWD/transcriptions/EWD08xx/EWD831.html"),
            i(C, "Heartbleed: leer más allá del final",
              "En 2014 se descubrió que OpenSSL, la biblioteca que protege buena parte de la web, no comprobaba la longitud que le pedían y devolvía memoria de más, a veces con contraseñas. En C# un array no te deja: salta IndexOutOfRangeException.",
              "OWASP · Heartbleed Bug", "https://owasp.org/www-community/vulnerabilities/Heartbleed_Bug"),
        ],
        "ud05-funciones": [
            i(S, "Un juego que duraría más que el universo",
              "El matemático Édouard Lucas presentó las Torres de Hanói en 1883. Con recursividad se resuelven en pocas líneas, pero 64 discos piden 2⁶⁴ − 1 movimientos: a uno por segundo, unos 585 000 millones de años.",
              "MacTutor · The Towers of Hanoi", "https://mathshistory.st-andrews.ac.uk/Extras/Hanoi/"),
            i(C, "Dos programas que no hablaban la misma unidad",
              "En 1999 la NASA perdió la sonda Mars Climate Orbiter: un programa entregaba los datos en unidades inglesas y otro los leía como si fueran métricas. Una función debe dejar claro qué recibe y qué devuelve, también las unidades.",
              "NASA · The Mars Climate Orbiter Mishap", "https://sma.nasa.gov/docs/default-source/safety-messages/safetymessage-2009-08-01-themarsclimateorbitermishap.pdf"),
        ],
        "ud06-poo": [
            i(S, "Los objetos nacieron para hacer simulaciones",
              "Las clases, los objetos y la herencia aparecieron en Simula 67, creado en Noruega por Ole-Johan Dahl y Kristen Nygaard para simular sistemas reales. Ambos recibieron el premio Turing.",
              "Wikipedia · Simula", "https://en.wikipedia.org/wiki/Simula"),
            i(C, "Reutilizar código sin conocerlo",
              "En 2012 la empresa Knight Capital perdió unos 440 millones de dólares en 45 minutos. Una actualización incompleta despertó un código antiguo que seguía en un servidor y que empezó a comprar y vender sin control.",
              "Fortune · Why Knight lost $440 million in 45 minutes", "https://fortune.com/2012/08/02/why-knight-lost-440-million-in-45-minutes/"),
        ],
        "ud07-memoria-y-funcional": [
            i(S, "La calculadora que trabajaba con una pila",
              "La HP-35, de 1972, fue la primera calculadora científica de bolsillo y no tenía tecla «=». Usaba una pila: para sumar tecleabas los dos números y después el signo +, que sacaba los dos y dejaba el resultado.",
              "Wikipedia · HP-35", "https://en.wikipedia.org/wiki/HP-35"),
            i(C, "Bloquear una web llenando un diccionario",
              "En 2011 dos investigadores demostraron que se podía dejar sin servicio una web enviándole claves preparadas para chocar en su tabla hash: el diccionario se volvía lentísimo. Microsoft publicó un parche urgente para ASP.NET esa misma semana.",
              "SANS · Hash collisions vulnerability in web servers", "https://isc.sans.edu/diary/12286"),
        ],
        "ud08-ficheros": [
            i(S, "Una máquina de escribir dentro de tus ficheros",
              "Windows termina cada línea con dos caracteres (CR y LF) y Linux con uno (LF). La pareja viene de los teletipos: uno devolvía el carro al principio y el otro avanzaba el papel.",
              "Coding Horror · The Great Newline Schism", "https://blog.codinghorror.com/the-great-newline-schism"),
            i(C, "Toy Story 2 se salvó por una copia en casa",
              "Durante la producción, una orden de borrado eliminó casi toda la película de los servidores de Pixar, y las copias de seguridad no funcionaban bien. La salvó una trabajadora que tenía una copia en el ordenador de su casa.",
              "The Next Web · How Pixar's Toy Story 2 was deleted twice", "https://thenextweb.com/media/2012/05/21/how-pixars-toy-story-2-was-deleted-twice-once-by-technology-and-again-for-its-own-good/amp/"),
        ],
        "ud09-bibliotecas-y-winforms": [
            i(S, "El día que se acaban los segundos",
              "Muchos sistemas cuentan el tiempo en segundos desde el 1 de enero de 1970. Si lo guardan en un entero de 32 bits, el contador se desborda el 19 de enero de 2038 y salta a 1901.",
              "Columbia University · Y2038", "https://www.cs.columbia.edu/~smb/blog/2020-01/2020-01-19.html"),
            i(C, "Una expresión regular tumbó media web",
              "El 2 de julio de 2019 Cloudflare activó una regla con una expresión regular mal pensada. Agotó la CPU de sus servidores en todo el mundo y dejó caídas miles de webs durante casi media hora.",
              "Cloudflare · Details of the outage on July 2, 2019", "https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019"),
        ],
        "ud10-serializacion": [
            i(S, "JSON, prohibido para hacer el mal",
              "La licencia que Douglas Crockford escribió para JSON incluye la frase «el software se usará para el Bien, no para el Mal». Parece una broma, pero algunas distribuciones de software libre la rechazan porque limita el uso.",
              "SPDX · JSON License", "https://spdx.org/licenses/JSON"),
            i(C, "Microsoft retiró su propio serializador",
              "BinaryFormatter sirvió durante años para guardar objetos en .NET, pero abrir un fichero manipulado podía ejecutar código ajeno. Desde .NET 9 ya no se incluye. Deserializar datos que no controlas es peligroso.",
              "Microsoft · BinaryFormatter removed from .NET 9", "https://devblogs.microsoft.com/dotnet/binaryformatter-removed-from-dotnet-9"),
        ],
        "ud11-bases-de-datos": [
            i(S, "MySQL y MariaDB son dos hermanas",
              "Michael Widenius llamó a MySQL como a su hija My. Cuando creó una versión alternativa, la llamó MariaDB por su otra hija, Maria.",
              "MariaDB · Why is the software called MariaDB?", "https://mariadb.com/kb/en/why-is-the-software-called-mariadb/"),
            i(C, "400 000 libras por una consulta mal hecha",
              "En 2015 unos atacantes robaron datos de más de 150 000 clientes de la operadora TalkTalk con inyección SQL en unas páginas antiguas. El regulador británico la multó con 400 000 libras. Se evita con consultas con parámetros.",
              "Wikipedia · 2015 TalkTalk data breach", "https://en.wikipedia.org/wiki/2015_TalkTalk_data_breach"),
        ],
    },
    "lmsgi": {
        "ud01-introduccion": [
            i(S, "GML son tres apellidos",
              "El primer lenguaje de marcas de IBM se llamó GML, de Generalized Markup Language. Las letras también son las iniciales de sus autores: Goldfarb, Mosher y Lorie. De GML salió SGML, y de ahí HTML y XML.",
              "Wikipedia · IBM Generalized Markup Language", "https://en.wikipedia.org/wiki/IBM_Generalized_Markup_Language"),
            i(C, "Un carácter que bloqueaba el iPhone",
              "En febrero de 2018, recibir un mensaje con cierto carácter del idioma telugu cerraba las aplicaciones de iPhone y Mac. El sistema no sabía dibujar esa combinación de Unicode. Apple tuvo que publicar una actualización.",
              "MacRumors · Apple releases iOS 11.2.6", "https://www.macrumors.com/2018/02/19/apple-releases-ios-11-2-6/"),
        ],
        "ud02-html": [
            i(S, "La primera web sigue publicada",
              "El CERN conserva en internet la primera página web, creada por Tim Berners-Lee. Mira su código fuente: ya hay títulos, enlaces y listas como los que escribes tú.",
              "CERN · Restoring the first website", "https://first-website.web.cern.ch"),
            i(C, "Pedir una pizza sin ver la pantalla",
              "Guillermo Robles, una persona ciega, denunció a Domino's porque su lector de pantalla no podía usar la web para hacer un pedido. En 2019 el Tribunal Supremo de Estados Unidos rechazó el recurso de la empresa y el caso siguió adelante. La accesibilidad también es una obligación legal.",
              "CNBC · Domino's y el Tribunal Supremo", "https://www.cnbc.com/2019/10/07/dominos-supreme-court.html"),
        ],
        "ud03-css": [
            i(S, "CSS empezó como un mensaje de correo",
              "Håkon Wium Lie propuso las hojas de estilo en cascada el 10 de octubre de 1994, cuando la web casi no tenía forma de cambiar colores ni letras. La propuesta original todavía se puede leer.",
              "W3C · Cascading HTML style sheets, a proposal", "https://www.w3.org/People/howcome/p/cascade.html"),
            i(C, "Un mismo HTML, cientos de diseños",
              "En 2003 Dave Shea creó CSS Zen Garden: todos sus diseños comparten el mismo HTML y solo cambia el CSS. Convenció a muchos profesionales de separar contenido y aspecto. Ábrelo y prueba varios diseños.",
              "CSS Zen Garden", "https://csszengarden.com/"),
        ],
        "ud04-xml": [
            i(S, "Tus trabajos de Word son XML",
              "Un fichero .docx es un ZIP con documentos XML dentro. Haz una copia, cambia la extensión a .zip, ábrela y busca word/document.xml: verás tu texto entre etiquetas.",
              "FileFormat · What is a DOCX file?", "https://docs.fileformat.com/word-processing/docx"),
            i(C, "El ataque de los mil millones de risas",
              "Un XML de menos de 1 KB puede ocupar casi 3 GB de memoria: define una entidad con «lol» y otras que la repiten diez veces cada una, una dentro de otra. Por eso muchos programas desactivan las DTD en los ficheros que reciben.",
              "Wikipedia · Billion laughs attack", "https://en.wikipedia.org/wiki/Billion_laughs_attack"),
        ],
        "ud05-javascript": [
            i(S, "Diez días de mayo de 1995",
              "Brendan Eich escribió el prototipo de JavaScript en diez días para el navegador Netscape. Se llamó Mocha y después LiveScript. El nombre final fue marketing: Java estaba de moda, pero son lenguajes distintos.",
              "IEEE Computer Society · JavaScript: designing a language in 10 days", "https://www.computer.org/publications/tech-news/computing-conversations/javascript-designing-a-language-in-10-days"),
            i(C, "Once líneas que rompieron internet",
              "En marzo de 2016 un programador retiró del repositorio npm su paquete left-pad, que solo añadía espacios a la izquierda de un texto. Miles de proyectos dependían de él, directa o indirectamente, y dejaron de funcionar.",
              "Wikipedia · npm left-pad incident", "https://en.wikipedia.org/wiki/Npm_left-pad_incident"),
        ],
        "ud06-php": [
            i(S, "PHP nació para un currículum",
              "Rasmus Lerdorf creó PHP para saber cuánta gente visitaba su currículum en la web. Las siglas eran Personal Home Page. Hoy significan PHP: Hypertext Preprocessor.",
              "php.net · History of PHP", "https://www.php.net/manual/en/history.php.php"),
            i(C, "Alguien intentó colar una puerta trasera en PHP",
              "En marzo de 2021 aparecieron dos cambios maliciosos en el código oficial de PHP, firmados con el nombre de sus propios autores. Se detectaron en pocas horas, antes de publicarse, y el proyecto trasladó su código a GitHub.",
              "WeLiveSecurity · Backdoor added to PHP source code", "https://welivesecurity.com/2021/03/30/backdoor-php-source-code-git-server-breach"),
        ],
    },
    "sostenibilidad": {
        "ud01-sostenibilidad-asg": [
            i(S, "La definición de sostenibilidad es de 1987",
              "La Asamblea General de la ONU encargó un informe a una comisión que dirigía Gro Harlem Brundtland, primera ministra de Noruega. Se publicó en 1987 con el título «Nuestro futuro común», y su frase sobre las generaciones futuras es la que se sigue usando hoy.",
              "BBVA · Qué es el informe Brundtland", "https://www.bbva.com/es/sostenibilidad/nuestro-futuro-comun-que-es-el-informe-brundtland-y-como-creo-los-cimientos-del-desarrollo-sostenible/"),
            i(C, "25 millones de multa por presumir de verde",
              "En abril de 2025, la fiscalía de Fráncfort multó con 25 millones de euros a DWS, la gestora de fondos de Deutsche Bank, por anunciarse como líder en inversión sostenible sin que la realidad lo respaldara. Los datos ASG se comprueban.",
              "The Irish Times · DWS fined over greenwashing", "https://www.irishtimes.com/business/2025/04/02/deutsche-banks-asset-manager-fined-25mn-over-greenwashing-scandal/"),
        ],
        "ud02-retos": [
            i(S, "Una fila de camiones que da la vuelta al mundo",
              "En 2022 se generaron 62 millones de toneladas de residuos electrónicos. Caben en 1,55 millones de camiones de 40 toneladas: puestos en fila, rodearían el ecuador.",
              "UIT · Global E-waste Monitor 2024", "https://www.itu.int/en/mediacentre/pages/pr-2024-03-20-e-waste-recycling.aspx"),
            i(C, "El agua que bebe la nube en Huesca",
              "Una investigación de 2025 comparó el agua industrial de Huesca antes y después de abrir un centro de datos de Amazon. El consumo había subido 62 millones de litros al año, cuando la previsión era de 36.",
              "El País y Pulitzer Center · El consumo de agua de la IA", "https://pulitzercenter.org/es/stories/descifrando-el-consumo-de-agua-de-la-ia-asi-oculta-amazon-cuanto-bebe-su-nube-en-espana"),
        ],
        "ud03-profesion": [
            i(S, "Quitar 20 kB también cuenta",
              "Danny van Kooten mantiene complementos de WordPress instalados en más de dos millones de webs. Al quitar de uno una dependencia de JavaScript de 20 kB, calculó un ahorro de unos 59.000 kg de CO₂ al mes. Es una estimación suya, pero enseña el efecto de la escala.",
              "Danny van Kooten · CO2 emissions on the web", "https://dannyvankooten.com/website-carbon-emissions/"),
            i(C, "El programa que sabía cuándo lo examinaban",
              "Volkswagen instaló en unos 11 millones de coches un software que detectaba la prueba de emisiones y solo entonces contaminaba menos. Se descubrió en 2015. Alguien escribió ese código: la ética también es parte del oficio.",
              "Wikipedia · Volkswagen emissions scandal", "https://en.wikipedia.org/wiki/Volkswagen_emissions_scandal"),
        ],
        "ud04-economia-circular": [
            i(S, "Medallas hechas con móviles viejos",
              "Las medallas de Tokio 2020 salieron de 78.985 toneladas de aparatos donados, entre ellos 6,21 millones de móviles. De ahí se sacaron 32 kg de oro, 3.500 kg de plata y 2.200 kg de bronce.",
              "El Independiente · Las medallas de Tokio", "https://www.elindependiente.com/deportes/2021/07/24/las-medallas-de-tokio-78-985-toneladas-de-basura-electronica-convertidas-en-oro-plata-y-bronce/"),
            i(C, "El iPhone que iba más lento sin avisar",
              "En febrero de 2020 Francia multó a Apple con 25 millones de euros. Una actualización frenaba los iPhone con la batería gastada y la empresa no lo había dicho, así que mucha gente no sabía que bastaba con cambiar la batería.",
              "TechCrunch · Apple fined for throttling old iPhones", "https://techcrunch.com/2020/02/07/apple-fined-27-million-for-throttling-old-iphones-without-telling-users"),
        ],
        "ud05-actividad-sostenible": [
            i(S, "Servidores que esperan a que salga el sol",
              "Desde 2020, Google mueve tareas que no corren prisa, como procesar vídeos, a las horas del día con más energía eólica y solar. El trabajo es el mismo, pero con menos emisiones.",
              "Google · Our data centers now work harder when the sun shines and wind blows", "https://blog.google/inside-google/infrastructure/data-centers-work-harder-sun-shines-wind-blows"),
            i(C, "Prometer es fácil, medir es otra cosa",
              "Microsoft se propuso ser negativa en carbono en 2030. En un solo año sus emisiones subieron un 25,1 %, de 16,2 a 20,3 millones de toneladas, por los centros de datos para IA. Lo sabemos porque publica los datos.",
              "The Next Web · Microsoft emissions", "https://thenextweb.com/news/microsoft-emissions-25-percent-ai-data-centres"),
        ],
        "ud06-plan-sostenibilidad": [
            i(S, "Hay un tope a lo que te pueden preguntar",
              "Las grandes empresas piden datos de sostenibilidad a sus proveedores. La norma voluntaria europea pone un límite: a una empresa de hasta 1.000 personas no le pueden exigir más de lo que recoge esa norma.",
              "BOE · DOUE-L-2026-81429", "https://www.boe.es/buscar/doc.php?id=DOUE-L-2026-81429"),
            i(C, "Un millón de euros por decir «ecológico» sin pruebas",
              "En agosto de 2025, la autoridad italiana de la competencia multó con un millón de euros a la empresa que gestiona la web de Shein en Europa, por mensajes ambientales vagos, exagerados o engañosos.",
              "AGCM · Nota de prensa PS12709", "https://en.agcm.it/en/media/press-releases/2025/8/PS12709"),
        ],
    },
    "sri": {
        'ud01-dhcp': [
            i(S, 'Antes de DHCP hubo que esperar ocho años',
              'BOOTP se publicó en 1985 para que un equipo sin disco pudiera averiguar su dirección al arrancar, pero alguien tenía que apuntarla antes a mano. DHCP llegó en 1993 con la idea que faltaba: prestar direcciones por un tiempo.',
              'RFC 951 · Bootstrap Protocol', 'https://www.rfc-editor.org/rfc/rfc951'),
            i(C, 'Un DHCP que sacaba el tráfico de la VPN',
              'En mayo de 2024 se publicó TunnelVision (CVE-2024-3661). Un servidor DHCP malicioso usa la opción 121, la de las rutas, para que el tráfico de la víctima salga fuera de su VPN sin que se corte la conexión.',
              'Zscaler · CVE-2024-3661', 'https://www.zscaler.com/es/blogs/security-research/cve-2024-3661-k-tunnelvision-exposes-vpn-bypass-vulnerability'),
        ],
        'ud02-dns': [
            i(S, 'El primer .com no fue de ninguna tienda',
              'El 15 de marzo de 1985 se registró symbolics.com, de una empresa de ordenadores de Massachusetts. Es el dominio .com más antiguo.',
              'NBC News · El primer .com', 'https://www.nbcnews.com/news/amp/wbna35876688'),
            i(C, 'El día que cayeron los nombres',
              'El 21 de octubre de 2016, un ataque con miles de cámaras y routers infectados por Mirai saturó a Dyn, que daba DNS a Twitter, Netflix y otras muchas webs. Los servidores funcionaban, pero nadie encontraba su dirección.',
              'Wikipedia · DDoS attacks on Dyn', 'https://en.wikipedia.org/wiki/DDoS_attacks_on_Dyn'),
        ],
        'ud03-web': [
            i(S, 'Existe un código para las teteras',
              'El 1 de abril de 1998 se publicó en broma un protocolo para controlar cafeteras. Si se le pide café a una tetera, contesta 418: «soy una tetera». La broma sigue en la documentación de HTTP.',
              "MDN · 418 I'm a teapot", 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/418'),
            i(C, 'El certificado raíz que caducó en 2021',
              "El 30 de septiembre de 2021 caducó la raíz en la que se apoyaba Let's Encrypt para los equipos antiguos. Los que no tenían su almacén de certificados al día empezaron a rechazar webs que estaban bien configuradas.",
              "Let's Encrypt · DST Root CA X3 expiration", 'https://letsencrypt.org/docs/dst-root-ca-x3-expiration-september-2021/'),
        ],
        'ud04-archivos': [
            i(S, 'FTP es más antiguo que TCP/IP',
              'La primera versión de FTP es de abril de 1971 y la escribió Abhay Bhushan para ARPANET, años antes de que existiera TCP/IP.',
              'RFC 114 · A File Transfer Protocol', 'https://www.rfc-editor.org/rfc/rfc114'),
            i(C, 'MOVEit: el programa seguro para enviar archivos',
              'En 2023, el grupo Cl0p aprovechó una inyección SQL en MOVEit, un programa que las empresas usaban para enviar archivos confidenciales. Afectó a más de 2000 organizaciones. El cifrado no sirve de mucho si falla la aplicación que lo rodea.',
              'Wikipedia · 2023 MOVEit data breach', 'https://en.wikipedia.org/wiki/2023_MOVEit_data_breach'),
        ],
        'ud05-correo': [
            i(S, 'La arroba la eligió Ray Tomlinson en 1971',
              'Necesitaba separar el nombre de la persona del nombre del ordenador, y buscó en el teclado un signo que nadie usara en su nombre. Así envió el primer correo entre dos máquinas.',
              'Wikipedia · Ray Tomlinson', 'https://en.wikipedia.org/wiki/Ray_Tomlinson'),
            i(C, 'Gmail cierra la puerta a quien no se identifica',
              'Desde el 1 de febrero de 2024, Gmail exige SPF, DKIM y DMARC a quien envía más de 5000 mensajes al día a sus usuarios. Al resto le pide al menos SPF o DKIM.',
              'Google · Requisitos para remitentes', 'https://support.google.com/mail/answer/81126?hl=es'),
        ],
        'ud06-mensajeria': [
            i(S, 'Septiembre de 1993 no ha terminado',
              'Cada septiembre, los estudiantes nuevos llegaban a Usenet y tardaban unas semanas en aprender las costumbres. En 1993, AOL abrió la puerta a todos sus clientes y la llegada de gente nueva ya no paró. Se conoce como el septiembre eterno.',
              'Wikipedia · Eternal September', 'https://en.wikipedia.org/wiki/Eternal_September'),
            i(C, 'Dos millones de conexiones en un servidor',
              'En enero de 2012, WhatsApp contó que un solo servidor suyo mantenía más de dos millones de conexiones a la vez, con FreeBSD y Erlang.',
              'Blog de WhatsApp · 1 million is so 2011', 'https://blog.whatsapp.com/1-million-is-so-2011'),
        ],
        'ud07-audio': [
            i(S, 'La palabra «podcasting» nació para rellenar una frase',
              'En febrero de 2004, el periodista Ben Hammersley buscaba en The Guardian un nombre para la radio que se descarga y propuso varios. Uno de ellos era «podcasting».',
              'Podnews · History of the word podcast', 'https://podnews.net/article/history-of-word-podcast'),
            i(C, 'Un certificado caducado deja en silencio a Spotify',
              'El 30 de mayo de 2022 caducó un certificado de Megaphone, la plataforma de pódcast de Spotify. Sus programas estuvieron horas sin poder descargarse. Nadie había atacado nada: faltó renovarlo.',
              'NPR · A Spotify publisher was down', 'https://www.npr.org/2022/05/31/1102320291/a-spotify-publisher-was-down-monday-night-the-culprit-a-lapsed-security-certific'),
        ],
        'ud08-video': [
            i(S, 'La primera cámara web vigilaba una cafetera',
              'En 1991, en la Universidad de Cambridge, un grupo apuntó una cámara a la cafetera para no levantarse en vano. En 1993 pasó a la web y estuvo encendida hasta agosto de 2001.',
              'Wikipedia · Trojan Room coffee pot', 'https://en.wikipedia.org/wiki/Trojan_Room_coffee_pot'),
            i(C, 'Cuando cualquiera podía entrar en la clase',
              'En la primavera de 2020, con las clases en línea recién estrenadas, el FBI avisó de intrusos que entraban en videollamadas ajenas. Pedía no publicar los enlaces, poner contraseña y usar la sala de espera.',
              'FBI IC3 · Aviso del 1 de abril de 2020', 'https://www.ic3.gov/media/2020/200401.aspx'),
        ],
    },
}

# Carpeta del repositorio de cada asignatura y su carpeta de contenido en castellano
REPOS = {
    "gbd": ("GBD", "content.es"), "bbdd": ("BBDD", "content.es"), "iaw": ("IAW", "content.es"),
    "sad": ("Seguridad-y-Alta-Disponibilidad", "content.es"), "asgbd": ("ASGBD", "content.es"),
    "curso-git": ("Git", "content.es"), "curso-docker": ("Docker", "content.es"), "curso-kubernetes": ("Kubernetes", "content.es"),
    "despliegue": ("Despliegue-Contenedores", "content.es"), "mantenimiento": ("Mantenimiento-Contenedores", "content.es"),
    "bbdd-nube": ("BBDD-Nube", "content.es"), "digitalizacion": ("Digitalizacion", "content"), "sostenibilidad": ("Sostenibilidad", "content.es"), "sri": ("SRI", "content.es"),
    "devops": ("Metodologia-DevOps", "content.es"), "integracion": ("Integracion-Continua", "content.es"),
    "redes": ("Planificacion-Redes", "content.es"), "acceso": ("Acceso--Datos", "content.es"),
    "incidentes": ("Incidentes-Seguridad", "content.es"), "normativa": ("Normativa-Seguridad", "content.es"),
    "hacking": ("Hacking-Etico", "content.es"),
    "ia-aa": ("IA-Aprendizaje-Automatico", "content.es"),
    "etl": ("ETL-Datos", "content.es"),
    "depuracion": ("Depuracion-Datos", "content.es"),
    "modelos-aa": ("Modelos-AA", "content.es"),
    "componentes-aa": ("Componentes-AA", "content.es"),
    "analitica": ("Analitica-Datos", "content.es"),
    "pro": ("Programacion", "content.es"), "lmsgi": ("LM", "content.es"),
}


def pagina(contenido, unidad):
    """Primera página de teoría de la unidad (la de nombre más corto), o su primera subpágina."""
    d = os.path.join(contenido, unidad)
    teoria = sorted((f for f in os.listdir(d) if "teoria" in f and f.endswith(".md")), key=lambda f: (len(f), f))
    if teoria:
        return f"{unidad}/{teoria[0]}"
    sub = sorted(f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f, "index.md")))
    return f"{unidad}/{sub[0]}/index.md" if sub else f"{unidad}/_index.md"


def main():
    aqui = os.path.dirname(os.path.abspath(__file__))
    base = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(aqui))
    # Claves ya publicadas: si una web no está clonada, se conserva la página que tenía cada unidad
    previo, ajenas = {}, {}
    salida = os.path.join(aqui, "fp_curiosidades.json")
    if os.path.exists(salida):
        with open(salida, encoding="utf-8") as f:
            anterior = json.load(f)
        previo = {(sid, k.split("/")[0]): k for sid, ps in anterior.items() for k in ps}
        # Las webs cuyas cajas se escriben en su propio repositorio no están en CURIOSIDADES: se mantienen
        ajenas = {sid: ps for sid, ps in anterior.items() if sid not in CURIOSIDADES}
    todo = {}
    for sid, unidades in CURIOSIDADES.items():
        repo, cont = REPOS[sid]
        raiz = next((os.path.join(base, n) for n in (repo, repo.lower()) if os.path.isdir(os.path.join(base, n))), None)
        paginas = {}
        for u, items in unidades.items():
            assert len(items) % 2 == 0 and [x["tipo"] for x in items] == [S, C] * (len(items) // 2), (sid, u)
            clave = pagina(os.path.join(raiz, cont), u) if raiz else previo.get((sid, u), u)
            paginas[clave] = items
        todo[sid] = paginas
        if raiz:
            os.makedirs(os.path.join(raiz, "data"), exist_ok=True)
            with open(os.path.join(raiz, "data", "fp_curiosidades.json"), "w", encoding="utf-8") as f:
                json.dump({"paginas": paginas}, f, ensure_ascii=False, indent=1)
            print(f"{repo}: {len(paginas)} unidades")
    todo.update(ajenas)
    with open(os.path.join(aqui, "fp_curiosidades.json"), "w", encoding="utf-8") as f:
        json.dump(todo, f, ensure_ascii=False, indent=1)
    # Para la portada del portal: cada caja con su asignatura y el enlace a la página donde aparece
    sys.path.insert(0, aqui)
    from datos import ASIGNATURAS
    lista = []
    for sid, paginas in todo.items():
        a = ASIGNATURAS[sid]
        for ruta, items in paginas.items():
            web = a["web"] + ruta.lower().replace("/index.md", "/").replace("/_index.md", "/").removesuffix(".md").rstrip("/") + "/"
            for x in items:
                lista.append({"a": a["nombre"], "w": web, **x})
    os.makedirs(os.path.join(os.path.dirname(aqui), "js"), exist_ok=True)
    with open(os.path.join(os.path.dirname(aqui), "js", "curiosidades.js"), "w", encoding="utf-8") as f:
        f.write("/* Generado por tools/curiosidades.py: no editar a mano */\nwindow.FPC=" + json.dumps(lista, ensure_ascii=False) + ";\n")
    # mapa.html es un único fichero (también se publica como artefacto): lleva la lista dentro
    mapa = os.path.join(os.path.dirname(aqui), "mapa.html")
    m = open(mapa, encoding="utf-8").read()
    a, b = m.index("/*FPC*/") + 7, m.index("/*/FPC*/")
    m = m[:a] + "const FPC=" + json.dumps(lista, ensure_ascii=False, separators=(",", ":")) + ";" + m[b:]
    open(mapa, "w", encoding="utf-8").write(m)
    print("Total:", sum(len(p) for p in todo.values()) * 2, "cajas")


if __name__ == "__main__":
    main()
