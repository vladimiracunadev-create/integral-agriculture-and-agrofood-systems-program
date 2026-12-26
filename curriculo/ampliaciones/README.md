# Ampliaciones curriculares

[🏠 Inicio](../../README.md) · [🗺️ Malla](../MALLA-CURRICULAR.md)

La malla inicial (64 bloques, 1.500 clases, `temario-base.txt`) es una referencia de partida. Cada ampliación se registra en un archivo `Axx-*.json` con la justificación curricular de cada bloque, se aplica con `herramientas/aplicar_ampliacion.py`, que inserta cada clase o bloque en su lugar y renumera de forma consecutiva lo que sigue. Los IDs citados en cada ampliación están expresados en la numeración vigente; la equivalencia con números anteriores está en [migraciones](../migraciones/).

## A01 · 2026-12-25

**Estado:** malla aprobada por el titular el 2026-12-25; contenido de clases pendiente de redacción y revisión.

Auditoría de brechas de la malla inicial. Las 1.500 clases eran una referencia de partida: se añaden clases por brechas temáticas reales, se crean cinco bloques para dominios ausentes o comprimidos y se reordenan clases de seguridad para que precedan a la práctica. Ningún ID existente cambia; las clases nuevas reciben el siguiente ID libre de su bloque y solo se ajusta el orden local.

Resultado: **+469 clases**, de ellas 114 en 5 bloques nuevos. Archivo fuente: [A01-auditoria-2026-12-25.json](A01-auditoria-2026-12-25.json).

### Bloques nuevos

| Bloque | Área | Clases | Justificación |
|---|---|:-:|---|
| [B33 Producción animal: anatomía, nutrición, reproducción y sanidad](../bloques/B33.md) | Sistemas productivos y gestión agronómica | 26 | B32 resumía toda la ganadería en 24 clases sin fisiología, reproducción, sanidad por especie ni uso responsable de medicamentos. La ganadería es central en la agricultura familiar del centro sur y la Patagonia. |
| [B66 Agricultura patrimonial, indígena y campesina](../bloques/B66.md) | Resiliencia, sociedad, investigación y ejercicio profesional | 22 | Los saberes agrícolas de pueblos originarios y campesinos aparecían en una o dos clases. Se requiere tratarlos con profundidad, territorio por territorio, con respeto, consentimiento y protección del conocimiento tradicional. |
| [B04 Del huerto a la cocina: alimentación, conservación doméstica y cultura alimentaria](../bloques/B04.md) | Acceso universal, infancia y autocultivo | 22 | Las rutas de autocultivo terminaban en la cosecha. Faltaba qué hacer con ella en casa: higiene, almacenamiento, conservación doméstica segura, cocina sin desperdicio y cultura alimentaria, sin prescripciones clínicas. |
| [B05 Jardinería, paisajismo y arboricultura urbana](../bloques/B05.md) | Acceso universal, infancia y autocultivo | 22 | La jardinería ornamental y el arbolado urbano no tenían bloque, aunque son la primera puerta de entrada al cultivo para muchas personas y un oficio con demanda municipal, con desafíos de sequía en Chile central. |
| [B31 Bosque nativo, silvicultura y plantaciones](../bloques/B31.md) | Sistemas productivos y gestión agronómica | 22 | La silvicultura tenía dos clases dentro de B30. Muchos predios rurales chilenos incluyen bosque nativo o plantaciones, con obligaciones legales, riesgo de incendio y servicios ecosistémicos que requieren formación propia. |

### Bloques existentes

| Bloque | Nuevas | Reordenadas | Justificación |
|---|:-:|---|---|
| [B01](../bloques/B01.md) Agricultura y naturaleza para niños | 10 | B01-C013 «Hábitos de seguridad y herramientas a escala infantil» tras B01-C012 | Faltaban dispersión de semillas, fauna del suelo y del patio, flora nativa, registro del tiempo, experiencia sensorial y saberes locales. La seguridad se adelanta antes de las actividades prácticas. |
| [B02](../bloques/B02.md) Huertos familiares y autocultivo para principiantes | 13 | B02-C006 «Asociación, rotación y sucesión de cultivos en espacios pequeños» tras B02-C005 | Faltaban tiempo disponible, clima y heladas, lectura de semillas, riego casero, especies clave (legumbres, cucurbitáceas, aliáceas), diagnóstico de problemas, lombricultura, semillas propias, polinizadores y ausencias. Asociación y rotación se adelanta a la planificación. |
| [B03](../bloques/B03.md) Huertos urbanos, comunitarios, escolares e inclusivos | 11 | — | Faltaban azoteas, cultivo interior con luz artificial, acuerdos de convivencia, integración curricular, inclusión de discapacidad sensorial y cognitiva, huertos institucionales, acceso a terrenos, riego urbano, bancos de herramientas, voluntariado y barrios vulnerables. |
| [B06](../bloques/B06.md) Sistemas agroalimentarios y fundamentos de la agricultura | 9 | — | La historia chilena saltaba de la modernización colonial al presente sin reforma agraria ni modelo agroexportador. Faltaban pensamiento sistémico, derecho a la alimentación, límites planetarios, cifras del agro chileno, pérdida y desperdicio, Una Salud y evaluación crítica de escuelas alternativas. |
| [B07](../bloques/B07.md) Botánica general y diversidad vegetal | 8 | — | Faltaban familias botánicas aplicadas a hortalizas y frutales, biología floral, especies invasoras, flora amenazada, plantas tóxicas, etnobotánica y registro fotográfico. |
| [B08](../bloques/B08.md) Biología celular, genética y mejoramiento | 7 | — | Faltaban división celular, androesterilidad para híbridos, tratados de recursos fitogenéticos, regulación de transgénicos, fenotipado, calidad nutricional y mejoramiento participativo. |
| [B09](../bloques/B09.md) Fisiología, ecofisiología y nutrición de plantas | 8 | — | Faltaban pigmentos y eficiencia fotosintética, contraste suelo-hidroponía, germinación, dormancia de yemas, anegamiento, frío, maduración de frutos y fenotipado con sensores. |
| [B10](../bloques/B10.md) Semillas, reproducción, propagación y viveros | 7 | — | Faltaban tipos de semillas según conservación, legislación de semillas, híbridos frente a polinización abierta, injerto hortícola, plantines comerciales, sanidad de vivero y viveros nativos. |
| [B11](../bloques/B11.md) Matemática, estadística y mediciones agronómicas | 9 | — | El bloque comenzaba sin nivelación aritmética y sin herramientas de cálculo. Faltaban trigonometría de pendientes, optimización lineal, probabilidad condicional, modelos mixtos, multivariado, Python, hojas de cálculo y comunicación de resultados. |
| [B12](../bloques/B12.md) Química, microbiología y ciencia aplicada | 7 | — | Faltaban gases relevantes, compuestos bioactivos, seguridad química, microfauna, microbiología de alimentos frescos, PCR y buenas prácticas de laboratorio. |
| [B13](../bloques/B13.md) Geografía agrícola de Chile y planificación territorial | 8 | — | Faltaban el altiplano, Chiloé, el desplazamiento de zonas de cultivo, la pérdida de suelo por parcelaciones, la coexistencia con minería y energía, los paisajes patrimoniales y el uso del censo agropecuario. |
| [B14](../bloques/B14.md) Pedología y formación de suelos | 6 | — | Faltaban técnica de muestreo en terreno, mineralogía de arcillas, suelos graníticos y patagónicos, degradación y desertificación, y mapeo digital. |
| [B15](../bloques/B15.md) Física y conservación hídrica del suelo | 5 | — | Faltaban modelos físicos de flujo, encostramiento, estimación cuantitativa de erosión, salinización secundaria y obras de conservación. |
| [B16](../bloques/B16.md) Química de suelos, fertilidad y fertilizantes | 6 | — | Faltaban elementos benéficos, metales pesados, fertilizantes de eficiencia mejorada, biosólidos, cálculo de dosis paso a paso y recomendaciones para pequeños productores. |
| [B17](../bloques/B17.md) Biología del suelo, manejo orgánico y restauración | 6 | — | Faltaban microfauna, biocarbón, fermentados sólidos, extractos de compost, conservación en secano y fitorremediación, todos con evaluación de evidencia. |
| [B18](../bloques/B18.md) Hidrología, recursos hídricos y administración de cuencas | 6 | — | Faltaban la megasequía, la gestión colectiva de acuíferos, modelación, recarga artificial, el rol de bosques y humedales y los conflictos por el agua. |
| [B19](../bloques/B19.md) Ingeniería de riego y drenaje agrícola | 7 | — | Faltaban pivote central, microrriego familiar, gravedad tecnificada, tratamiento de agua para goteo, telemetría, manejo de sales y postulación a concursos. |
| [B20](../bloques/B20.md) Calidad del agua, contaminación y emergencia sanitaria | 6 | — | Faltaban nitratos y contaminación difusa, arsénico y boro del norte, contaminantes emergentes, límites de kits de terreno, agua potable rural y tratamiento autorizado de agua de riego. |
| [B21](../bloques/B21.md) Meteorología agrícola y cambio climático | 5 | — | Faltaban viento extremo, índices de sequía, datos climáticos abiertos, modelos de plagas según clima y captura de carbono. |
| [B22](../bloques/B22.md) Agroecología, biodiversidad y agricultura sustentable | 7 | — | Faltaban abejas nativas, policultivos tradicionales, franjas florales, humedales, sistemas sucesionales, garantía participativa e indicadores de sustentabilidad. |
| [B23](../bloques/B23.md) Cereales, granos y pseudocereales | 5 | — | Faltaban granos andinos, cereales de secano, conservación, plagas de campo y márgenes. |
| [B24](../bloques/B24.md) Leguminosas, oleaginosas y cultivos de rotación | 5 | — | Faltaban poroto verde y granado, oleaginosas alternativas, plagas y malezas de leguminosas y mercado de legumbres. |
| [B25](../bloques/B25.md) Horticultura intensiva y especies de huerta | 6 | — | Faltaban leguminosas de consumo fresco, papa semilla, aromáticas frescas, producción orgánica, primores y márgenes por especie. |
| [B26](../bloques/B26.md) Fruticultura de hoja caduca y manejo de huertos | 5 | — | Faltaban mejoramiento frutal nacional, frutales menores, alta densidad, cubiertas y mallas, y plagas clave. |
| [B27](../bloques/B27.md) Frutos subtropicales, berries y frutos secos | 5 | — | Faltaban frutales subtropicales andinos y tropicales del norte, berries en sustrato, frutos nativos patagónicos y procesamiento de frutos secos. |
| [B28](../bloques/B28.md) Viticultura, enología y uva de mesa | 5 | — | Faltaban cepas patrimoniales de secano, enfermedades de la madera, pasas, pisco y adaptación climática. |
| [B29](../bloques/B29.md) Cultivos industriales, aromáticos, florales y no tradicionales | 6 | — | Faltaban endulzantes vegetales, lúpulo, especias de alto valor, viveros ornamentales, plantas medicinales con regulación y hongos micorrícicos. |
| [B30](../bloques/B30.md) Praderas, forrajes, sistemas silvopastoriles y agroforestales | 5 | — | Faltaban praderas naturales, secano mediterráneo, riego de praderas, plantas tóxicas para el ganado y carbono del suelo. La silvicultura se profundiza en el nuevo bloque B31. |
| [B32](../bloques/B32.md) Ganadería, apicultura y producción animal vinculada al agro | 6 | — | La apicultura tenía cuatro clases sin biología ni sanidad de la abeja; faltaban traspatio, producciones alternativas y emisiones. La producción animal por especie se profundiza en el nuevo bloque B33. |
| [B34](../bloques/B34.md) Entomología agrícola y manejo integrado de plagas | 6 | — | Faltaban hemípteros, plagas no insectiles, programas oficiales de mosca de la fruta y polilla del racimo, crianza de enemigos naturales y plagas de almacenaje. |
| [B35](../bloques/B35.md) Fitopatología, enfermedades y diagnóstico vegetal | 6 | — | Faltaban fitoplasmas, royas y carbones, poscosecha, fisiopatías, inducción de resistencia y manejo seguro en huertos familiares. |
| [B36](../bloques/B36.md) Malezas, vegetación espontánea y manejo integrado | 5 | — | Faltaban malezas acuáticas, tóxicas, alelopatía, lectura de etiquetas y leñosas invasoras. |
| [B37](../bloques/B37.md) Diseño predial, operaciones y gestión agronómica | 5 | — | Faltaban contratistas, gestión digital, prevención de riesgos en labores y diseños integrales hortícola y frutícola, además del mixto. |
| [B38](../bloques/B38.md) Cosecha, madurez y manejo de operaciones agrícolas | 3 | — | Faltaban capacitación y seguridad de cosecheros, cosecha de forrajes y trazabilidad desde el cuartel. |
| [B39](../bloques/B39.md) Maquinaria agrícola, vehículos e implementos | 6 | B39-C008 «Seguridad de operación y resguardos» tras B39-C007<br>B39-C009 «Protocolo de inspección antes de operar» tras B39-C008 | La seguridad de operación y la inspección previa aparecían al final: se adelantan antes de los implementos. Faltaban motor diésel, calibración, pulverizadores frutícolas, cosechadoras de fruta, mantenimiento diario y uso compartido. |
| [B40](../bloques/B40.md) Ingeniería mecánica, hidráulica y mantenimiento industrial | 5 | — | Faltaban diagnóstico de motores, sistemas eléctricos, soldadura segura, fabricación digital y gestión de residuos de taller. |
| [B41](../bloques/B41.md) Infraestructura rural, energía y electrificación | 5 | — | Faltaban habitabilidad de trabajadores, cercos y corrales, agua potable y saneamiento predial, combustibles alternativos y conectividad. |
| [B42](../bloques/B42.md) Agricultura de precisión, geomática y sistemas geográficos | 5 | — | Faltaban topografía con GNSS, datos espaciales abiertos, fuentes satelitales abiertas, guiado automático y teledetección radar y térmica. |
| [B43](../bloques/B43.md) Sensores, electrónica e internet de las cosas agrícola | 5 | — | Faltaban sensores de planta y de ganado, programación de microcontroladores, computación en el borde y redes comunitarias. |
| [B44](../bloques/B44.md) Drones, observación remota y fotogrametría | 4 | — | Faltaban formación de pilotos, LiDAR, biomasa y detección de fugas de riego. |
| [B45](../bloques/B45.md) Robótica agrícola, automatización y sistemas autónomos | 4 | — | Faltaban controladores de riego, robótica pecuaria, ética y empleo, y robótica abierta de bajo costo. |
| [B46](../bloques/B46.md) Inteligencia artificial, modelos predictivos y agentes en agricultura | 4 | — | El bloque empezaba sin fundamentos de aprendizaje automático. Faltaban modelos de lenguaje en extensión, privacidad de datos y gobernanza de la IA. |
| [B47](../bloques/B47.md) Ingeniería de software, datos y ciberseguridad agroalimentaria | 4 | — | Faltaban diseño participativo, estándares abiertos de identificación, datos abiertos chilenos y software libre. |
| [B48](../bloques/B48.md) Invernaderos, hidroponía, agricultura vertical y acuaponía | 5 | — | Faltaban protección de bajo costo, control biológico en invernadero, cultivos de alto valor, microvegetales comerciales y balance de la acuaponía. |
| [B49](../bloques/B49.md) Biotecnología vegetal, bioeconomía e innovación biológica | 3 | — | Faltaban acceso y distribución de beneficios, proteínas alternativas y comunicación pública de la biotecnología. |
| [B50](../bloques/B50.md) Poscosecha, conservación y cadena de frío | 4 | — | Faltaban tratamientos cuarentenarios, flores de corte, poscosecha de pequeña escala y productos mínimamente procesados. |
| [B51](../bloques/B51.md) Tecnología de alimentos, agroindustria y transformaciones | 4 | — | Faltaban vinagres y bebidas fermentadas, mermeladas artesanales autorizadas, miel y salas de proceso rurales. |
| [B52](../bloques/B52.md) Inocuidad, certificaciones y trazabilidad de alimentos | 4 | — | Faltaban patógenos clave de productos frescos, micotoxinas y metales, inocuidad en venta directa y cultura de inocuidad. |
| [B53](../bloques/B53.md) Red de distribución, abastecimiento y logística alimentaria | 4 | — | Faltaban bancos de alimentos, logística de insumos, corredores y puertos, y abastecimiento de localidades aisladas. |
| [B54](../bloques/B54.md) Mercados agrícolas, ventas, ferias y comercialización digital | 5 | — | Faltaban comportamiento del consumidor, canastas por suscripción, sellos de origen, redes sociales y fijación de precios en venta directa. |
| [B56](../bloques/B56.md) Economía agrícola, contabilidad y dirección empresarial | 5 | — | Faltaban contabilidad simplificada, economías de escala, empresa familiar y sucesión, costos laborales y planificación estratégica. |
| [B57](../bloques/B57.md) Cooperativismo, asociatividad y emprendimiento rural | 5 | — | Faltaban historia cooperativa chilena, servicios agrícolas, economía social, agroturismo y formación de dirigentes. |
| [B58](../bloques/B58.md) Financiamiento agrícola, seguros y gestión del riesgo económico | 3 | — | Faltaban educación financiera, coberturas de precio y salida de crisis de endeudamiento. |
| [B60](../bloques/B60.md) Derecho agrario, aguas, ordenamiento territorial y ambiente | 6 | — | Faltaban sucesiones, medierías, normativa forestal, uso del fuego, ley indígena y acceso a la justicia. |
| [B61](../bloques/B61.md) Legislación laboral, tributaria, sanitaria y seguridad agrícola | 4 | — | Faltaban condiciones sanitarias de faenas, regímenes tributarios agrícolas, resolución sanitaria de salas de proceso y bienestar animal. |
| [B62](../bloques/B62.md) Comercio internacional y exportación agroalimentaria | 3 | — | Faltaban importaciones y dependencia, promoción de exportaciones e inteligencia de mercados. |
| [B63](../bloques/B63.md) Emergencias agroalimentarias, continuidad operativa y resiliencia | 6 | — | Faltaban interfaz rural-urbana, emergencias zoosanitarias, sismos y aluviones, pandemias, planes familiares y reactivación de afectados. |
| [B64](../bloques/B64.md) Gestión ambiental, economía circular y recursos naturales | 4 | — | Faltaban plásticos agrícolas, calidad del aire y quemas, convivencia con vecinos y reportes de sostenibilidad. |
| [B65](../bloques/B65.md) Desarrollo rural, inclusión y seguridad alimentaria | 3 | — | Faltaban migración, bienestar de comunidades rurales y liderazgo comunitario. Los saberes indígenas y patrimoniales se profundizan en el nuevo bloque B66. |
| [B67](../bloques/B67.md) Institucionalidad, políticas públicas y servicios del agro chileno | 4 | — | Faltaban investigación forestal, incentivos agroambientales de suelos, estadísticas oficiales y cooperación internacional. |
| [B68](../bloques/B68.md) Investigación agronómica, metodología y experimentación | 4 | — | Faltaban búsqueda en bases científicas, análisis espacial, publicación y revisión por pares, y ciencia abierta. |
| [B69](../bloques/B69.md) Profesiones agrarias, ingeniería agronómica y extensión técnica | 4 | — | Faltaban comunicación técnica, docencia técnico-profesional, ética profesional y certificación de competencias laborales. |
| [B70](../bloques/B70.md) Innovación, transferencia tecnológica y transformación digital rural | 4 | — | Faltaban alfabetización digital, financiamiento de la innovación, vigilancia tecnológica y laboratorios vivos. |
| [B71](../bloques/B71.md) Laboratorios, proyectos integradores y portafolios finales | 5 | — | Faltaban proyectos integradores para huerto comunitario, viñedo, ganadería, agroindustria rural e incendios. |

## A02 · 2026-12-25

**Estado:** malla aprobada por el titular el 2026-12-25; contenido de clases pendiente de redacción y revisión.

Solicitud del titular: el programa recorría la cadena hasta la mesa, pero no explicaba qué aporta cada alimento a la salud humana. Se crea un bloque de nutrición humana con base en evidencia y guías alimentarias oficiales: nutrientes, alimentos de alto valor nutritivo (y el mito de los «superalimentos»), formas de cocinar y su efecto, y enfermedades asociadas a la alimentación como factores de riesgo poblacionales. El bloque educa; no prescribe dietas, dosis ni tratamientos, y cada unidad indica cuándo acudir a profesionales de nutrición y salud. La nutrición de los animales de granja se trata en B32 y B33.

Resultado: **+32 clases**, de ellas 32 en 1 bloques nuevos. Archivo fuente: [A02-nutricion-humana-2026-12-25.json](A02-nutricion-humana-2026-12-25.json).

### Bloques nuevos

| Bloque | Área | Clases | Justificación |
|---|---|:-:|---|
| [B55 Nutrición humana, alimentos y salud](../bloques/B55.md) | Alimentos, abastecimiento y comercialización | 32 | La cadena agroalimentaria termina en la salud de las personas. Faltaba explicar nutrientes, calidad de la dieta, efecto de la cocción y la relación entre alimentación y enfermedades crónicas, con evidencia, guías oficiales y límites explícitos frente a la atención clínica. |

### Bloques existentes

| Bloque | Nuevas | Reordenadas | Justificación |
|---|:-:|---|---|

## A03 · 2026-12-25

**Estado:** en revisión: pendiente de aprobación del contenido por el titular.

Solicitud del titular: reforzar el marco legal y estatal en cada etapa, del hogar a la exportación, e incorporar la crisis del río Mapocho de noviembre y diciembre de 2026. La auditoría mostró que el derecho estaba concentrado en B60–B62 y B67, con vacíos en el nivel doméstico y escolar, protección del consumidor, libre competencia, plazos de pago, procedimientos y recursos administrativos, transparencia, participación ciudadana, delitos ambientales, tribunales ambientales y derecho de emergencia. Las clases legales de una etapa concreta se insertan en el bloque de esa etapa; lo transversal forma el bloque B59, ubicado en el área de economía, asociatividad, leyes y comercio. Toda norma se citará en su texto consolidado vigente, con organismo competente y fecha de consulta; el programa no sustituye la asesoría jurídica.

Resultado: **+43 clases**, de ellas 22 en 1 bloques nuevos. Archivo fuente: [A03-marco-legal-y-caso-mapocho-2026-12-25.json](A03-marco-legal-y-caso-mapocho-2026-12-25.json).

### Bloques nuevos

| Bloque | Área | Clases | Justificación |
|---|---|:-:|---|
| [B59 Marco jurídico del sistema agroalimentario por etapas](../bloques/B59.md) | Economía, asociatividad, leyes y comercio | 22 | Las normas que regulan el alimento estaban repartidas por tema. Este bloque enseña a leer y aplicar el derecho a lo largo de toda la cadena —desde empezar a producir hasta la venta, los residuos y las emergencias— e incluye los derechos de la ciudadanía ante la autoridad (información, denuncia, participación, recursos y tribunales), con el caso Mapocho 2026 como análisis integrador. |

### Bloques existentes

| Bloque | Nuevas | Reordenadas | Justificación |
|---|:-:|---|---|
| [B01](../bloques/B01.md) Agricultura y naturaleza para niños | 1 | — | Introducir, a escala infantil, que existen derechos de la niñez y reglas para cuidar el agua, el suelo y los seres vivos, sin contenido jurídico técnico. |
| [B02](../bloques/B02.md) Huertos familiares y autocultivo para principiantes | 2 | — | Quien cultiva en casa no tenía orientación sobre reglamentos de copropiedad, arriendo y ordenanzas municipales, ni sobre qué exige la ley para vender excedentes. |
| [B03](../bloques/B03.md) Huertos urbanos, comunitarios, escolares e inclusivos | 1 | — | Los huertos escolares y comunitarios necesitan claridad sobre responsabilidad civil, seguros y deberes de cuidado de participantes, especialmente menores. |
| [B18](../bloques/B18.md) Hidrología, recursos hídricos y administración de cuencas | 1 | — | El caso Mapocho muestra el riesgo que la actividad minera en cabeceras de cuenca representa para el agua de riego aguas abajo. |
| [B20](../bloques/B20.md) Calidad del agua, contaminación y emergencia sanitaria | 2 | — | Faltaba el marco legal de las alertas sanitarias y la suspensión de captaciones, y un análisis técnico verificado del caso Mapocho 2026 complementario al caso de emergencia agrícola ya previsto. |
| [B47](../bloques/B47.md) Ingeniería de software, datos y ciberseguridad agroalimentaria | 1 | — | La gobernanza de datos agrícolas carecía de una clase sobre la ley chilena de protección de datos personales aplicada a productores, trabajadores y clientes. |
| [B52](../bloques/B52.md) Inocuidad, certificaciones y trazabilidad de alimentos | 1 | — | Ante contaminación del riego, la autoridad puede ordenar restringir la venta o destruir cultivos de forma preventiva; faltaba esa etapa entre el retiro de productos y las no conformidades. |
| [B54](../bloques/B54.md) Mercados agrícolas, ventas, ferias y comercialización digital | 1 | — | Los canales digitales no tenían su clase de obligaciones legales: información al consumidor, despacho, retracto y requisitos sanitarios. |
| [B58](../bloques/B58.md) Financiamiento agrícola, seguros y gestión del riesgo económico | 1 | — | Los seguros cubren riesgos propios, pero los daños causados por terceros (como una contaminación) requieren reclamaciones, indemnizaciones y prueba del perjuicio. |
| [B60](../bloques/B60.md) Derecho agrario, aguas, ordenamiento territorial y ambiente | 2 | — | Faltaban las facultades de la DGA en emergencias y la responsabilidad de empresas por contaminar aguas de riego, ambos centrales en el caso Mapocho. |
| [B63](../bloques/B63.md) Emergencias agroalimentarias, continuidad operativa y resiliencia | 2 | — | Faltaba el marco legal de la gestión de desastres en Chile y un caso nacional reciente de contaminación con respuesta institucional y continuidad productiva. |
| [B65](../bloques/B65.md) Desarrollo rural, inclusión y seguridad alimentaria | 1 | — | El acceso al agua como derecho humano y la situación de comunidades rurales afectadas por restricciones no estaban tratados. |
| [B67](../bloques/B67.md) Institucionalidad, políticas públicas y servicios del agro chileno | 1 | — | La institucionalidad no incluía a la Superintendencia del Medio Ambiente, que fiscaliza y sanciona incumplimientos ambientales que afectan al agro. |
| [B69](../bloques/B69.md) Profesiones agrarias, ingeniería agronómica y extensión técnica | 1 | — | Faltaba la responsabilidad profesional y los requisitos legales del ejercicio de la agronomía y de la firma de informes técnicos. |
| [B33](../bloques/B33.md) Producción animal: anatomía, nutrición, reproducción y sanidad | 1 | — | Ante muertes de animales por posible contaminación, se requiere notificar a la autoridad y documentar con peritaje, sin conclusiones apresuradas. |
| [B05](../bloques/B05.md) Jardinería, paisajismo y arboricultura urbana | 1 | — | El arbolado urbano y las áreas verdes se rigen por ordenanzas municipales que el bloque no abordaba. |
| [B55](../bloques/B55.md) Nutrición humana, alimentos y salud | 1 | — | La regulación de la publicidad de alimentos y de las advertencias nutricionales en Chile es parte del entorno alimentario y no estaba tratada. |

## A04 · 2026-12-25

**Estado:** en revisión: pendiente de aprobación del contenido por el titular.

Consulta del titular sobre nutrientes, química de las plantas, oxígeno, hidrógeno, ciclos del agua y de los elementos, tratamiento de agua, tecnología y robótica. La auditoría mostró que estos temas ya estaban cubiertos en B09, B12, B15, B16, B18–B20, B41 y B43–B45 (incluidos macro y micronutrientes, química del agua y de gases, aireación del suelo, hidrógeno verde y 29 clases de robótica). Se añaden solo los eslabones que faltaban para que la progresión sea fluida: la composición química de la planta y el origen del carbono, hidrógeno y oxígeno antes de los nutrientes minerales; la movilidad de nutrientes antes de diagnosticar deficiencias; cada ciclo biogeoquímico por separado tras la clase general; la fabricación de fertilizantes nitrogenados a partir de hidrógeno; los fundamentos del tratamiento de agua antes de su aplicación al riego y la depuración de aguas residuales antes de su reúso; el oxígeno disuelto en hidroponía; los fundamentos de control automático antes de actuadores y control de movimiento, y puertas de entrada a la tecnología para niños y escolares, sin operar máquinas. A pedido del titular se suman compuestos dañinos, venenos y ética agrícola. Ya existían plantas tóxicas (B07, B30, B36), seguridad química (B12), residuos de plaguicidas y micotoxinas (B20, B52), uso legal de plaguicidas, deriva y etiquetas (B34, B36, B61), prohibición del trabajo infantil (B61) y ética de la producción, la investigación, la biotecnología, la automatización y la profesión (B06, B45, B49, B68, B69). Se añaden los fundamentos de toxicología, la clasificación toxicológica de plaguicidas, la protección personal y la respuesta ante intoxicaciones, la prevención en el hogar y en la infancia, las toxinas naturales de los alimentos, el efecto de los plaguicidas sobre polinizadores y fauna, y la ética del trabajo, del ambiente, de las declaraciones verdes y de los dilemas reales del agro.

Resultado: **+27 clases**, de ellas 0 en 0 bloques nuevos. Archivo fuente: [A04-quimica-ciclos-agua-y-tecnologia-2026-12-25.json](A04-quimica-ciclos-agua-y-tecnologia-2026-12-25.json).

### Bloques existentes

| Bloque | Nuevas | Reordenadas | Justificación |
|---|:-:|---|---|
| [B01](../bloques/B01.md) Agricultura y naturaleza para niños | 2 | — | Puerta de entrada a la tecnología para niños: reconocer máquinas y robots del campo como ayudas, desde la observación y con reglas de seguridad, después de recorrer el camino del campo a la mesa. Además, tras los hábitos de seguridad, enseñar que hay plantas y productos que no se tocan ni se prueban y que siempre se avisa a un adulto. |
| [B02](../bloques/B02.md) Huertos familiares y autocultivo para principiantes | 1 | — | Tras prevenir plagas sin productos peligrosos, faltaba cómo guardar en casa los productos de jardín y limpieza y prevenir intoxicaciones de niños y mascotas. |
| [B03](../bloques/B03.md) Huertos urbanos, comunitarios, escolares e inclusivos | 1 | — | Los huertos escolares son el primer lugar donde se puede aprender tecnología con proyectos seguros; se ubica junto a la integración del huerto al currículo. |
| [B06](../bloques/B06.md) Sistemas agroalimentarios y fundamentos de la agricultura | 3 | — | La ética de la producción de alimentos se trataba en una sola clase general; se añaden la ética del trabajo agrícola, la responsabilidad ambiental con generaciones futuras y un taller de dilemas reales para cerrar el bloque. |
| [B09](../bloques/B09.md) Fisiología, ecofisiología y nutrición de plantas | 3 | — | Antes de estudiar macro y micronutrientes faltaba explicar de qué está hecha la planta y que carbono, hidrógeno y oxígeno —la mayor parte de su materia seca— provienen del aire y del agua; y antes de diagnosticar deficiencias, por qué unas aparecen en hojas viejas y otras en hojas nuevas. |
| [B12](../bloques/B12.md) Química, microbiología y ciencia aplicada | 2 | — | La química vegetal cubría carbohidratos, lípidos, proteínas y pigmentos; faltaban los metabolitos secundarios, responsables de aromas, sabores, defensas y propiedades de muchas plantas. Antes de la seguridad química en laboratorio y bodegas faltaban los conceptos básicos de toxicología que explican por qué un compuesto es dañino. |
| [B16](../bloques/B16.md) Química de suelos, fertilidad y fertilizantes | 1 | — | Conecta la química del hidrógeno con la fertilización: cómo se produce el amoníaco y los fertilizantes nitrogenados, su costo energético y la alternativa del amoníaco verde. |
| [B17](../bloques/B17.md) Biología del suelo, manejo orgánico y restauración | 3 | — | La clase de ciclos biogeoquímicos era general; cada ciclo tiene procesos, pérdidas y prácticas de manejo propios que conviene estudiar por separado antes de la materia orgánica y el compostaje. |
| [B20](../bloques/B20.md) Calidad del agua, contaminación y emergencia sanitaria | 1 | — | La clase de tratamiento para riego asumía conocer los procesos básicos; se añaden los fundamentos (coagulación, sedimentación, filtración, desinfección) inmediatamente antes. |
| [B22](../bloques/B22.md) Agroecología, biodiversidad y agricultura sustentable | 1 | — | Después de conocer las abejas nativas, se estudia cómo los plaguicidas afectan a polinizadores y fauna silvestre y cómo prevenirlo, antes del hábitat de enemigos naturales. |
| [B34](../bloques/B34.md) Entomología agrícola y manejo integrado de plagas | 1 | — | Antes del control químico conforme a etiqueta faltaba saber leer la clasificación toxicológica de un plaguicida y qué significa cada advertencia. |
| [B45](../bloques/B45.md) Robótica agrícola, automatización y sistemas autónomos | 1 | — | La robótica pasaba de la cinemática a actuadores y control sin presentar el lazo sensor–controlador–actuador y la realimentación, base de toda automatización. |
| [B48](../bloques/B48.md) Invernaderos, hidroponía, agricultura vertical y acuaponía | 1 | — | En hidroponía, el oxígeno disuelto en la solución determina la salud de las raíces; se ubica tras el monitoreo de pH y conductividad. |
| [B52](../bloques/B52.md) Inocuidad, certificaciones y trazabilidad de alimentos | 1 | — | Junto a micotoxinas y metales faltaban las toxinas naturales de plantas y hongos que llegan a los alimentos (papas verdes, hongos silvestres, legumbres crudas), con prevención y no con recetas de eliminación. |
| [B61](../bloques/B61.md) Legislación laboral, tributaria, sanitaria y seguridad agrícola | 2 | — | Tras el registro y uso legal de plaguicidas faltaban la protección personal y el reingreso seguro a sectores aplicados, y cómo reconocer una intoxicación aguda, actuar sin improvisar y notificarla. |
| [B64](../bloques/B64.md) Gestión ambiental, economía circular y recursos naturales | 3 | — | Antes de usar aguas tratadas faltaba cómo se depuran las aguas residuales de agroindustrias, planteles y viviendas rurales, incluidas las soluciones de depuración natural. Tras las certificaciones de sostenibilidad, cómo distinguir una declaración ambiental verificable del lavado de imagen verde. |

## A05 · 2026-12-25

**Estado:** en revisión: pendiente de aprobación del contenido por el titular.

Solicitud del titular: contrastar la malla con una carrera de Ingeniería Agronómica y con catálogos de formación agrícola. Se comparó con el plan de estudios vigente de Ingeniería Agronómica de la Universidad de Chile (10 semestres, consultado el 25-12-2026 en uchile.cl/carreras/4964), el major de Agronomía de la Pontificia Universidad Católica (cursos obligatorios Suelos y Fertilidad, Climatología, Agua y Riego, según su página de mallas) y el catálogo de FAO eLearning Academy. Las mallas de la Universidad Austral, la Universidad de O'Higgins y el detalle de la UC no pudieron leerse (acceso denegado o PDF sin texto extraíble) y quedan pendientes. Casi todas las asignaturas tienen equivalente en el programa: matemáticas, química, botánica, bioclimatología, economía y desarrollo territorial, genética, edafología, fisiología, estadística, producción animal y vegetal, sanidad vegetal, conservación de alimentos, suelos, recursos hídricos, manejo integrado de plagas, cultivos, fruticultura, agronegocios, inocuidad, cambio global, enología, agricultura digital, política agraria, emprendimiento y práctica integrada. Faltaban dos fundamentos de primer año —física y ecología general—, la bioquímica metabólica, la cervecería, la modelación de sistemas agropecuarios y la lectura científica en inglés (la carrera exige cuatro niveles de inglés).

Resultado: **+13 clases**, de ellas 0 en 0 bloques nuevos. Archivo fuente: [A05-contraste-malla-agronomia-2026-12-25.json](A05-contraste-malla-agronomia-2026-12-25.json).

### Bloques existentes

| Bloque | Nuevas | Reordenadas | Justificación |
|---|:-:|---|---|
| [B11](../bloques/B11.md) Matemática, estadística y mediciones agronómicas | 1 | — | La carrera incluye análisis y modelación de sistemas agropecuarios; el programa tenía modelos por tema, pero no una clase que enseñe a representar el predio como sistema y simularlo. |
| [B12](../bloques/B12.md) Química, microbiología y ciencia aplicada | 7 | — | Física es asignatura de primer año en Agronomía y el programa no la tenía como fundamento: se abre el bloque con la física que luego usan riego, suelos, clima, maquinaria y energía. Además, la bioquímica de la carrera exige ver las rutas metabólicas, no solo las moléculas. |
| [B22](../bloques/B22.md) Agroecología, biodiversidad y agricultura sustentable | 3 | — | Ecología es asignatura básica de la carrera; el bloque empezaba directamente en agroecología. Se anteponen los fundamentos ecológicos que la agroecología aplica. |
| [B51](../bloques/B51.md) Tecnología de alimentos, agroindustria y transformaciones | 1 | — | La carrera dicta fundamentos de enología y cervecería; la enología está en el bloque de viticultura y el lúpulo en cultivos industriales, pero faltaba la elaboración de cerveza, junto a las demás bebidas fermentadas. |
| [B68](../bloques/B68.md) Investigación agronómica, metodología y experimentación | 1 | — | La literatura agronómica de referencia está mayoritariamente en inglés y la carrera exige cuatro niveles de inglés; se añade una clase para leer artículos científicos en inglés, tras la búsqueda en bases de datos. |
