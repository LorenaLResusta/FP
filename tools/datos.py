"""Datos del portal: ciclos, asignaturas y relación de conceptos entre asignaturas.

Para añadir una asignatura, añádela a la lista «asignaturas» de su ciclo y ejecuta:
    python3 tools/generar.py
Una asignatura que pertenece a varios ciclos (Bases de datos, Digitalización) se escribe una vez
en ASIGNATURAS y se nombra por su clave en cada ciclo.
"""

GH = "https://lorenalresusta.github.io/"

ASIGNATURAS = {
    "gbd": {
        "nombre": "Gestión de bases de datos", "codigo": "0372", "curso": "1.º ASIR", "horas": "160 h",
        "web": GH + "GBD/",
        "resumen": "Diseño lógico y físico, SQL (DDL, consultas, modificación) y aseguramiento de la información.",
        "temas": ["SGBD", "Diseño", "SQL", "Copias y usuarios"],
    },
    "sad": {
        "nombre": "Seguridad y alta disponibilidad", "codigo": "0378", "curso": "2.º ASIR", "horas": "",
        "web": GH + "Seguridad-y-Alta-Disponibilidad/",
        "resumen": "Riesgos y marco legal, copias, criptografía, fortificación, monitorización, seguridad perimetral y alta disponibilidad.",
        "temas": ["Copias", "Criptografía", "Cortafuegos", "Alta disponibilidad"],
    },
    "iaw": {
        "nombre": "Implantación de aplicaciones web", "codigo": "0376", "curso": "2.º ASIR", "horas": "133 h",
        "web": GH + "IAW/",
        "resumen": "Servidores de aplicaciones (Apache, PHP-FPM, MariaDB), programación en PHP con bases de datos, gestores de contenidos (WordPress) y ofimática web (Nextcloud).",
        "temas": ["Apache y HTTPS", "PHP", "PHP y MariaDB", "WordPress", "Nextcloud"],
    },
    "bbdd": {
        "nombre": "Bases de datos", "codigo": "0484", "curso": "1.º DAM y DAW", "horas": "",
        "web": GH + "BBDD/",
        "resumen": "Modelo entidad/relación, modelo relacional, normalización, SQL, transacciones, PL/SQL y NoSQL.",
        "temas": ["Modelo E/R", "SQL", "PL/SQL", "NoSQL"],
    },
    "digitalizacion": {
        "nombre": "Digitalización aplicada a los sectores productivos", "codigo": "1665", "curso": "Ciclos de grado superior", "horas": "",
        "web": GH + "Digitalizacion/",
        "resumen": "Transformación digital de los sectores productivos y tecnologías habilitadoras.",
        "temas": ["Transformación digital", "Nube", "Datos"],
    },
    "despliegue": {
        "nombre": "Despliegue de plataformas de ejecución de contenedores", "codigo": "5166", "curso": "Curso de especialización", "horas": "120 h",
        "web": GH + "Despliegue-Contenedores/",
        "resumen": "Contenedores y virtualización ligera, Docker y Podman, Kubernetes, redes y almacenamiento, seguridad y monitorización.",
        "temas": ["Docker", "Kubernetes", "Redes", "Seguridad"],
    },
    "mantenimiento": {
        "nombre": "Mantenimiento del sistema de contenedores desplegado", "codigo": "5169", "curso": "Curso de especialización", "horas": "45 h",
        "web": GH + "Mantenimiento-Contenedores/",
        "resumen": "Monitorización y alarmas, validación, extracción de datos, copias y actualizaciones, y baja segura del servicio.",
        "temas": ["Prometheus", "Pruebas", "Copias", "Baja segura"],
    },
    "bbdd-nube": {
        "nombre": "Administración de bases de datos y almacenamiento en la nube", "codigo": "5162", "curso": "Curso de especialización", "horas": "100 h",
        "web": GH + "BBDD-Nube/",
        "resumen": "Almacenamiento de objetos, bloques y ficheros, bases de datos administradas, transferencia, nube híbrida y analítica.",
        "temas": ["Objetos (S3)", "Bases de datos", "Nube híbrida"],
    },
    "aei": {
        "nombre": "Aprendizaje y enseñanza de la informática", "codigo": "Bloque II", "curso": "Máster de Profesorado · UA", "horas": "",
        "web": GH + "AEI/",
        "resumen": "La programación didáctica en Formación Profesional de Informática.",
        "temas": ["Programación didáctica"],
    },
}

CICLOS = [
    {"id": "asir", "sigla": "ASIR", "icono": "🖥️", "color": "#2f6fb2",
     "nombre": "Administración de Sistemas Informáticos en Red", "tipo": "Ciclo de grado superior",
     "grupos": [("1.º curso", ["gbd"]), ("2.º curso", ["iaw", "sad"]), ("Común a los ciclos de grado superior", ["digitalizacion"])]},
    {"id": "dam", "sigla": "DAM", "icono": "💻", "color": "#8a4fb8",
     "nombre": "Desarrollo de Aplicaciones Multiplataforma", "tipo": "Ciclo de grado superior",
     "grupos": [("1.º curso", ["bbdd"]), ("Común a los ciclos de grado superior", ["digitalizacion"])]},
    {"id": "daw", "sigla": "DAW", "icono": "🌐", "color": "#c46a1b",
     "nombre": "Desarrollo de Aplicaciones Web", "tipo": "Ciclo de grado superior",
     "grupos": [("1.º curso", ["bbdd"]), ("Común a los ciclos de grado superior", ["digitalizacion"])]},
    {"id": "especializacion", "sigla": "Especialización", "icono": "🐳", "color": "#1f8a70",
     "nombre": "Cursos de especialización de FP", "tipo": "Grado superior · tras ASIR, DAM o DAW",
     "grupos": [("Despliegue de productos software en contenedores (RD 144/2026)", ["despliegue", "mantenimiento"]),
                ("Recursos y servicios en la nube (RD 145/2026)", ["bbdd-nube"])]},
    {"id": "master", "sigla": "Máster", "icono": "🎓", "color": "#6b6b6b",
     "nombre": "Máster de Profesorado de Secundaria", "tipo": "Especialidad de Informática · Universidad de Alicante",
     "grupos": [("Bloque II", ["aei"])]},
]

# Relación de conceptos: cada concepto, con dónde se trabaja en cada asignatura (clave, ruta dentro de su web, texto)
CONCEPTOS = [
    ("Bases de datos relacionales y SQL", "Se diseñan y consultan en los ciclos; en la nube se administran y en contenedores se mantienen en producción.", [
        ("gbd", "tema2-diseno-logico/", "Tema 2 · Diseño lógico"), ("gbd", "tema3-diseno-fisico/", "Tema 3 · DDL en Oracle"),
        ("gbd", "tema4-consultas/", "Tema 4 · Consultas"), ("gbd", "tema5-modificacion/", "Tema 5 · Modificación de la información"),
        ("bbdd", "ud03-modelo-relacional/", "UD03 · Modelo relacional"), ("bbdd", "ud05-ddl-dcl/", "UD05 · DDL y DCL en Oracle"),
        ("bbdd", "ud06-consultas/", "UD06 · Consultas"), ("bbdd", "ud07-dml-transacciones/", "UD07 · DML y transacciones"),
        ("iaw", "ud03-php-bases-datos/ud03-teoria/#5-obtener-información-ce-ra6e", "UD03 · SQL desde PHP con PDO"),
        ("iaw", "ud03-php-bases-datos/ud03-practicas/", "UD03 · La aplicación de socios: CRUD en MariaDB"), ("bbdd-nube", "ud04-bases-datos/", "UD04 · Bases de datos administradas"),
        ("despliegue", "ud03-kubernetes/ud03-teoria/#62-statefulset", "UD03 · PostgreSQL como StatefulSet"),
        ("iaw", "ud03-php-bases-datos/ud03-ejemplos/#ejemplo-33--deuda-por-socio-con-join-y-agregados", "UD03 · JOIN y agregados desde PHP")]),
    ("Programar en el servidor", "El código que se ejecuta junto a los datos: bloques PL/SQL dentro del SGBD y PHP en el servidor web.", [
        ("gbd", "tema5-modificacion/guiones-teoria/#1-programar-dentro-del-servidor", "Tema 5 · Guiones dentro del servidor"),
        ("bbdd", "ud08-plsql/", "UD08 · PL/SQL"),
        ("iaw", "ud02-php/ud02-teoria/#1-lenguajes-de-guiones-de-servidor-ce-ra5a", "UD02 · Lenguajes de guiones de servidor"),
        ("iaw", "ud02-php/ud02-teoria/#4-estructuras-de-control-ce-ra5d", "UD02 · Estructuras de control y funciones en PHP"),
        ("bbdd", "ud08-plsql/ud08-teoria/#10-procedimientos-almacenados", "UD08 · Procedimientos almacenados"),
        ("iaw", "ud02-php/ud02-ejemplos/#ejemplo-214--una-pequeña-api-que-devuelve-json", "UD02 · Una pequeña API que devuelve JSON"),
        ("iaw", "ud06-adaptacion-cms/ud06-ejemplos/#ejemplo-67--un-punto-de-la-api-rest-propio", "UD06 · Un punto propio de la API REST")]),
    ("Transacciones e integridad de los datos", "Todo o nada: ACID en el SGBD y transacciones desde una aplicación web.", [
        ("gbd", "tema5-modificacion/dml-teoria/#6-transacciones-y-propiedades-acid", "Tema 5 · Transacciones y ACID"),
        ("bbdd", "ud07-dml-transacciones/ud07-teoria/#6-transacciones-y-propiedades-acid", "UD07 · Transacciones y ACID"),
        ("iaw", "ud03-php-bases-datos/ud03-teoria/#6-modificar-información-y-transacciones-ce-ra6e", "UD03 · beginTransaction, commit y rollBack con PDO"),
        ("iaw", "ud03-php-bases-datos/ud03-practicas/#práctica-35--cobro-de-cuotas-con-transacciones", "UD03 · Cobro de cuotas atómico"),
        ("gbd", "tema3-diseno-fisico/teoria/#5-restricciones-de-integridad", "Tema 3 · Restricciones de integridad"),
        ("bbdd", "ud05-ddl-dcl/ud05-teoria/#5-restricciones-de-integridad", "UD05 · Restricciones de integridad")]),
    ("Usuarios y privilegios en la base de datos", "Una cuenta por aplicación y solo los permisos que necesita.", [
        ("gbd", "tema3-diseno-fisico/teoria/#14-usuario-y-esquema", "Tema 3 · Usuario y esquema"),
        ("bbdd", "ud05-ddl-dcl/ud05-teoria/#10-control-de-datos-usuarios-privilegios-y-roles", "UD05 · Usuarios, privilegios y roles"),
        ("iaw", "ud01-servidores-web/ud01-teoria/#7-mariadb-ce-ra1c-ra1f", "UD01 · Un usuario de MariaDB por aplicación"),
        ("iaw", "ud03-php-bases-datos/ud03-teoria/#92-las-demás-capas", "UD03 · Mínimo privilegio frente a la inyección SQL")]),
    ("Índices y rendimiento", "Por qué una consulta tarda y cómo medirlo antes y después de cada cambio.", [
        ("gbd", "tema3-diseno-fisico/teoria/#8-índices", "Tema 3 · Índices"),
        ("bbdd", "ud05-ddl-dcl/ud05-teoria/#8-índices", "UD05 · Índices"),
        ("iaw", "ud03-php-bases-datos/ud03-teoria/#10-funcionamiento-y-rendimiento-ce-ra6g", "UD03 · EXPLAIN, N+1 y pruebas con ab"),
        ("iaw", "ud04-implantacion-cms/ud04-teoria/#8-pruebas-de-funcionamiento-y-rendimiento-ce-ra2g", "UD04 · Cachés y Lighthouse en WordPress"),
        ("mantenimiento", "ud02-validacion-sistema/ud02-teoria/#61-pruebas-de-rendimiento-con-k6", "UD02 · Pruebas de rendimiento con k6")]),
    ("Contraseñas: hash y sal", "Las contraseñas nunca se guardan: se guarda un resumen lento con sal.", [
        ("gbd", "tema1-introduccion/teoria/#72-gestión-segura-de-las-contraseñas-hashing-y-sal", "Tema 1 · Hashing y sal"),
        ("sad", "ud03/ud03-teoria/#45-almacenamiento-seguro-de-contraseñas", "UD03 · Almacenamiento seguro de contraseñas"),
        ("iaw", "ud02-php/ud02-teoria/#9-autenticación-y-control-de-acceso-ce-ra5h", "UD02 · password_hash y password_verify en PHP"),
        ("iaw", "ud03-php-bases-datos/ud03-practicas/#práctica-36--usuarios-de-la-aplicación-en-la-base-de-datos", "UD03 · Usuarios de la aplicación en MariaDB")]),
    ("Seguridad de aplicaciones web", "XSS, CSRF e inyección SQL: cómo se atacan y cómo se prueban.", [
        ("iaw", "ud02-php/ud02-teoria/#71-las-tres-reglas-de-los-datos-de-entrada", "UD02 · Validar, escapar y XSS"),
        ("iaw", "ud02-php/ud02-teoria/#72-patrón-prg-y-protección-csrf", "UD02 · Tokens CSRF"),
        ("iaw", "ud03-php-bases-datos/ud03-practicas/#práctica-34--inyección-sql-ataque-y-defensa", "UD03 · Inyección SQL: ataque y defensa"),
        ("sad", "ud06/ud06-teoria/#78-waf-cortafuegos-de-aplicación-web", "UD06 · WAF"),
        ("mantenimiento", "ud02-validacion-sistema/ud02-teoria/#63-pruebas-de-seguridad-con-owasp-zap", "UD02 · Pruebas con OWASP ZAP")]),
    ("Servidores web, HTTPS y proxy inverso", "Un punto de entrada con TLS que reparte las peticiones entre aplicaciones.", [
        ("sad", "ud03/ud03-teoria/#7-protocolos-seguros-tls-https-y-acme", "UD03 · TLS, HTTPS y ACME"),
        ("iaw", "ud01-servidores-web/ud01-teoria/#5-apache-en-debian-ce-ra1c", "UD01 · Apache y hosts virtuales"),
        ("iaw", "ud04-implantacion-cms/ud04-teoria/#9-publicación-ce-ra2h", "UD04 · Apache como proxy inverso de WordPress"),
        ("iaw", "ud07-ofimatica-web/ud07-practicas/#práctica-73--collabora-y-edición-conjunta", "UD07 · Proxy con WebSocket para Collabora"),
        ("sad", "ud06/ud06-teoria/#77-proxy-inverso-con-nginx-ra5h", "UD06 · Proxy inverso con Nginx"),
        ("despliegue", "ud04-redes-almacenamiento/ud04-teoria/#4-entrada-http-ingress-y-gateway-api", "UD04 · Ingress y Gateway API"),
        ("despliegue", "ud04-redes-almacenamiento/ud04-practicas/#práctica-45--gateway-api-con-traefik-y-https", "UD04 · Traefik y HTTPS"),
        ("iaw", "ud01-servidores-web/ud01-teoria/#82-https", "UD01 · HTTPS en Apache"),
        ("sad", "ud03/ud03-teoria/#6-certificados-digitales-y-pki", "UD03 · Certificados digitales y PKI"),
        ("bbdd-nube", "ud02-almacenamiento-objetos/ud02-teoria/#5-acceso-público-por-https-con-dominio-propio-ce-ra2f", "UD02 · HTTPS con dominio propio en la nube")]),
    ("Docker Compose", "Una aplicación con varios servicios descrita en un fichero y reproducible en cualquier equipo.", [
        ("gbd", "guia/entorno/#2-oracle-ai-database-26ai-free-en-un-contenedor", "Entorno · Oracle en un contenedor"),
        ("iaw", "ud04-implantacion-cms/ud04-practicas/#práctica-42--wordpress-con-docker-compose-y-wp-cli", "UD04 · WordPress y MariaDB con Compose"),
        ("iaw", "ud07-ofimatica-web/ud07-practicas/#práctica-71--nextcloud-tras-el-proxy", "UD07 · Nextcloud, Redis y Collabora con Compose"),
        ("despliegue", "ud02-motores-contenedores/ud02-teoria/#6-docker-compose", "UD02 · Docker Compose"),
        ("despliegue", "ud02-motores-contenedores/ud02-teoria/#7-configuración-y-secretos", "UD02 · Configuración y secretos")]),
    ("Actualizaciones y vulnerabilidades", "Actualizar con copia previa, en pruebas y con vuelta atrás.", [
        ("sad", "ud04/ud04-teoria/#6-actualizaciones-origen-del-software-y-gestión-de-vulnerabilidades", "UD04 · Actualizaciones y vulnerabilidades"),
        ("iaw", "ud05-administracion-cms/ud05-teoria/#7-actualizaciones-ce-ra3h", "UD05 · Actualizar WordPress, plugins y temas"),
        ("iaw", "ud05-administracion-cms/ud05-teoria/#2-módulos-y-plugins-ce-ra3a-ra3c", "UD05 · Elegir plugins mantenidos"),
        ("despliegue", "ud03-kubernetes/ud03-teoria/#9-actualizaciones-y-vuelta-atrás", "UD03 · Actualizaciones y vuelta atrás"),
        ("mantenimiento", "ud04-backup-actualizaciones/ud04-teoria/#8-actualizar-sin-perder-datos", "UD04 · Actualizar sin perder datos")]),
    ("Copias de seguridad y recuperación", "De la copia de una base de datos a la política 3-2-1 de un servicio en producción.", [
        ("gbd", "tema6-aseguramiento/", "Tema 6 · Aseguramiento"), ("sad", "ud02/", "UD02 · Seguridad pasiva y copias"),
        ("iaw", "ud05-administracion-cms/ud05-teoria/#4-copias-de-seguridad-ce-ra3d", "UD05 · Copias de WordPress: base de datos y wp-content"),
        ("iaw", "ud05-administracion-cms/ud05-practicas/#práctica-54--copias-de-seguridad-y-restauración", "UD05 · Script con WP-CLI, cron y prueba de restauración"),
        ("iaw", "ud07-ofimatica-web/ud07-practicas/#práctica-74--seguridad-del-acceso-y-de-las-comparticiones", "UD07 · Copia de Nextcloud en modo mantenimiento"),
        ("mantenimiento", "ud04-backup-actualizaciones/ud04-teoria/#1-rpo-rto-y-política-de-copias", "UD04 · RPO, RTO, pg_dump y Velero")]),
    ("Almacenamiento de objetos (S3)", "El almacén donde se guardan copias, registros y datos en la nube.", [
        ("bbdd-nube", "ud02-almacenamiento-objetos/", "UD02 · Almacenamiento de objetos"),
        ("mantenimiento", "ud04-backup-actualizaciones/ud04-teoria/#4-el-medio-externo-almacenamiento-de-objetos", "UD04 · Copias en Garage")]),
    ("Volúmenes, bloques y ficheros", "Dónde viven los datos persistentes y qué pasa con ellos al borrar.", [
        ("bbdd-nube", "ud03-bloques-ficheros/", "UD03 · Bloques y ficheros en red"),
        ("despliegue", "ud04-redes-almacenamiento/ud04-teoria/#6-almacenamiento-en-kubernetes", "UD04 · PV, PVC y StorageClass"),
        ("mantenimiento", "ud05-terminacion/ud05-teoria/#2-lo-que-sobrevive-a-kubectl-delete", "UD05 · Lo que sobrevive a un borrado")]),
    ("Criptografía y borrado seguro", "Cifrar para proteger y destruir la clave para borrar.", [
        ("sad", "ud03/", "UD03 · Criptografía"),
        ("iaw", "ud01-servidores-web/ud01-teoria/#82-https", "UD01 · HTTPS con mkcert y Let's Encrypt"),
        ("iaw", "ud01-servidores-web/ud01-practicas/#práctica-14--https-y-endurecimiento", "UD01 · Certificados en Apache y cabeceras HSTS"),
        ("mantenimiento", "ud05-terminacion/ud05-teoria/#4-borrado-seguro-y-sus-límites", "UD05 · Borrado seguro y criptográfico")]),
    ("Fortificación y control de acceso", "Mínimo privilegio en el sistema operativo, en el contenedor y en el clúster.", [
        ("sad", "ud04/", "UD04 · Fortificación de hosts"),
        ("iaw", "ud01-servidores-web/ud01-teoria/#81-permisos-de-ficheros", "UD01 · Permisos del servidor web, nunca 777"),
        ("iaw", "ud01-servidores-web/ud01-practicas/#práctica-12--php-fpm-con-un-pool-por-aplicación", "UD01 · Un pool de PHP-FPM por aplicación"),
        ("iaw", "ud05-administracion-cms/ud05-teoria/#1-usuarios-roles-y-capacidades-ce-ra3b", "UD05 · Roles y capacidades de WordPress"),
        ("iaw", "ud07-ofimatica-web/ud07-teoria/#7-seguridad-en-el-acceso-ce-ra4f", "UD07 · 2FA obligatorio en Nextcloud"),
        ("despliegue", "ud05-seguridad-monitorizacion/ud05-teoria/#3-endurecimiento-de-contenedores", "UD05 · Endurecimiento y RBAC"),
        ("mantenimiento", "ud03-extraccion-datos/ud03-teoria/#4-accesos-al-sistema", "UD03 · Accesos fallidos y fail2ban"),
        ("sad", "ud04/ud04-teoria/#43-permisos-clásicos-y-umask", "UD04 · Permisos clásicos y umask"),
        ("sad", "ud04/ud04-practicas/#práctica-42--usuarios-sudo-acl-y-contraseñas", "UD04 · Usuarios, sudo y ACL")]),
    ("Monitorización, detección y respuesta", "Observar el sistema, detectar lo anormal y actuar.", [
        ("sad", "ud05/", "UD05 · Monitorización y detección"),
        ("iaw", "ud05-administracion-cms/ud05-teoria/#8-informes-de-acceso-ce-ra3i", "UD05 · Registros de Apache e informes con GoAccess"),
        ("iaw", "ud07-ofimatica-web/ud07-practicas/#práctica-74--seguridad-del-acceso-y-de-las-comparticiones", "UD07 · Registro de auditoría de Nextcloud"),
        ("despliegue", "ud05-seguridad-monitorizacion/ud05-teoria/#8-observabilidad", "UD05 · Observabilidad"),
        ("mantenimiento", "ud01-monitorizacion-alarmas/ud01-teoria/", "UD01 · Prometheus y Alertmanager"),
        ("mantenimiento", "ud03-extraccion-datos/ud03-teoria/", "UD03 · Registros con Loki")]),
    ("Cortafuegos y segmentación de red", "Del cortafuegos perimetral a las políticas de red entre contenedores.", [
        ("sad", "ud06/", "UD06 · Seguridad perimetral"),
        ("iaw", "ud01-servidores-web/ud01-practicas/#práctica-14--https-y-endurecimiento", "UD01 · ufw y acceso solo desde la red del laboratorio"),
        ("despliegue", "ud05-seguridad-monitorizacion/ud05-teoria/#6-políticas-de-red", "UD05 · NetworkPolicy"),
        ("mantenimiento", "ud01-monitorizacion-alarmas/ud01-teoria/#7-seguridad-de-la-monitorización", "UD01 · Proteger la monitorización")]),
    ("Virtualización y alta disponibilidad", "Máquinas virtuales, contenedores y réplicas para que el servicio no se detenga.", [
        ("sad", "ud07/", "UD07 · Alta disponibilidad y continuidad"),
        ("iaw", "ud01-servidores-web/ud01-teoria/#9-plataformas-integradas-de-desarrollo-y-prueba-ce-ra1h", "UD01 · XAMPP, servidor de PHP y pilas en contenedores"),
        ("despliegue", "ud01-virtualizacion-ligera/ud01-teoria/#2-tipos-de-virtualización", "UD01 · Tipos de virtualización"),
        ("despliegue", "ud05-seguridad-monitorizacion/ud05-teoria/#9-alta-disponibilidad-y-tolerancia-a-fallos", "UD05 · Alta disponibilidad"),
        ("mantenimiento", "ud02-validacion-sistema/ud02-teoria/#3-del-acuerdo-de-nivel-de-servicio-a-los-indicadores", "UD02 · SLA, SLO y disponibilidad"),
        ("sad", "ud07/ud07-teoria/#52-hipervisores-de-tipo-1-y-de-tipo-2", "UD07 · Hipervisores de tipo 1 y 2"),
        ("sad", "ud07/ud07-teoria/#54-contenedores-frente-a-máquinas-virtuales", "UD07 · Contenedores frente a máquinas virtuales"),
        ("despliegue", "ud01-virtualizacion-ligera/ud01-practicas/#práctica-11--máquina-virtual-frente-a-contenedor", "UD01 · Máquina virtual frente a contenedor")]),
    ("Riesgos, marco legal y protección de datos", "Qué obliga la ley y cómo se cumple al operar y al dar de baja un servicio.", [
        ("sad", "ud01/", "UD01 · Riesgos y marco legal"),
        ("iaw", "ud05-administracion-cms/ud05-teoria/#8-informes-de-acceso-ce-ra3i", "UD05 · Las IP de los registros son datos personales"),
        ("iaw", "ud07-ofimatica-web/ud07-teoria/#2-clasificación-de-las-aplicaciones-ce-ra4b", "UD07 · Soberanía de los datos: SaaS o autoalojado"),
        ("mantenimiento", "ud05-terminacion/ud05-teoria/#3-borrar-datos-personales-en-una-base-de-datos", "UD05 · Borrado de datos personales"),
        ("sad", "ud01/ud01-teoria/#121-protección-de-datos-personales-rgpd-y-lopdgdd", "UD01 · RGPD y LOPDGDD"),
        ("bbdd", "ud01-introduccion/ud01-teoria/#12-legislación-sobre-protección-de-datos", "UD01 · Legislación sobre protección de datos"),
        ("bbdd", "ud01-introduccion/ud01-practicas/#práctica-15--auditoría-de-protección-de-datos", "UD01 · Auditoría de protección de datos")]),
    ("Nube e infraestructura híbrida", "Servicios gestionados y su combinación con la infraestructura propia.", [
        ("bbdd-nube", "ud06-nube-hibrida/", "UD06 · Nube híbrida"), ("digitalizacion", "ud03/", "UD03 · Computación en la nube"),
        ("iaw", "ud07-ofimatica-web/ud07-teoria/#2-clasificación-de-las-aplicaciones-ce-ra4b", "UD07 · Ofimática en la nube frente a Nextcloud propio"),
        ("digitalizacion", "ud03/03-3-servicios-en-la-nube/#31-iaas-infraestructura-como-servicio", "UD03 · IaaS, PaaS y SaaS"),
        ("iaw", "ud07-ofimatica-web/ud07-ejemplos/#ejemplo-71--decidir-entre-saas-y-autoalojado", "UD07 · Decidir entre SaaS y autoalojado"),
        ("bbdd-nube", "guia/entorno/#3-infraestructura-como-código-con-opentofu", "Entorno · Infraestructura como código con OpenTofu")]),
    ("Big data y analítica de datos", "De qué es el big data y para qué sirve a montar un almacén analítico en la nube.", [
        ("digitalizacion", "ud05/", "UD05 · Big data"), ("bbdd", "ud09-nosql/", "UD09 · Bases de datos NoSQL con MongoDB"),
        ("bbdd-nube", "ud07-analitica-olap/", "UD07 · Analítica OLAP: Parquet, Athena y Redshift"),
        ("digitalizacion", "ud05/05-5-almacenamiento-de-big-data-en-la-nube/#52-modelos-data-warehouse-data-lake-y-lakehouse", "UD05 · Data warehouse, data lake y lakehouse"),
        ("bbdd-nube", "ud07-analitica-olap/ud07-teoria/#11-data-lake-almacén-de-datos-y-lakehouse", "UD07 · Data lake, almacén de datos y lakehouse"),
        ("bbdd", "ud06-consultas/ud06-teoria-avanzada/#9-funciones-analíticas", "UD06 · Funciones analíticas en SQL")]),
    ("Ciberseguridad: amenazas y protección", "Las amenazas a una organización digital y cómo se protege un sistema real.", [
        ("digitalizacion", "ud06/", "UD06 · Ciberseguridad"), ("sad", "ud01/", "UD01 · Riesgos, amenazas y marco legal"),
        ("sad", "ud04/", "UD04 · Fortificación de hosts"), ("despliegue", "ud05-seguridad-monitorizacion/", "UD05 · Seguridad de contenedores")]),
    ("Diseño de bases de datos: E/R y normalización", "Del problema real al diagrama E/R, de ahí a las tablas y, normalizando, a un diseño sin anomalías.", [
        ("gbd", "tema2-diseno-logico/er-teoria/#2-el-modelo-conceptual-entidad-relación-er", "Tema 2 · Modelo entidad/relación"),
        ("gbd", "tema2-diseno-logico/normalizacion-teoria/#1-por-qué-normalizar-las-anomalías", "Tema 2 · Por qué normalizar"),
        ("gbd", "tema2-diseno-logico/relacional-practicas/#práctica-215--biblioteca-del-er-a-las-tablas", "Tema 2 · Del E/R a las tablas"),
        ("bbdd", "ud02-modelo-er/ud02-teoria/#8-caso-guiado-el-modelo-er-de-edugest", "UD02 · Caso guiado: el E/R de EduGest"),
        ("bbdd", "ud04-normalizacion/ud04-teoria/#1-por-qué-normalizar-las-anomalías", "UD04 · Por qué normalizar"),
        ("bbdd", "ud04-normalizacion/ud04-teoria/#5-desnormalización-controlada", "UD04 · Desnormalización controlada")]),
    ("Bases de datos NoSQL", "Documentos, clave-valor y columnas: cuándo conviene dejar el modelo relacional.", [
        ("bbdd", "ud09-nosql/ud09-teoria/#1-qué-son-las-bases-de-datos-nosql", "UD09 · Qué son las bases de datos NoSQL"),
        ("bbdd", "ud09-nosql/ud09-teoria/#11-sql-frente-a-nosql-cómo-elegir", "UD09 · SQL frente a NoSQL: cómo elegir"),
        ("bbdd-nube", "ud04-bases-datos/ud04-teoria/#10-dynamodb-nosql-serverless", "UD04 · DynamoDB: NoSQL sin servidor"),
        ("bbdd-nube", "ud04-bases-datos/ud04-practicas/#práctica-46--dynamodb-el-carrito", "UD04 · DynamoDB: el carrito")]),
    ("PostgreSQL y MariaDB en producción", "Los SGBD libres que se instalan, replican, copian y vigilan en un servicio real.", [
        ("gbd", "tema6-aseguramiento/practicas/#práctica-64--de-oracle-a-postgresql", "Tema 6 · De Oracle a PostgreSQL"),
        ("iaw", "ud01-servidores-web/ud01-teoria/#7-mariadb-ce-ra1c-ra1f", "UD01 · MariaDB"),
        ("sad", "ud07/ud07-practicas/#práctica-76--replicación-de-mariadb", "UD07 · Replicación de MariaDB"),
        ("mantenimiento", "ud01-monitorizacion-alarmas/ud01-practicas/#reto--exportador-de-postgresql", "UD01 · Exportador de PostgreSQL"),
        ("mantenimiento", "ud04-backup-actualizaciones/ud04-practicas/#práctica-41--copia-programada-de-postgresql", "UD04 · Copia programada de PostgreSQL"),
        ("bbdd-nube", "ud04-bases-datos/ud04-practicas/#práctica-41--rds-postgresql-con-opentofu", "UD04 · RDS PostgreSQL con OpenTofu")]),
    ("Replicación de datos", "Varias copias vivas de los datos para resistir fallos y acercarlos a quien los usa.", [
        ("sad", "ud07/ud07-practicas/#práctica-76--replicación-de-mariadb", "UD07 · Replicación de MariaDB"),
        ("bbdd-nube", "ud04-bases-datos/ud04-teoria/#3-región-y-replicación-ce-ra4a", "UD04 · Región y replicación"),
        ("bbdd-nube", "ud07-analitica-olap/ud07-teoria/#9-replicación-y-copias-ce-ra7f", "UD07 · Replicación y copias"),
        ("despliegue", "ud03-kubernetes/ud03-practicas/#práctica-33--replicasets-deployments-y-autocuración", "UD03 · ReplicaSets y autocuración"),
        ("digitalizacion", "ud05/05-5-almacenamiento-de-big-data-en-la-nube/#54-diseño-del-almacenamiento-particionado-replicación-y-rendimiento", "UD05 · Particionado y replicación")]),
    ("Balanceo de carga", "Repartir las peticiones entre varios servidores para crecer y no caer.", [
        ("sad", "ud07/ud07-practicas/#práctica-74--balanceo-con-haproxy", "UD07 · Balanceo con HAProxy"),
        ("sad", "ud07/ud07-casos/#caso-7a--inundación-http-contra-el-balanceador", "UD07 · Caso: inundación HTTP contra el balanceador"),
        ("despliegue", "ud04-redes-almacenamiento/ud04-teoria/#33-metallb-loadbalancer-fuera-de-la-nube", "UD04 · MetalLB: LoadBalancer fuera de la nube"),
        ("despliegue", "ud04-redes-almacenamiento/ud04-practicas/#práctica-44--services-y-loadbalancer-con-metallb", "UD04 · Services y LoadBalancer")]),
    ("SSH y acceso remoto seguro", "Entrar en un servidor sin contraseñas, con claves, y cerrar la puerta a los intentos de fuerza bruta.", [
        ("sad", "ud06/ud06-teoria/#9-acceso-remoto-seguro-y-aaa", "UD06 · Acceso remoto seguro y AAA"),
        ("sad", "ud04/ud04-practicas/#práctica-43--ssh-seguro-y-fail2ban", "UD04 · SSH seguro y Fail2ban"),
        ("sad", "ud06/ud06-practicas/#práctica-69--protocolos-seguros-y-ssh-avanzado", "UD06 · SSH avanzado"),
        ("mantenimiento", "ud03-extraccion-datos/ud03-practicas/#reto--registro-de-ssh-en-loki", "UD03 · Registro de SSH en Loki"),
        ("bbdd-nube", "ud06-nube-hibrida/ud06-practicas/#práctica-61--túneles-ssh", "UD06 · Túneles SSH")]),
    ("VPN y WireGuard", "Un túnel cifrado que une la oficina, el teletrabajo y la nube como si fueran una sola red.", [
        ("sad", "ud06/ud06-teoria/#8-redes-privadas-virtuales-vpn", "UD06 · Redes privadas virtuales"),
        ("sad", "ud06/ud06-practicas/#práctica-610--vpn-de-acceso-remoto-con-wireguard", "UD06 · VPN de acceso remoto con WireGuard"),
        ("bbdd-nube", "ud06-nube-hibrida/ud06-practicas/#práctica-62--vpn-wireguard-entre-la-oficina-y-la-vpc", "UD06 · VPN WireGuard entre la oficina y la VPC")]),
    ("Autenticación y MFA", "Demostrar quién eres: contraseñas, segundo factor y autenticación centralizada.", [
        ("gbd", "tema1-introduccion/teoria/#71-control-de-acceso-autenticación-y-cifrado", "Tema 1 · Control de acceso y autenticación"),
        ("bbdd", "ud09-nosql/ud09-teoria/#101-autenticación-el-problema-real", "UD09 · Autenticación en MongoDB"),
        ("iaw", "ud02-php/ud02-teoria/#9-autenticación-y-control-de-acceso-ce-ra5h", "UD02 · Autenticación en PHP"),
        ("sad", "ud04/ud04-teoria/#3-identificación-autenticación-y-autorización", "UD04 · Identificación, autenticación y autorización"),
        ("sad", "ud06/ud06-practicas/#práctica-611--autenticación-centralizada-con-freeradius", "UD06 · Autenticación centralizada con FreeRADIUS"),
        ("despliegue", "ud05-seguridad-monitorizacion/ud05-teoria/#4-control-de-acceso-autenticación-y-rbac", "UD05 · Autenticación y RBAC en Kubernetes"),
        ("digitalizacion", "ud06/05-5-contrasenas-y-autenticacion/#53-autenticación-multifactor-mfa", "UD06 · Autenticación multifactor")]),
    ("Registros (logs) y auditoría", "Qué ha pasado, cuándo y quién: leer, centralizar y conservar los registros.", [
        ("iaw", "ud01-servidores-web/ud01-ejemplos/#ejemplo-18--leer-una-línea-del-registro-de-errores", "UD01 · Leer el registro de errores"),
        ("iaw", "ud07-ofimatica-web/ud07-ejemplos/#ejemplo-711--buscar-en-el-registro-de-auditoría", "UD07 · Buscar en el registro de auditoría"),
        ("sad", "ud04/ud04-teoria/#10-registros-logs-y-auditoría", "UD04 · Registros y auditoría"),
        ("despliegue", "ud05-seguridad-monitorizacion/ud05-practicas/#práctica-57--registros-centralizados-con-fluent-bit-y-loki", "UD05 · Registros centralizados con Loki"),
        ("mantenimiento", "ud03-extraccion-datos/ud03-teoria/#2-centralizar-con-loki-y-alloy", "UD03 · Centralizar con Loki y Alloy")]),
    ("Tareas programadas", "Que el sistema haga solo lo que se repite: copias, limpiezas e informes.", [
        ("bbdd", "ud08-plsql/ud08-teoria/#12-eventos-tareas-programadas", "UD08 · Eventos y tareas programadas"),
        ("iaw", "ud05-administracion-cms/ud05-ejemplos/#ejemplo-55--copia-con-systemd-en-lugar-de-cron", "UD05 · Copia con systemd en lugar de cron"),
        ("sad", "ud02/ud02-teoria/#8-herramientas-de-copia-y-automatización", "UD02 · Herramientas de copia y automatización"),
        ("mantenimiento", "ud04-backup-actualizaciones/ud04-practicas/#práctica-41--copia-programada-de-postgresql", "UD04 · Copia programada de PostgreSQL")]),
    ("Imágenes de contenedor y Kubernetes", "Empaquetar una aplicación en una imagen y dejar que un orquestador la mantenga viva.", [
        ("despliegue", "ud02-motores-contenedores/ud02-teoria/#5-construir-imágenes-dockerfile", "UD02 · Construir imágenes: Dockerfile"),
        ("despliegue", "ud03-kubernetes/ud03-teoria/#5-pods", "UD03 · Pods"),
        ("sad", "ud04/ud04-casos/#4-complemento-imágenes-de-contenedores-opcional", "UD04 · Imágenes de contenedores seguras"),
        ("mantenimiento", "ud05-terminacion/ud05-teoria/#2-lo-que-sobrevive-a-kubectl-delete", "UD05 · Lo que sobrevive a kubectl delete")]),
    ("Secretos y configuración", "Contraseñas y claves fuera del código: variables, ficheros protegidos y gestores de secretos.", [
        ("despliegue", "ud02-motores-contenedores/ud02-teoria/#7-configuración-y-secretos", "UD02 · Configuración y secretos"),
        ("despliegue", "ud05-seguridad-monitorizacion/ud05-teoria/#7-gestión-de-secretos", "UD05 · Gestión de secretos"),
        ("iaw", "ud04-implantacion-cms/ud04-ejemplos/#ejemplo-44--lo-que-hay-en-wp-configphp-y-para-qué", "UD04 · Lo que hay en wp-config.php"),
        ("iaw", "ud07-ofimatica-web/ud07-ejemplos/#ejemplo-77--partes-de-configphp-que-conviene-conocer", "UD07 · El config.php de Nextcloud")]),
]
