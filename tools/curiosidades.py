"""Curiosidades («¿Sabías que…?») y casos reales de cada unidad.

Fuente de verdad. `python3 tools/curiosidades.py` genera tools/fp_curiosidades.json
y, si las webs están clonadas al lado (../GBD, ../Docker…), copia a cada una su
data/fp_curiosidades.json con solo sus páginas. Cada unidad lleva una curiosidad
(«sabias») y un caso real («caso»), con una fuente pública que lo respalda.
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
        ],
        "UD02": [
            i(S, "La regla 3-2-1",
              "Tres copias de los datos, en dos soportes distintos y una fuera de la oficina. La popularizó el fotógrafo Peter Krogh y hoy es la recomendación básica de casi cualquier plan de copias.",
              "Backblaze · The 3-2-1 backup strategy", "https://www.backblaze.com/blog/the-3-2-1-backup-strategy/"),
            i(C, "El incendio de OVHcloud en Estrasburgo",
              "En marzo de 2021 un incendio destruyó el centro de datos SBG2 de OVHcloud. Muchos clientes que tenían las copias en el mismo edificio que los servidores lo perdieron todo: la copia «fuera de la oficina» de la regla 3-2-1 no era teoría.",
              "Wikipedia · OVHcloud", "https://es.wikipedia.org/wiki/OVHcloud"),
        ],
        "UD03": [
            i(S, "Antes de Turing, Polonia",
              "La máquina Enigma la descifraron primero los criptólogos polacos, con Marian Rejewski, en 1932. Su trabajo llegó a Bletchley Park, donde Alan Turing y su equipo lo ampliaron durante la Segunda Guerra Mundial.",
              "Wikipedia · Enigma (máquina)", "https://es.wikipedia.org/wiki/Enigma_(m%C3%A1quina)"),
            i(C, "Heartbleed",
              "En 2014 se descubrió un fallo en OpenSSL que permitía leer trozos de memoria de servidores HTTPS, incluidas claves privadas y contraseñas. Afectó a una parte enorme de los servidores seguros de Internet y obligó a renovar certificados en masa.",
              "Wikipedia · Heartbleed", "https://es.wikipedia.org/wiki/Heartbleed"),
        ],
        "UD04": [
            i(S, "El gusano que creó el CERT",
              "En 1988 el gusano de Morris infectó unos 6000 ordenadores, cerca del 10 % de Internet entonces, aprovechando servicios mal configurados. A raíz de él nació el primer equipo de respuesta a incidentes, el CERT.",
              "Wikipedia · Gusano Morris", "https://es.wikipedia.org/wiki/Gusano_Morris"),
            i(C, "Equifax y un parche de dos meses",
              "En 2017 atacantes entraron en Equifax por una vulnerabilidad de Apache Struts que tenía parche desde hacía dos meses. Se expusieron datos de unos 147 millones de personas. Fortificar es, sobre todo, parchear a tiempo.",
              "Wikipedia · 2017 Equifax data breach", "https://en.wikipedia.org/wiki/2017_Equifax_data_breach"),
        ],
        "UD05": [
            i(S, "Un descuadre de 75 céntimos",
              "En 1986 el astrónomo Cliff Stoll investigó un descuadre de 75 centavos en la contabilidad de su laboratorio y acabó destapando a un intruso que vendía información al KGB. Lo cuenta en el libro «The Cuckoo's Egg»: monitorizar los registros funciona.",
              "Wikipedia · The Cuckoo's Egg", "https://en.wikipedia.org/wiki/The_Cuckoo%27s_Egg_(book)"),
            i(C, "Las alertas que nadie atendió en Target",
              "En 2013 el sistema de detección de la cadena Target avisó del malware que robaba tarjetas, pero nadie reaccionó a tiempo. Se robaron datos de unos 40 millones de tarjetas. Detectar no basta: hay que responder.",
              "CBS News · Target ignored hacking warnings", "https://www.cbsnews.com/news/target-ignored-systems-hacking-warnings-report-says/"),
        ],
        "UD06": [
            i(S, "El nombre viene de la construcción",
              "Un cortafuegos (firewall) es en origen el muro que impide que un incendio pase de un edificio a otro. Los primeros filtros de paquetes en redes aparecieron a finales de los años 80.",
              "Wikipedia · Cortafuegos (informática)", "https://es.wikipedia.org/wiki/Cortafuegos_(inform%C3%A1tica)"),
            i(C, "Colonial Pipeline y una VPN sin doble factor",
              "En 2021 un ransomware paró el mayor oleoducto de combustible de EE. UU. Los atacantes entraron por una cuenta de VPN antigua con una contraseña filtrada y sin autenticación de doble factor.",
              "Wikipedia · Colonial Pipeline ransomware attack", "https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack"),
        ],
        "UD07": [
            i(S, "Cinco nueves",
              "Una disponibilidad del 99,999 % («cinco nueves») permite solo unos 5 minutos y 15 segundos de caída al año. Con el 99 % serían más de tres días y medio.",
              "Wikipedia · High availability", "https://en.wikipedia.org/wiki/High_availability"),
            i(C, "British Airways y un enchufe",
              "En mayo de 2017 un técnico desconectó y volvió a conectar la alimentación de un centro de datos de British Airways. El pico de tensión dañó servidores y dejó en tierra a unos 75 000 pasajeros. La redundancia también hay que probarla.",
              "Data Center Knowledge · BA power supply", "https://datacenterknowledge.com/energy-power-supply/british-airways-engineer-wrongly-disconnected-data-center-power-supply"),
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
        ],
        "ud02-pods": [
            i(S, "Un pod es una manada de ballenas",
              "En inglés «pod» es un grupo de ballenas: un guiño a la ballena de Docker. Igual que una manada, un pod agrupa uno o varios contenedores que viven juntos y comparten red.",
              "Kubernetes Docs · Pods", "https://kubernetes.io/docs/concepts/workloads/pods/"),
            i(C, "Pokémon GO",
              "En 2016 Pokémon GO funcionaba sobre Google Kubernetes Engine. El tráfico del lanzamiento fue unas 50 veces mayor que el previsto y el clúster tuvo que crecer sobre la marcha.",
              "Google Cloud Blog · Bringing Pokémon GO to life", "https://cloud.google.com/blog/products/containers-kubernetes/bringing-pokemon-go-to-life-on-google-cloud"),
        ],
        "ud03-deployments": [
            i(S, "Despliegues canario",
              "El nombre viene de los mineros, que bajaban un canario a la mina para detectar gases: si el pájaro enfermaba, salían. Un despliegue canario envía la versión nueva a unos pocos usuarios primero.",
              "Wikipedia · Sentinel species", "https://en.wikipedia.org/wiki/Sentinel_species"),
            i(C, "440 millones en 45 minutos",
              "En 2012 Knight Capital desplegó a mano código nuevo en 7 de sus 8 servidores. El octavo reactivó una función antigua que lanzó millones de órdenes de bolsa por error. Perdió 440 millones de dólares en 45 minutos.",
              "Wikipedia · Knight Capital Group", "https://en.wikipedia.org/wiki/Knight_Capital_Group"),
        ],
        "ud04-services": [
            i(S, "Cada Service tiene nombre DNS",
              "Dentro del clúster un Service se encuentra como nombre.espacio.svc.cluster.local. Desde Kubernetes 1.13, CoreDNS es el DNS por defecto que resuelve esos nombres.",
              "Kubernetes Docs · DNS for Services and Pods", "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/"),
            i(C, "Seis horas sin Facebook",
              "El 4 de octubre de 2021 un cambio de configuración retiró las rutas BGP de los servidores DNS de Facebook. Facebook, Instagram y WhatsApp desaparecieron de Internet unas seis horas. Sin nombres que resolver, nadie encuentra el servicio.",
              "Engineering at Meta · Outage details", "https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/"),
        ],
        "ud05-configuracion": [
            i(S, "Un Secret no está cifrado",
              "Por defecto un Secret de Kubernetes solo está codificado en base64, que cualquiera puede decodificar. Para protegerlo de verdad hay que cifrarlo en etcd y limitar quién puede leerlo con RBAC.",
              "Kubernetes Docs · Secrets", "https://kubernetes.io/docs/concepts/configuration/secret/"),
            i(C, "La consola de Tesla",
              "En 2018 investigadores de RedLock encontraron una consola de Kubernetes de Tesla sin contraseña. Dentro había credenciales de AWS, y alguien ya las usaba para minar criptomonedas.",
              "CNBC · Hackers hijack Tesla's cloud", "https://www.cnbc.com/2018/02/21/hackers-hijack-teslas-cloud-system-to-mine-cryptocurrency-redlock.html"),
        ],
        "ud06-almacenamiento": [
            i(S, "StatefulSet se llamaba PetSet",
              "Hasta Kubernetes 1.5 (2016) el objeto para aplicaciones con estado se llamaba PetSet, de «mascota»: pods con nombre propio que no se sustituyen a la ligera, como una base de datos.",
              "Kubernetes Blog · StatefulSet", "https://kubernetes.io/blog/2016/12/statefulset-run-scale-stateful-applications-in-kubernetes/"),
            i(C, "Mascotas o ganado",
              "La metáfora «pets vs cattle» (servidores mascota, que se cuidan uno a uno, frente a ganado, que se sustituye) la popularizó Randy Bias a partir de una charla de Bill Baker. Los volúmenes persistentes existen para que los datos sobrevivan aunque el pod sea «ganado».",
              "Cloudscaling · The history of pets vs cattle", "https://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/"),
        ],
        "ud07-ingress": [
            i(S, "Gateway API, el sucesor de Ingress",
              "En octubre de 2023 la Gateway API llegó a su versión 1.0. Separa responsabilidades (quien gestiona la infraestructura y quien publica rutas) y es la evolución oficial de Ingress.",
              "Kubernetes Blog · Gateway API v1.0", "https://kubernetes.io/blog/2023/10/31/gateway-api-ga/"),
            i(C, "IngressNightmare",
              "En marzo de 2025 se publicó CVE-2025-1974, una vulnerabilidad crítica (9,8) del controlador ingress-nginx que permitía ejecutar código y leer los Secrets de todo el clúster. Miles de clústeres expuestos tuvieron que actualizar con urgencia.",
              "Kubernetes Blog · ingress-nginx CVE-2025-1974", "https://kubernetes.io/blog/2025/03/24/ingress-nginx-cve-2025-1974/"),
        ],
        "ud08-salud-recursos": [
            i(S, "¿Por qué el código 137?",
              "Cuando un contenedor supera su límite de memoria el núcleo lo mata con SIGKILL (señal 9), y el código de salida es 128 + 9 = 137. Por eso «OOMKilled» y «137» van siempre juntos.",
              "Kubernetes Docs · Assign memory resources", "https://kubernetes.io/docs/tasks/configure-pod-container/assign-memory-resource/"),
            i(C, "Una expresión regular al 100 % de CPU",
              "El 2 de julio de 2019 una regla con una expresión regular mal escrita disparó al 100 % la CPU de los servidores de Cloudflare en todo el mundo durante 27 minutos. Los límites y las sondas existen para contener estos fallos.",
              "Cloudflare Blog · Details of the July 2, 2019 outage", "https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/"),
        ],
        "ud09-helm-buenas-practicas": [
            i(S, "Helm 3 eliminó Tiller",
              "Helm nació en 2015 en un hackathon de la empresa Deis. Helm 2 necesitaba Tiller, un componente dentro del clúster con muchos permisos; Helm 3 (2019) lo eliminó, sobre todo por seguridad.",
              "Helm Blog · Helm 3 released", "https://helm.sh/blog/helm-3-released/"),
            i(C, "El día de Pi que se cayó Reddit",
              "El 14 de marzo de 2023 Reddit estuvo caído más de cinco horas tras actualizar Kubernetes a la 1.24: una etiqueta de nodo había cambiado de nombre y una configuración antigua dejó de funcionar. Prueba las actualizaciones en un entorno de pruebas.",
              "r/RedditEng · You broke Reddit: the Pi-Day outage", "https://www.reddit.com/r/RedditEng/comments/11xx5o0/you_broke_reddit_the_piday_outage/"),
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
}

# Carpeta del repositorio de cada asignatura y su carpeta de contenido en castellano
REPOS = {
    "gbd": ("GBD", "content.es"), "bbdd": ("BBDD", "content.es"), "iaw": ("IAW", "content.es"),
    "sad": ("Seguridad-y-Alta-Disponibilidad", "content.es"), "asgbd": ("ASGBD", "content.es"),
    "curso-git": ("Git", "content.es"), "curso-docker": ("Docker", "content.es"), "curso-kubernetes": ("Kubernetes", "content.es"),
    "despliegue": ("Despliegue-Contenedores", "content.es"), "mantenimiento": ("Mantenimiento-Contenedores", "content.es"),
    "bbdd-nube": ("BBDD-Nube", "content.es"), "digitalizacion": ("Digitalizacion", "content"),
    "devops": ("Metodologia-DevOps", "content.es"), "integracion": ("Integracion-Continua", "content.es"),
    "redes": ("Planificacion-Redes", "content.es"), "acceso": ("Acceso--Datos", "content.es"),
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
    todo = {}
    for sid, unidades in CURIOSIDADES.items():
        repo, cont = REPOS[sid]
        raiz = next((os.path.join(base, n) for n in (repo, repo.lower()) if os.path.isdir(os.path.join(base, n))), None)
        paginas = {}
        for u, items in unidades.items():
            assert len(items) == 2 and {x["tipo"] for x in items} == {S, C}, (sid, u)
            clave = pagina(os.path.join(raiz, cont), u) if raiz else u
            paginas[clave] = items
        todo[sid] = paginas
        if raiz:
            os.makedirs(os.path.join(raiz, "data"), exist_ok=True)
            with open(os.path.join(raiz, "data", "fp_curiosidades.json"), "w", encoding="utf-8") as f:
                json.dump({"paginas": paginas}, f, ensure_ascii=False, indent=1)
            print(f"{repo}: {len(paginas)} unidades")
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
