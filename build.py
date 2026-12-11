#!/usr/bin/env python3
"""EDVert website - ONE file holds the settings, all text (4 languages), styling and the page builder.
Run:  python3 build.py   -> writes _worker.js (the whole website) next to this file.
Sections: 1) SETTINGS  2) TEXT/TRANSLATIONS  3) BUILDER  4) STYLES (CSS) + SCRIPT (JS) at the bottom."""
# ---------------------------------------------------------------
# EDVert website CONTENT. Every text on the site lives in this file.
# Each entry has 4 values in this order: English, Bahasa Indonesia,
# Chinese (Simplified), Spanish.  To change a sentence, edit it here,
# then re-run build.py (or let Cloudflare run it for you).
# ---------------------------------------------------------------
L = ["en", "id", "zh", "es"]
HL = {"en": "en", "id": "id", "zh": "zh-Hans", "es": "es"}          # html / hreflang codes
OG = {"en": "en_US", "id": "id_ID", "zh": "zh_CN", "es": "es_ES"}
NATIVE = {"en": "English", "id": "Bahasa Indonesia", "zh": "中文", "es": "Español"}
SHORT = {"en": "EN", "id": "ID", "zh": "中文", "es": "ES"}


def T(*a):
    return dict(zip(L, a))


S = {
 # navigation + shared
 "home": T("Home", "Beranda", "首页", "Inicio"),
 "about": T("About", "Tentang Kami", "关于我们", "Nosotros"),
 "portfolio": T("Businesses", "Bisnis", "业务板块", "Negocios"),
 "markets": T("Markets", "Pasar", "目标市场", "Mercados"),
 "sustain": T("Sustainability", "Keberlanjutan", "可持续发展", "Sostenibilidad"),
 "innov": T("Innovation", "Inovasi", "创新与增长", "Innovación"),
 "news": T("News", "Berita", "新闻资讯", "Noticias"),
 "contact": T("Contact", "Kontak", "联系我们", "Contacto"),
 "menu": T("Menu", "Menu", "菜单", "Menú"),
 "skip": T("Skip to content", "Langsung ke konten", "跳到内容", "Ir al contenido"),
 "close": T("Close", "Tutup", "关闭", "Cerrar"),
 "tagline": T("Cultivating Possibilities. Creating Value.", "Menumbuhkan Peluang. Menciptakan Nilai.", "培育无限可能，创造价值。", "Cultivando posibilidades. Creando valor."),
 "privacy": T("Privacy Policy", "Kebijakan Privasi", "隐私政策", "Política de Privacidad"),
 "terms": T("Terms & Conditions", "Syarat & Ketentuan", "条款与条件", "Términos y condiciones"),
 "rights": T("All rights reserved.", "Hak cipta dilindungi.", "版权所有。", "Todos los derechos reservados."),
 "legal_ph": T("[Placeholder: legal text to be provided by your legal advisor.]", "[Placeholder: teks hukum disediakan oleh penasihat hukum Anda.]", "[占位内容：法律文本请由您的法律顾问提供。]", "[Marcador: el texto legal lo proporcionará su asesor jurídico.]"),
 "lang": T("Language", "Bahasa", "语言", "Idioma"),
 "ph_note": T("Placeholder content", "Konten placeholder", "占位内容", "Contenido de marcador"),
 # home
 "hero_h": T("From Aquaculture to Endless Possibilities.", "Dari Akuakultur Menuju Peluang Tanpa Batas.", "从水产养殖，走向无限可能。", "De la acuicultura a posibilidades infinitas."),
 "hero_p": T("Building a diversified aquaculture, seafood and food products group from our Malaysian foundations to opportunities across international markets.",
             "Membangun grup akuakultur, hasil laut, dan produk pangan yang terdiversifikasi, dari fondasi kami di Malaysia menuju peluang di pasar internasional.",
             "立足马来西亚，打造多元化的水产养殖、海鲜及食品集团，迈向国际市场。",
             "Construimos un grupo diversificado de acuicultura, mariscos y alimentos, desde nuestras raíces en Malasia hacia oportunidades en mercados internacionales."),
 "cta_explore": T("Explore Our Businesses", "Jelajahi Bisnis Kami", "探索我们的业务", "Explora nuestros negocios"),
 "cta_partner": T("Partner With EDVert", "Bermitra dengan EDVert", "与 EDVert 合作", "Asóciate con EDVert"),
 "scroll": T("Scroll", "Gulir", "向下滚动", "Desplazar"),
 "intro_h": T("Rooted in Aquaculture. Expanding Through Innovation", "Berakar pada Akuakultur. Berkembang melalui Inovasi", "根植水产养殖，以创新拓展未来", "Arraigados en la acuicultura. Creciendo con innovación"),
 "cta_discover": T("Discover EDVert", "Kenali EDVert", "了解 EDVert", "Descubre EDVert"),
 "eco_h": T("Our Business Ecosystem", "Ekosistem Bisnis Kami", "我们的业务生态", "Nuestro ecosistema de negocios"),
 "explore_div": T("Explore division", "Lihat divisi", "了解板块", "Ver división"),
 "chain_h": T("Beyond the Harvest", "Melampaui Panen", "超越收获", "Más allá de la cosecha"),
 "chain_p": T("Every harvest is an opportunity to create more value, across the whole chain.", "Setiap panen adalah peluang menciptakan nilai lebih, di seluruh rantai pasok.", "每一次收获，都是在整个产业链中创造更多价值的机会。", "Cada cosecha es una oportunidad de crear más valor en toda la cadena."),
 "chain": T(["Farming", "Harvesting", "Processing", "Product development", "Branding", "Distribution", "Consumers"],
            ["Budidaya", "Panen", "Pengolahan", "Pengembangan produk", "Branding", "Distribusi", "Konsumen"],
            ["养殖", "收获", "加工", "产品研发", "品牌建设", "分销", "消费者"],
            ["Cultivo", "Cosecha", "Procesamiento", "Desarrollo de productos", "Marca", "Distribución", "Consumidores"]),
 "phil_h": T("More Than Farming. More Than Seafood. More Possibilities.", "Lebih dari Bertani. Lebih dari Hasil Laut. Lebih Banyak Peluang.", "不止于养殖，不止于海鲜，更有无限可能。", "Más que cultivo. Más que mariscos. Más posibilidades."),
 "phil_p": T("We believe a successful aquaculture business should continuously evolve: creating value beyond raw production, developing products that answer real market needs, and staying open to new ideas, markets and possibilities.",
             "Kami percaya bisnis akuakultur yang sukses harus terus berkembang: menciptakan nilai di luar produksi mentah, mengembangkan produk yang menjawab kebutuhan pasar, dan terbuka pada ide, pasar, serta peluang baru.",
             "我们相信成功的水产养殖企业应不断进化：在原料生产之外创造价值，开发契合真实市场需求的产品，并始终对新想法、新市场和新机遇保持开放。",
             "Creemos que un negocio acuícola exitoso debe evolucionar continuamente: crear valor más allá de la producción primaria, desarrollar productos que respondan a necesidades reales del mercado y mantenerse abierto a nuevas ideas, mercados y posibilidades."),
 "markets_h": T("Markets We Aim to Serve", "Pasar yang Ingin Kami Layani", "我们的目标市场", "Mercados que aspiramos a atender"),
 "mk": T(["Seafood importers & distributors", "Restaurants & food service", "Hotels & hospitality", "Supermarkets & retailers", "Food manufacturers & processors", "OEM & private-label customers", "Online retailers & consumers"],
         ["Importir & distributor hasil laut", "Restoran & layanan makanan", "Hotel & perhotelan", "Supermarket & peritel", "Produsen & pengolah makanan", "Pelanggan OEM & private label", "Peritel online & konsumen"],
         ["海鲜进口商与分销商", "餐厅与餐饮服务", "酒店与酒店业", "超市与零售商", "食品制造与加工企业", "OEM 与自有品牌客户", "线上零售商与消费者"],
         ["Importadores y distribuidores de mariscos", "Restaurantes y servicios de alimentación", "Hoteles y hostelería", "Supermercados y minoristas", "Fabricantes y procesadores de alimentos", "Clientes OEM y marca privada", "Minoristas en línea y consumidores"]),
 "growth_h": T("Growth & Innovation", "Pertumbuhan & Inovasi", "增长与创新", "Crecimiento e innovación"),
 "growth_p": T("Our ambition is a diversified group with complementary businesses, multiple revenue streams and a portfolio of products and brands.",
               "Ambisi kami adalah grup terdiversifikasi dengan bisnis yang saling melengkapi, berbagai sumber pendapatan, serta portofolio produk dan merek.",
               "我们的目标是打造一个多元化集团，拥有互补的业务、多元的收入来源以及丰富的产品与品牌组合。",
               "Nuestra ambición es un grupo diversificado con negocios complementarios, múltiples fuentes de ingresos y una cartera de productos y marcas."),
 "cta_vision": T("Explore our vision", "Lihat visi kami", "了解我们的愿景", "Conoce nuestra visión"),
 "partner_h": T("Let's Create Value Together.", "Mari Ciptakan Nilai Bersama.", "携手共创价值。", "Creemos valor juntos."),
 "partner_p": T("Whether you are looking for seafood supply, product development, private-label opportunities or strategic partnerships, we welcome the opportunity to connect.",
                "Baik Anda mencari pasokan hasil laut, pengembangan produk, peluang private label, atau kemitraan strategis, kami menyambut kesempatan untuk terhubung.",
                "无论您寻求海鲜供应、产品开发、自有品牌合作还是战略伙伴关系，我们都欢迎与您联系。",
                "Ya busque suministro de mariscos, desarrollo de productos, marca privada o alianzas estratégicas, nos encantará conectar con usted."),
 "cta_conv": T("Start a Conversation", "Mulai Percakapan", "开始洽谈", "Iniciar una conversación"),
 "pop_h": T("Planning a partnership?", "Merencanakan kemitraan?", "正在考虑合作？", "¿Piensa en una alianza?"),
 "pop_p": T("Tell us about your supply, product or private-label needs and our team will respond.", "Ceritakan kebutuhan pasokan, produk, atau private label Anda dan tim kami akan menanggapi.", "告诉我们您的供应、产品或自有品牌需求，我们的团队将回复您。", "Cuéntenos sus necesidades de suministro, producto o marca privada y nuestro equipo responderá."),
 "pop_cta": T("Contact our team", "Hubungi tim kami", "联系我们的团队", "Contacte con nuestro equipo"),
 # about
 "about_h": T("About EDVert", "Tentang EDVert", "关于 EDVert", "Acerca de EDVert"),
 "who_h": T("Who We Are", "Siapa Kami", "我们是谁", "Quiénes somos"),
 "story_h": T("Our Story", "Kisah Kami", "我们的故事", "Nuestra historia"),
 "vision_h": T("Our Vision", "Visi Kami", "我们的愿景", "Nuestra visión"),
 "vision_p": T("To build a diversified and internationally recognised aquaculture and food products group, creating lasting value through quality products, innovative businesses and responsible growth.",
               "Membangun grup akuakultur dan produk pangan yang terdiversifikasi dan diakui secara internasional, menciptakan nilai jangka panjang melalui produk berkualitas, bisnis inovatif, dan pertumbuhan yang bertanggung jawab.",
               "打造多元化、享誉国际的水产养殖与食品集团，通过优质产品、创新业务和负责任的增长创造长久价值。",
               "Construir un grupo de acuicultura y alimentos diversificado y reconocido internacionalmente, creando valor duradero mediante productos de calidad, negocios innovadores y crecimiento responsable."),
 "mission_h": T("Our Mission", "Misi Kami", "我们的使命", "Nuestra misión"),
 "mission_p": T("To unlock the potential of aquaculture and seafood through farming, innovation, product diversification and strategic business development, creating meaningful value for customers, partners and the markets we serve.",
                "Membuka potensi akuakultur dan hasil laut melalui budidaya, inovasi, diversifikasi produk, dan pengembangan bisnis strategis, menciptakan nilai bermakna bagi pelanggan, mitra, dan pasar yang kami layani.",
                "通过养殖、创新、产品多元化和战略业务发展，释放水产养殖与海鲜的潜力，为客户、合作伙伴及所服务的市场创造有意义的价值。",
                "Liberar el potencial de la acuicultura y los mariscos mediante el cultivo, la innovación, la diversificación de productos y el desarrollo estratégico de negocios, creando valor significativo para clientes, socios y mercados."),
 "approach_h": T("Our Business Approach", "Pendekatan Bisnis Kami", "我们的经营方式", "Nuestro enfoque"),
 "approach_p": T("We bring together the foundations of farming with product development, processing, branding and distribution, guided by customer demand, product suitability, quality requirements and commercially viable supply chains.",
                 "Kami memadukan fondasi budidaya dengan pengembangan produk, pengolahan, branding, dan distribusi, dipandu oleh permintaan pelanggan, kesesuaian produk, standar mutu, dan rantai pasok yang layak secara komersial.",
                 "我们将养殖根基与产品研发、加工、品牌和分销相结合，以客户需求、产品适配性、质量要求和商业上可行的供应链为导向。",
                 "Unimos la base del cultivo con el desarrollo de productos, el procesamiento, la marca y la distribución, guiados por la demanda del cliente, la idoneidad del producto, los requisitos de calidad y cadenas de suministro comercialmente viables."),
 "leader_h": T("Leadership & Management", "Kepemimpinan & Manajemen", "领导团队", "Liderazgo y dirección"),
 "leader_p": T("[Placeholder: leadership profiles will be added here.]", "[Placeholder: profil kepemimpinan akan ditambahkan di sini.]", "[占位内容：领导团队简介将添加于此。]", "[Marcador: aquí se añadirán los perfiles del equipo directivo.]"),
 # portfolio / divisions
 "port_h": T("Our Business Portfolio", "Portofolio Bisnis Kami", "我们的业务组合", "Nuestra cartera de negocios"),
 "develop_h": T("What we are developing", "Yang sedang kami kembangkan", "我们的发展方向", "Lo que desarrollamos"),
 "concept_note": T("Brand names and packaging shown here are conceptual placeholders.", "Nama merek dan kemasan di sini hanyalah placeholder konseptual.", "此处展示的品牌名称和包装均为概念性占位内容。", "Los nombres de marca y envases mostrados son marcadores conceptuales."),
 "other_div": T("Other divisions", "Divisi lainnya", "其他业务板块", "Otras divisiones"),
 # markets / sustainability / innovation
 "mk_page_h": T("Markets & Industries", "Pasar & Industri", "市场与行业", "Mercados e industrias"),
 "sus_h": T("Sustainability & Responsible Aquaculture", "Keberlanjutan & Akuakultur Bertanggung Jawab", "可持续发展与负责任水产养殖", "Sostenibilidad y acuicultura responsable"),
 "sus_p": T("This page describes our aspirations and approach. It does not claim certifications or performance figures; verified achievements will be added once available.",
            "Halaman ini menjelaskan aspirasi dan pendekatan kami. Kami tidak mengklaim sertifikasi atau angka kinerja; capaian yang terverifikasi akan ditambahkan setelah tersedia.",
            "本页介绍我们的愿景与方法，不声称任何认证或绩效数据；经核实的成果将在具备后补充。",
            "Esta página describe nuestras aspiraciones y enfoque. No afirma certificaciones ni cifras de desempeño; los logros verificados se añadirán cuando estén disponibles."),
 "sus_items": T(["Responsible aquaculture", "Efficient resource use", "Environmental awareness", "Responsible sourcing", "Operational improvement", "Long-term development"],
                ["Akuakultur bertanggung jawab", "Pemanfaatan sumber daya efisien", "Kesadaran lingkungan", "Sumber pasokan bertanggung jawab", "Peningkatan operasional", "Pengembangan jangka panjang"],
                ["负责任的水产养殖", "高效利用资源", "环境意识", "负责任的采购", "运营改进", "长期发展"],
                ["Acuicultura responsable", "Uso eficiente de recursos", "Conciencia ambiental", "Abastecimiento responsable", "Mejora operativa", "Desarrollo a largo plazo"]),
 "aspiration": T("Our aspiration", "Aspirasi kami", "我们的愿景方向", "Nuestra aspiración"),
 "innov_h": T("Innovation & Growth", "Inovasi & Pertumbuhan", "创新与增长", "Innovación y crecimiento"),
 "innov_items": T(["Beyond raw seafood", "Value-added products", "Processing opportunities", "Consumer brands", "Complementary revenue streams", "Regional & international markets", "Strategic partnerships"],
                  ["Melampaui hasil laut mentah", "Produk bernilai tambah", "Peluang pengolahan", "Merek konsumen", "Sumber pendapatan pelengkap", "Pasar regional & internasional", "Kemitraan strategis"],
                  ["超越原料海鲜", "增值产品", "加工拓展", "消费品牌", "互补收入来源", "区域与国际市场", "战略合作"],
                  ["Más allá del marisco en bruto", "Productos de valor añadido", "Oportunidades de procesamiento", "Marcas de consumo", "Fuentes de ingresos complementarias", "Mercados regionales e internacionales", "Alianzas estratégicas"]),
 # news
 "news_h": T("News & Insights", "Berita & Wawasan", "新闻与洞察", "Noticias e ideas"),
 "news_p": T("Company announcements, business developments and aquaculture insights.", "Pengumuman perusahaan, perkembangan bisnis, dan wawasan akuakultur.", "公司公告、业务动态与水产养殖洞察。", "Anuncios de la empresa, novedades de negocio e ideas sobre acuicultura."),
 "sample": T("Sample article", "Artikel contoh", "示例文章", "Artículo de muestra"),
 "read": T("Read article", "Baca artikel", "阅读全文", "Leer artículo"),
 "sample_note": T("This is a clearly labelled sample article. Replace it with real company news.", "Ini adalah artikel contoh yang diberi label jelas. Ganti dengan berita perusahaan yang sebenarnya.", "这是明确标注的示例文章，请替换为真实的公司新闻。", "Este es un artículo de muestra claramente identificado. Sustitúyalo por noticias reales de la empresa."),
 # contact
 "contact_h": T("Let's Build Something Valuable Together.", "Mari Bangun Sesuatu yang Berharga Bersama.", "让我们携手创造有价值的未来。", "Construyamos juntos algo valioso."),
 "cats": T(["General enquiries", "Seafood supply", "Product development", "OEM & private label", "Distribution partnerships", "Strategic partnerships", "Other business opportunities"],
           ["Pertanyaan umum", "Pasokan hasil laut", "Pengembangan produk", "OEM & private label", "Kemitraan distribusi", "Kemitraan strategis", "Peluang bisnis lainnya"],
           ["一般咨询", "海鲜供应", "产品开发", "OEM 与自有品牌", "分销合作", "战略合作", "其他商业机会"],
           ["Consultas generales", "Suministro de mariscos", "Desarrollo de productos", "OEM y marca privada", "Alianzas de distribución", "Alianzas estratégicas", "Otras oportunidades"]),
 "f_name": T("Full name", "Nama lengkap", "姓名", "Nombre completo"),
 "f_company": T("Company name", "Nama perusahaan", "公司名称", "Empresa"),
 "f_email": T("Business email", "Email bisnis", "商务邮箱", "Correo corporativo"),
 "f_country": T("Country", "Negara", "国家/地区", "País"),
 "f_phone": T("Phone number", "Nomor telepon", "电话", "Teléfono"),
 "f_cat": T("Enquiry category", "Kategori pertanyaan", "咨询类别", "Categoría de consulta"),
 "f_msg": T("Message", "Pesan", "留言", "Mensaje"),
 "f_consent": T("I agree to the Privacy Policy and consent to being contacted.", "Saya menyetujui Kebijakan Privasi dan bersedia dihubungi.", "我同意隐私政策，并同意被联系。", "Acepto la Política de Privacidad y que me contacten."),
 "f_send": T("Send enquiry", "Kirim pertanyaan", "发送咨询", "Enviar consulta"),
 "e_req": T("Please fill in this field.", "Mohon isi kolom ini.", "请填写此项。", "Complete este campo."),
 "e_email": T("Enter a valid email address.", "Masukkan alamat email yang valid.", "请输入有效的邮箱地址。", "Introduzca un correo válido."),
 "e_ok": T("Thank you. Your enquiry has been sent.", "Terima kasih. Pertanyaan Anda telah terkirim.", "谢谢，您的咨询已发送。", "Gracias. Su consulta ha sido enviada."),
 "e_fail": T("Could not send. Please try again.", "Gagal mengirim. Silakan coba lagi.", "发送失败，请重试。", "No se pudo enviar. Inténtelo de nuevo."),
 "c_email": T("Email", "Email", "邮箱", "Correo"),
 "c_tel": T("Telephone", "Telepon", "电话", "Teléfono"),
 "c_addr": T("Office address", "Alamat kantor", "办公地址", "Dirección"),
 # ---- revised / added from the business background document ----
 "group": T("Aquaculture, Seafood & Food Products Group", "Grup Akuakultur, Hasil Laut & Produk Pangan", "水产养殖、海鲜与食品集团", "Grupo de acuicultura, mariscos y alimentos"),
 "intro_p": T("EDVert is a Singapore-based company bringing prawns from a Johor farm established in 1975 to market, and building a seafood and food products group around them.",
              "EDVert adalah perusahaan berbasis di Singapura yang membawa udang dari tambak di Johor yang berdiri sejak 1975 ke pasar, dan membangun grup hasil laut dan produk pangan di sekitarnya.",
              "EDVert 是一家总部位于新加坡的公司，将源自 1975 年创立的柔佛养殖场的对虾推向市场，并以此为基础打造海鲜与食品集团。",
              "EDVert es una empresa con sede en Singapur que lleva al mercado los langostinos de una granja de Johor fundada en 1975 y construye en torno a ellos un grupo de mariscos y alimentos."),
 "story_p": T("Our family has been part of the seafood industry since the early 1950s, when one grandfather began repairing trawlers and building sampans at a boatyard in Kang Kar, Singapore, and the other kept kelongs along the Straits of Johor.",
              "Keluarga kami telah berkecimpung di industri hasil laut sejak awal 1950-an, ketika seorang kakek mulai memperbaiki kapal pukat dan membuat sampan di galangan kapal di Kang Kar, Singapura, sementara kakek lainnya mengelola kelong di Selat Johor.",
              "我们的家族自 20 世纪 50 年代初便从事海产行业：祖父在新加坡康加（Kang Kar）的船坞修理拖网渔船、制造舢板，外祖父则在柔佛海峡一带经营渔栅（kelong）。",
              "Nuestra familia forma parte de la industria del marisco desde principios de la década de 1950, cuando un abuelo empezó a reparar arrastreros y construir sampanes en un astillero de Kang Kar, Singapur, y el otro mantenía kelongs a lo largo del estrecho de Johor."),
 "story2_p": T("In 1985 our father, Lee Heng Long, took charge of Penggarang Farms in Johor. For forty years, until 2025, he ran it with devotion, wiring the farm himself and building it one pond at a time. EDVert carries his craft forward.",
               "Pada 1985, ayah kami, Lee Heng Long, memimpin Penggarang Farms di Johor. Selama empat puluh tahun, hingga 2025, beliau mengelolanya dengan penuh dedikasi, memasang sendiri instalasi listrik tambak dan membangunnya satu kolam demi satu kolam. EDVert melanjutkan keahliannya.",
               "1985 年，我们的父亲 Lee Heng Long 接手柔佛的 Penggarang Farms。此后四十年，直至 2025 年，他倾注心血经营农场，亲自布设电路，一个池塘一个池塘地建设起来。EDVert 将传承他的手艺。",
               "En 1985 nuestro padre, Lee Heng Long, asumió la dirección de Penggarang Farms en Johor. Durante cuarenta años, hasta 2025, la dirigió con entrega, instalando él mismo la electricidad y construyendo la granja estanque a estanque. EDVert continúa su oficio."),
 "markets_p": T("Our focus is Malaysia and Singapore, with further markets planned once the brand is established. Tell us what you need and we will explore how we can support it.",
                "Fokus kami adalah Malaysia dan Singapura, dengan pasar lain direncanakan setelah merek mapan. Sampaikan kebutuhan Anda dan kami akan menjajaki cara mendukungnya.",
                "我们目前专注于马来西亚和新加坡，待品牌站稳脚跟后再拓展其他市场。请告诉我们您的需求，我们将探讨如何为您提供支持。",
                "Nos centramos en Malasia y Singapur, con más mercados previstos cuando la marca esté consolidada. Cuéntenos qué necesita y exploraremos cómo apoyarle."),
 "heritage_h": T("Seafood is in our family.", "Hasil laut ada dalam keluarga kami.", "海产，是我们的家族传承。", "El marisco está en nuestra familia."),
 "heritage_p": T("From a Singapore boatyard in the 1950s to a prawn farm in Johor, three generations have worked with the sea. EDVert is the next chapter.",
                 "Dari galangan kapal di Singapura pada 1950-an hingga tambak udang di Johor, tiga generasi telah berkarya bersama laut. EDVert adalah babak berikutnya.",
                 "从 20 世纪 50 年代新加坡的船坞，到柔佛的对虾养殖场，三代人与大海相伴。EDVert 是新的篇章。",
                 "Desde un astillero de Singapur en los años cincuenta hasta una granja de langostinos en Johor, tres generaciones han trabajado con el mar. EDVert es el siguiente capítulo."),
 "farm_h": T("Our farm in Johor", "Tambak kami di Johor", "我们位于柔佛的养殖场", "Nuestra granja en Johor"),
 "farm_p": T("Penggarang Farms, established in 1975, farms prawns in 12 large ponds, each about the size of a football field.",
             "Penggarang Farms, berdiri sejak 1975, membudidayakan udang di 12 kolam besar, masing-masing seluas lapangan sepak bola.",
             "Penggarang Farms 创立于 1975 年，在 12 个大型池塘中养殖对虾，每个池塘约有一个足球场大小。",
             "Penggarang Farms, fundada en 1975, cultiva langostinos en 12 grandes estanques, cada uno del tamaño aproximado de un campo de fútbol."),
 "species_h": T("Prawn species in Malaysian aquaculture", "Jenis udang dalam akuakultur Malaysia", "马来西亚水产养殖的对虾品种", "Especies de langostino en la acuicultura malasia"),
 "tiger_h": T("Tiger prawns", "Udang windu", "斑节对虾（虎虾）", "Langostinos tigre"),
 "tiger_p": T("Penaeus monodon. Large prawns with dark-banded shells and firm, sweet meat. They take longer to grow and are highly sought after for their quality.",
              "Penaeus monodon. Udang besar bercangkang belang gelap dengan daging kenyal dan manis. Pertumbuhannya lebih lama dan sangat dicari karena kualitasnya.",
              "Penaeus monodon。个头大，壳上有深色条纹，肉质紧实鲜甜。生长周期较长，因品质出众而备受青睐。",
              "Penaeus monodon. Langostinos grandes de caparazón con bandas oscuras y carne firme y dulce. Tardan más en crecer y son muy demandados por su calidad."),
 "vann_h": T("Whiteleg prawns (vannamei)", "Udang vaname", "南美白对虾", "Langostino blanco (vannamei)"),
 "vann_p": T("Penaeus vannamei, also called Pacific white shrimp and the most widely farmed prawn in the world.",
             "Penaeus vannamei, juga disebut udang putih Pasifik dan udang yang paling banyak dibudidayakan di dunia.",
             "Penaeus vannamei，又称太平洋白虾，是全球养殖最广泛的对虾品种。",
             "Penaeus vannamei, también llamado camarón blanco del Pacífico y el langostino más cultivado del mundo."),
 "ent_h": T("How the group works", "Cara kerja grup kami", "集团架构", "Cómo funciona el grupo"),
 "ent_r": T(["Producer", "Distribution", "Brand & go-to-market"], ["Produsen", "Distribusi", "Merek & strategi pasar"], ["生产", "分销", "品牌与市场拓展"], ["Productor", "Distribución", "Marca y salida al mercado"]),
 "ent_p": T(["Farms prawns in Johor. Established in 1975.", "Distributes Penggarang Farms prawns in Malaysia and Singapore from 2027.", "Leads marketing, rebranding and growth in the Singapore market. Established in 2025."],
            ["Membudidayakan udang di Johor. Berdiri sejak 1975.", "Mendistribusikan udang Penggarang Farms di Malaysia dan Singapura mulai 2027.", "Memimpin pemasaran, rebranding, dan pertumbuhan di pasar Singapura. Berdiri sejak 2025."],
            ["在柔佛养殖对虾，创立于 1975 年。", "自 2027 年起在马来西亚和新加坡分销 Penggarang Farms 的对虾。", "负责营销、品牌重塑及新加坡市场拓展。创立于 2025 年。"],
            ["Cultiva langostinos en Johor. Fundada en 1975.", "Distribuye los langostinos de Penggarang Farms en Malasia y Singapur desde 2027.", "Lidera el marketing, el rebranding y el crecimiento en el mercado de Singapur. Fundada en 2025."]),
 "road_h": T("Our roadmap", "Peta jalan kami", "发展路线图", "Nuestra hoja de ruta"),
 "road_note": T("Plans and timings are intentions and may change.", "Rencana dan jadwal adalah niat kami dan dapat berubah.", "计划与时间表为我们的意向，可能调整。", "Los planes y plazos son intenciones y pueden cambiar."),
 "road_t": T(["Q1 2027", "Q1 2028", "Q1 2029", "Q1 2032"], ["Q1 2027", "Q1 2028", "Q1 2029", "Q1 2032"], ["2027 年第一季度", "2028 年第一季度", "2029 年第一季度", "2032 年第一季度"], ["T1 2027", "T1 2028", "T1 2029", "T1 2032"]),
 "road_h4": T(["Build the brand", "Central kitchen & cold chain", "Singapore expansion", "Beyond Malaysia and Singapore"],
              ["Membangun merek", "Dapur pusat & rantai dingin", "Ekspansi ke Singapura", "Melampaui Malaysia dan Singapura"],
              ["打造品牌", "中央厨房与冷链", "拓展新加坡市场", "走向更多市场"],
              ["Construir la marca", "Cocina central y cadena de frío", "Expansión en Singapur", "Más allá de Malasia y Singapur"]),
 "road_p4": T(["Launch the new brand and this website, share our story, build presence in the market and seek wholesale and retail buyers.",
               "Set up a central kitchen and cold-chain processing centre in Johor Bahru, build our own cold storage and distribution capability, and open a retail and F&B concept selling frozen and live or fresh prawns and prepared prawn dishes.",
               "Obtain the licence to import frozen products into Singapore and serve consumers directly, farm to table, and retailers directly.",
               "Once the brand is established, open retail and F&B concept stores in target markets and export frozen prawns to markets outside Malaysia and Singapore."],
              ["Meluncurkan merek baru dan situs web ini, membagikan kisah kami, membangun kehadiran di pasar, serta mencari pembeli grosir dan ritel.",
               "Membangun dapur pusat dan pusat pengolahan rantai dingin di Johor Bahru, mengembangkan kemampuan penyimpanan dingin dan distribusi sendiri, serta membuka konsep ritel dan F&B yang menjual udang beku, hidup atau segar, dan hidangan udang matang.",
               "Memperoleh izin impor produk beku ke Singapura dan melayani konsumen secara langsung, dari tambak ke meja makan, serta peritel secara langsung.",
               "Setelah merek mapan, membuka toko konsep ritel dan F&B di pasar sasaran serta mengekspor udang beku ke pasar di luar Malaysia dan Singapura."],
              ["推出全新品牌与本网站，讲述我们的故事，建立市场影响力，并寻找批发和零售买家。",
               "在新山建立中央厨房与冷链加工中心，打造自有冷链仓储与配送能力，并开设零售兼餐饮概念店，销售冷冻、鲜活对虾及对虾熟食。",
               "取得向新加坡进口冷冻产品的执照，以“从农场到餐桌”的方式直达消费者，并直供零售商。",
               "品牌站稳脚跟后，在目标市场开设零售兼餐饮概念店，并向马来西亚和新加坡以外的市场出口冷冻对虾。"],
              ["Lanzar la nueva marca y este sitio web, contar nuestra historia, ganar presencia en el mercado y buscar compradores mayoristas y minoristas.",
               "Crear una cocina central y un centro de procesamiento de cadena de frío en Johor Bahru, desarrollar capacidad propia de almacenamiento y distribución en frío, y abrir un concepto de retail y restauración que venda langostinos congelados, vivos o frescos y platos preparados.",
               "Obtener la licencia para importar productos congelados a Singapur y atender directamente a consumidores, de la granja a la mesa, y a minoristas.",
               "Una vez consolidada la marca, abrir tiendas de concepto de retail y restauración en mercados objetivo y exportar langostinos congelados fuera de Malasia y Singapur."]),
 "eyebrow": T("Penggarang Farms · Johor, Malaysia · Since 1975", "Penggarang Farms · Johor, Malaysia · Sejak 1975", "Penggarang Farms · 马来西亚柔佛 · 创立于 1975 年", "Penggarang Farms · Johor, Malasia · Desde 1975"),
 "gallery_h": T("From our farm", "Dari tambak kami", "来自我们的养殖场", "Desde nuestra granja"),
 "t_news": T("News", "Berita", "新闻", "Noticia"),
 "t_ann": T("Announcement", "Pengumuman", "公告", "Anuncio"),
 "t_event": T("Event", "Acara", "活动", "Evento"),
 "latest_h": T("Latest from EDVert", "Terbaru dari EDVert", "EDVert 最新动态", "Lo último de EDVert"),
 "view_all": T("View all news", "Lihat semua berita", "查看全部新闻", "Ver todas las noticias"),
 "mk_d": T(["We aim to supply farmed prawns in the sizes and formats importers and distributors need, with specifications agreed upfront and supply planned around your demand.",
            "Consistent, quality prawns and ready-to-cook products for kitchens, with formats chosen to save preparation time and reduce waste.",
            "Premium prawns and prepared seafood for hotel kitchens, banquets and buffets, backed by dependable quality and clear communication.",
            "Retail-ready frozen products and branded packs developed for the shelf and freezer, supported by planned supply and product development.",
            "Prawn raw material, stocks, pastes and seasoning bases for manufacturers, with specifications tailored to your production needs.",
            "We can develop and produce prawn products under your own brand, from recipe and format to packaging, as our processing capability grows.",
            "Convenient frozen and ready-to-cook products for e-commerce and direct-to-consumer sales, bringing farm-fresh quality to the home."],
           ["Kami bertujuan memasok udang budidaya dalam ukuran dan format yang dibutuhkan importir dan distributor, dengan spesifikasi yang disepakati di awal dan pasokan yang direncanakan sesuai permintaan Anda.",
            "Udang berkualitas yang konsisten dan produk siap masak untuk dapur, dengan format yang dipilih untuk menghemat waktu persiapan dan mengurangi limbah.",
            "Udang premium dan hidangan laut olahan untuk dapur hotel, banquet, dan prasmanan, didukung kualitas yang andal dan komunikasi yang jelas.",
            "Produk beku siap ritel dan kemasan bermerek yang dikembangkan untuk rak dan freezer, didukung pasokan terencana dan pengembangan produk.",
            "Bahan baku udang, kaldu, pasta, dan dasar bumbu untuk produsen, dengan spesifikasi yang disesuaikan dengan kebutuhan produksi Anda.",
            "Kami dapat mengembangkan dan memproduksi produk udang dengan merek Anda sendiri, dari resep dan format hingga kemasan, seiring berkembangnya kemampuan pengolahan kami.",
            "Produk beku dan siap masak yang praktis untuk e-commerce dan penjualan langsung ke konsumen, menghadirkan kualitas segar dari tambak ke rumah."],
           ["我们致力于按进口商和分销商所需的规格与形式供应养殖对虾，事先约定规格，并根据您的需求规划供货。",
            "为厨房提供品质稳定的对虾及即烹产品，通过合适的规格形式节省备料时间、减少浪费。",
            "为酒店厨房、宴会和自助餐提供优质对虾及熟制海鲜，以可靠的品质和清晰的沟通为保障。",
            "为货架和冷柜开发的零售级冷冻产品与品牌包装，并以有计划的供应和产品研发为支撑。",
            "为制造商提供虾类原料、高汤、酱料和调味基底，并按您的生产需求定制规格。",
            "随着加工能力的提升，我们可为您以自有品牌开发和生产对虾产品，涵盖配方、规格形式到包装。",
            "为电商和直面消费者的销售提供便捷的冷冻及即烹产品，把农场的新鲜品质送到家中。"],
           ["Aspiramos a suministrar langostinos de cultivo en los calibres y formatos que necesitan importadores y distribuidores, con especificaciones acordadas de antemano y un suministro planificado según su demanda.",
            "Langostinos de calidad constante y productos listos para cocinar para cocinas profesionales, con formatos pensados para ahorrar tiempo de preparación y reducir el desperdicio.",
            "Langostinos premium y mariscos preparados para cocinas de hotel, banquetes y buffets, con calidad fiable y comunicación clara.",
            "Productos congelados listos para la venta y envases de marca pensados para estantería y congelador, con suministro planificado y desarrollo de producto.",
            "Materia prima de langostino, caldos, pastas y bases de sazón para fabricantes, con especificaciones adaptadas a sus necesidades de producción.",
            "Podemos desarrollar y producir productos de langostino con su propia marca, desde la receta y el formato hasta el envase, a medida que crece nuestra capacidad de procesamiento.",
            "Productos congelados y listos para cocinar para comercio electrónico y venta directa al consumidor, llevando la calidad de la granja al hogar."]),
 "sus_d": T(["We aim to farm prawns with care for the animals and the water, following good practice and improving as we learn. Seafood has been in our family for generations.",
             "We aim to use water, feed and energy thoughtfully, relying on aeration and careful pond management to reduce waste and keep our footprint in check.",
             "We aim to be a good neighbour to the land and waterways around our farm in Johor, watching pond conditions and the wider environment closely.",
             "We aim to work with suppliers and partners who share our standards for quality, traceability and fair dealing.",
             "We aim to keep improving how we farm, handle and deliver our prawns, learning from every harvest and investing in better processes.",
             "We aim to build a business that lasts into the next generation, balancing growth with care for people, community and place."],
            ["Kami bertujuan membudidayakan udang dengan memperhatikan hewan dan kualitas air, mengikuti praktik yang baik dan terus memperbaiki diri. Hasil laut sudah menjadi bagian keluarga kami selama beberapa generasi.",
             "Kami bertujuan menggunakan air, pakan, dan energi dengan bijak, mengandalkan aerasi dan pengelolaan kolam yang cermat untuk mengurangi limbah dan menjaga jejak lingkungan.",
             "Kami bertujuan menjadi tetangga yang baik bagi lahan dan perairan di sekitar tambak kami di Johor, dengan memantau kondisi kolam dan lingkungan sekitar secara cermat.",
             "Kami bertujuan bekerja dengan pemasok dan mitra yang berbagi standar kami dalam hal mutu, ketertelusuran, dan kejujuran dalam berbisnis.",
             "Kami bertujuan terus memperbaiki cara kami membudidayakan, menangani, dan mengirimkan udang, belajar dari setiap panen dan berinvestasi pada proses yang lebih baik.",
             "Kami bertujuan membangun bisnis yang bertahan hingga generasi berikutnya, menyeimbangkan pertumbuhan dengan kepedulian terhadap manusia, komunitas, dan lingkungan."],
            ["我们致力于以关爱对虾和水质的方式养殖，遵循良好规范并在实践中不断改进。海产行业已在我们家族中传承数代。",
             "我们致力于审慎使用水、饲料和能源，借助增氧和精细的池塘管理来减少浪费，控制环境足迹。",
             "我们致力于善待柔佛养殖场周边的土地与水域，密切关注池塘状况及周边环境。",
             "我们致力于与认同我们在品质、可追溯性和公平交易方面标准的供应商和伙伴合作。",
             "我们致力于不断改进养殖、处理和配送对虾的方式，从每一次收获中学习，并投入更好的流程。",
             "我们致力于打造能够传承至下一代的事业，在增长与关爱员工、社区和家园之间保持平衡。"],
            ["Aspiramos a cultivar langostinos cuidando a los animales y el agua, siguiendo buenas prácticas y mejorando con la experiencia. El marisco forma parte de nuestra familia desde hace generaciones.",
             "Aspiramos a usar el agua, el alimento y la energía con criterio, apoyándonos en la aireación y en una gestión cuidadosa de los estanques para reducir el desperdicio y mantener bajo control nuestra huella.",
             "Aspiramos a ser buenos vecinos de la tierra y las aguas que rodean nuestra granja en Johor, vigilando de cerca el estado de los estanques y el entorno.",
             "Aspiramos a trabajar con proveedores y socios que compartan nuestros estándares de calidad, trazabilidad y trato justo.",
             "Aspiramos a mejorar continuamente cómo cultivamos, manejamos y entregamos nuestros langostinos, aprendiendo de cada cosecha e invirtiendo en mejores procesos.",
             "Aspiramos a construir un negocio que perdure hasta la próxima generación, equilibrando el crecimiento con el cuidado de las personas, la comunidad y el entorno."]),
 "chain_d": T(["Prawns raised in our family farm's ponds in Johor, Malaysia.", "Careful harvesting that protects freshness and quality.", "Turning the catch into the formats customers need.", "New seafood products and ingredients shaped by real market needs.", "Distinctive brands that carry our story to customers.", "Building cold-chain distribution to reach buyers in Malaysia and Singapore.", "Convenient, quality seafood for tables at home and beyond."],
              ["Udang dibudidayakan di kolam tambak keluarga kami di Johor, Malaysia.", "Panen yang cermat untuk menjaga kesegaran dan kualitas.", "Mengolah hasil panen menjadi format yang dibutuhkan pelanggan.", "Produk dan bahan hasil laut baru yang dibentuk oleh kebutuhan pasar yang nyata.", "Merek khas yang membawa kisah kami kepada pelanggan.", "Membangun distribusi rantai dingin untuk menjangkau pembeli di Malaysia dan Singapura.", "Hasil laut berkualitas yang praktis untuk meja makan di rumah dan sekitarnya."],
              ["对虾养殖于我们位于马来西亚柔佛的家族养殖场池塘中。", "细心收获，守护新鲜与品质。", "将收获加工成客户所需的各种规格形式。", "围绕真实市场需求开发新的海鲜产品与食品原料。", "以独特品牌向客户传递我们的故事。", "建设冷链配送，触达马来西亚和新加坡的买家。", "把便捷优质的海鲜送上家庭及更多人的餐桌。"],
              ["Langostinos criados en los estanques de nuestra granja familiar en Johor, Malasia.", "Una cosecha cuidadosa que protege la frescura y la calidad.", "Transformamos la cosecha en los formatos que necesitan los clientes.", "Nuevos productos e ingredientes del mar creados a partir de necesidades reales del mercado.", "Marcas distintivas que llevan nuestra historia a los clientes.", "Desarrollamos una distribución en cadena de frío para llegar a compradores en Malasia y Singapur.", "Marisco práctico y de calidad para las mesas de casa y más allá."]),
 "innov_d": T(["Looking past raw prawns to build more value from every harvest.", "Breaded and tempura prawns, dumplings and ready-to-cook meals.", "Growing our own processing and cold-chain capabilities.", "Retail and online brands that bring our products into homes.", "Several businesses that support one another and spread risk.", "Starting with Malaysia and Singapore, then looking further afield.", "Working with partners who share our standards and ambition."],
              ["Melihat lebih jauh dari udang mentah untuk menciptakan nilai lebih dari setiap panen.", "Udang tepung dan tempura, dumpling, dan makanan siap masak.", "Mengembangkan kemampuan pengolahan dan rantai dingin kami sendiri.", "Merek ritel dan online yang membawa produk kami ke rumah-rumah.", "Beberapa bisnis yang saling mendukung dan membagi risiko.", "Dimulai dari Malaysia dan Singapura, lalu menatap pasar yang lebih jauh.", "Bekerja dengan mitra yang berbagi standar dan ambisi kami."],
              ["超越原料对虾，从每一次收获中创造更多价值。", "裹粉虾、天妇罗虾、饺子和即烹餐食。", "发展自有的加工与冷链能力。", "通过零售和线上品牌，把产品送入千家万户。", "多项业务相互支撑，分散风险。", "从马来西亚和新加坡起步，再放眼更远的市场。", "与认同我们标准与志向的伙伴携手合作。"],
              ["Ir más allá del langostino en bruto para crear más valor de cada cosecha.", "Langostinos empanados y en tempura, dumplings y platos listos para cocinar.", "Desarrollar nuestra propia capacidad de procesamiento y cadena de frío.", "Marcas de retail y en línea que llevan nuestros productos a los hogares.", "Varios negocios que se apoyan entre sí y reparten el riesgo.", "Empezamos por Malasia y Singapur y después miramos más lejos.", "Trabajar con socios que comparten nuestros estándares y nuestra ambición."]),
 "plan": T("Planned", "Direncanakan", "计划中", "Previsto"),
}

# The six business divisions. 'kind' picks the placeholder artwork style.
DIVS = [
 {"slug": "aquaculture-farming", "kind": "pond",
  "name": T("Aquaculture & Farming", "Akuakultur & Budidaya", "水产养殖与养殖业务", "Acuicultura y cultivo"),
  "desc": T("Our foundation. Cultivating quality prawns while building opportunities across farming, live seafood and fresh seafood supply.",
            "Fondasi kami. Membudidayakan udang berkualitas sambil membangun peluang di budidaya, hasil laut hidup, dan pasokan hasil laut segar.",
            "我们的根基。养殖优质对虾，并拓展养殖、活鲜与鲜海鲜供应的机会。",
            "Nuestra base. Cultivamos langostinos de calidad y desarrollamos oportunidades en cultivo, marisco vivo y suministro de marisco fresco."),
  "items": T(["Prawn farming", "Aquaculture operations", "Harvesting", "Live seafood", "Fresh seafood supply", "Farming development"],
             ["Budidaya udang", "Operasi akuakultur", "Panen", "Hasil laut hidup", "Pasokan hasil laut segar", "Pengembangan budidaya"],
             ["对虾养殖", "水产养殖运营", "捕捞收获", "活鲜海鲜", "鲜海鲜供应", "养殖发展机会"],
             ["Cultivo de langostinos", "Operaciones acuícolas", "Cosecha", "Marisco vivo", "Suministro de marisco fresco", "Desarrollo del cultivo"])},
 {"slug": "fresh-frozen-seafood", "kind": "frozen",
  "name": T("Fresh & Frozen Seafood", "Hasil Laut Segar & Beku", "鲜活与冷冻海鲜", "Mariscos frescos y congelados"),
  "desc": T("Seafood in the formats and specifications customers need, from live and chilled to whole frozen, peeled, deveined and IQF prawns.",
            "Hasil laut dalam format dan spesifikasi yang dibutuhkan pelanggan, dari hidup dan dingin hingga beku utuh, kupas, buang usus, dan IQF.",
            "按客户所需规格提供海鲜，从活鲜、冰鲜到整只冷冻、去壳、去虾线及单体速冻（IQF）对虾。",
            "Mariscos en los formatos y especificaciones que el cliente necesita: vivos, refrigerados, congelados enteros, pelados, desvenados e IQF."),
  "items": T(["Live prawns", "Chilled prawns", "Whole frozen prawns", "Peeled prawns", "Deveined prawns", "IQF prawns"],
             ["Udang hidup", "Udang dingin", "Udang beku utuh", "Udang kupas", "Udang buang usus", "Udang IQF"],
             ["活虾", "冰鲜虾", "整只冷冻虾", "去壳虾", "去虾线虾", "IQF 速冻虾"],
             ["Langostinos vivos", "Langostinos refrigerados", "Langostinos enteros congelados", "Langostinos pelados", "Langostinos desvenados", "Langostinos IQF"])},
 {"slug": "value-added-foods", "kind": "food",
  "name": T("Value-Added Food Products", "Produk Pangan Bernilai Tambah", "增值食品", "Alimentos de valor añadido"),
  "desc": T("Turning seafood into convenient, versatile foods: breaded prawns, tempura, dumplings, patties, marinated products and ready-to-cook meals.",
            "Mengubah hasil laut menjadi makanan praktis dan serbaguna: udang tepung, tempura, dumpling, patty, produk marinasi, dan makanan siap masak.",
            "将海鲜转化为便捷多样的美食：裹粉虾、天妇罗、饺子、虾饼、腌制产品及即烹餐食。",
            "Transformamos el marisco en alimentos prácticos y versátiles: langostinos empanados, tempura, dumplings, hamburguesas, marinados y platos listos para cocinar."),
  "items": T(["Breaded prawns", "Tempura prawns", "Prawn dumplings", "Prawn patties", "Marinated seafood", "Ready-to-cook meals"],
             ["Udang tepung", "Udang tempura", "Dumpling udang", "Patty udang", "Hasil laut marinasi", "Makanan siap masak"],
             ["裹粉虾", "天妇罗虾", "虾饺", "虾饼", "腌制海鲜", "即烹餐食"],
             ["Langostinos empanados", "Langostinos en tempura", "Dumplings de langostino", "Hamburguesas de langostino", "Marisco marinado", "Platos listos para cocinar"])},
 {"slug": "ingredients-solutions", "kind": "ingredient",
  "name": T("Seafood Ingredients & Solutions", "Bahan & Solusi Hasil Laut", "海鲜原料与解决方案", "Ingredientes y soluciones del mar"),
  "desc": T("Unlocking seafood as an ingredient through prawn stocks, seasoning powders, pastes, sauces and flavour bases.",
            "Mengembangkan hasil laut sebagai bahan melalui kaldu udang, bumbu bubuk, pasta, saus, dan dasar rasa.",
            "通过虾高汤、调味粉、酱料、酱汁和风味基底，释放海鲜作为食品原料的潜力。",
            "Desarrollamos el marisco como ingrediente: caldos de langostino, sazonadores en polvo, pastas, salsas y bases de sabor."),
  "items": T(["Prawn stocks", "Seasoning powders", "Seafood pastes", "Sauces", "Flavour bases", "Specialised ingredients"],
             ["Kaldu udang", "Bumbu bubuk", "Pasta hasil laut", "Saus", "Dasar rasa", "Bahan khusus"],
             ["虾高汤", "调味粉", "海鲜酱", "酱汁", "风味基底", "特色食品原料"],
             ["Caldos de langostino", "Sazonadores en polvo", "Pastas de marisco", "Salsas", "Bases de sabor", "Ingredientes especializados"])},
 {"slug": "consumer-brands-retail", "kind": "brand",
  "name": T("Consumer Brands & Retail", "Merek Konsumen & Ritel", "消费品牌与零售", "Marcas de consumo y retail"),
  "desc": T("Distinctive product brands for retail, e-commerce and direct-to-consumer markets, bringing convenient seafood experiences to more people.",
            "Merek produk khas untuk ritel, e-commerce, dan pasar langsung ke konsumen, menghadirkan pengalaman hasil laut yang praktis bagi lebih banyak orang.",
            "为零售、电商及直面消费者市场打造独特的产品品牌，让更多人享受便捷的海鲜美食。",
            "Marcas distintivas para retail, comercio electrónico y venta directa al consumidor, llevando experiencias de marisco prácticas a más personas."),
  "items": T(["Consumer seafood brands", "Frozen retail products", "Convenient meals", "E-commerce", "Direct-to-consumer"],
             ["Merek hasil laut konsumen", "Produk beku ritel", "Makanan praktis", "E-commerce", "Langsung ke konsumen"],
             ["消费海鲜品牌", "冷冻零售产品", "便捷餐食", "电子商务", "直面消费者"],
             ["Marcas de marisco de consumo", "Productos congelados de retail", "Comidas prácticas", "Comercio electrónico", "Venta directa al consumidor"])},
 {"slug": "strategic-ventures", "kind": "network",
  "name": T("Strategic Ventures & Business Development", "Usaha Strategis & Pengembangan Bisnis", "战略投资与业务发展", "Proyectos estratégicos y desarrollo de negocios"),
  "desc": T("Exploring complementary opportunities in aquaculture, food production, processing, distribution, private-label manufacturing and partnerships.",
            "Menjajaki peluang pelengkap di akuakultur, produksi pangan, pengolahan, distribusi, manufaktur private label, dan kemitraan.",
            "探索水产养殖、食品生产、加工、分销、自有品牌制造及战略合作等互补机会。",
            "Exploramos oportunidades complementarias en acuicultura, producción de alimentos, procesamiento, distribución, marca privada y alianzas."),
  "items": T(["Strategic partnerships", "Joint ventures", "Private-label manufacturing", "OEM opportunities", "Processing capabilities", "Regional business development"],
             ["Kemitraan strategis", "Usaha patungan", "Manufaktur private label", "Peluang OEM", "Kapabilitas pengolahan", "Pengembangan bisnis regional"],
             ["战略合作", "合资企业", "自有品牌制造", "OEM 机会", "加工能力", "区域业务发展"],
             ["Alianzas estratégicas", "Empresas conjuntas", "Fabricación de marca privada", "Oportunidades OEM", "Capacidad de procesamiento", "Desarrollo regional"])},
]

NEWS = [
 {"slug": "introducing-edvert",
  "title": T("Introducing EDVert", "Memperkenalkan EDVert", "EDVert 品牌介绍", "Presentamos EDVert"),
  "ex": T("A Malaysian aquaculture and food products group built on prawn farming.", "Grup akuakultur dan produk pangan Malaysia yang berakar pada budidaya udang.", "一家以对虾养殖为根基的马来西亚水产与食品集团。", "Un grupo malasio de acuicultura y alimentos con raíces en el cultivo de langostinos.")},
 {"slug": "from-farm-to-product",
  "title": T("From farm to product: why value-added matters", "Dari tambak ke produk: mengapa nilai tambah penting", "从养殖到产品：增值为何重要", "De la granja al producto: por qué importa el valor añadido"),
  "ex": T("How processing and product development turn every harvest into more value.", "Bagaimana pengolahan dan pengembangan produk mengubah setiap panen menjadi nilai lebih.", "加工与产品研发如何让每一次收获创造更多价值。", "Cómo el procesamiento y el desarrollo de productos convierten cada cosecha en más valor.")},
 {"slug": "what-buyers-look-for",
  "title": T("Aquaculture insights: what buyers look for", "Wawasan akuakultur: yang dicari pembeli", "水产养殖洞察：买家关注什么", "Ideas sobre acuicultura: qué buscan los compradores"),
  "ex": T("Quality, consistency and traceable supply matter to modern seafood buyers.", "Mutu, konsistensi, dan pasokan yang dapat dilacak penting bagi pembeli hasil laut modern.", "品质、稳定性和可追溯的供应对现代海鲜买家至关重要。", "La calidad, la consistencia y el suministro trazable importan a los compradores modernos de mariscos.")},
]


# Planned items shown as notes on division pages (from the business plan)
DIVS[1]["plan"] = T("Advanced freezing technology, in collaboration with Agrifreeze.", "Teknologi pembekuan canggih, bekerja sama dengan Agrifreeze.", "与 Agrifreeze 合作，采用先进冷冻技术。", "Tecnología de congelación avanzada, en colaboración con Agrifreeze.")
DIVS[4]["plan"] = T("A retail and F&B concept in Malaysia, then in target markets.", "Konsep ritel dan F&B di Malaysia, lalu di pasar sasaran.", "先在马来西亚开设零售兼餐饮概念店，再拓展至目标市场。", "Un concepto de retail y restauración en Malasia y después en otros mercados.")
DIVS[5]["plan"] = T("A central kitchen and cold-chain processing centre in Johor Bahru.", "Dapur pusat dan pusat pengolahan rantai dingin di Johor Bahru.", "在新山设立中央厨房与冷链加工中心。", "Una cocina central y un centro de procesamiento de cadena de frío en Johor Bahru.")


# ================= BUILDER (settings are the first lines of this part) =================
#!/usr/bin/env python3
"""EDVert site builder. Run:  python3 build.py   -> creates the finished website in the 'site' folder."""
import os, glob, shutil, random, json, html

# ======================= SETTINGS (edit these) =======================
SITE_URL = "https://www.edvert.example"   # leave as is: the live website address is detected automatically
GA_ID = ""            # Google Analytics ID, e.g. "G-XXXXXXXXXX" (leave empty for none)
GSC_VERIFY = ""       # Google Search Console verification code (leave empty for none)
CONTACT_EMAIL = "contact@edvertglobal.com"   # shown on the website
NOTIFY_EMAIL = "julian.chua.business@gmail.com"   # every enquiry form is emailed here
ADMIN_PASSWORD_SHA256 = "7a7aabfcd171a48f89b33e7259e08b90822a2802165244d4aeced8cf945429e7"   # first admin password (change it inside the dashboard)
PHONE = ""
ADDRESS = ""
SOCIAL = {"LinkedIn": "", "Facebook": "", "Instagram": ""}   # paste your page links; empty = hidden
# =====================================================================

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "_build")   # temporary; packed into the single file _worker.js
IMG = OUT
PHOTOS = ROOT
NAV = [("about", "about/"), ("portfolio", "portfolio/"), ("markets", "markets/"), ("sustain", "sustainability/"), ("innov", "innovation/"), ("news", "news/")]


def e(s): return html.escape(s, quote=True)
def tr(k, l): return S[k][l]
def P(l, p=""): return "/" + l + ("-" + p.strip("/").replace("/", "-") if p else "")   # flat URLs: /en-about


# ---------------- placeholder artwork (replaced automatically by files in /photos) ----------------
def art(kind, seed):
    r = random.Random(seed); G = ["#0b3a2f", "#123D32", "#1b5444", "#2a6b57", "#3a806a"]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice"><rect width="1200" height="800" fill="#092C25"/>']
    if kind == "pond":
        for i in range(4):
            for j in range(3):
                x = 40 + i * 290 + r.randint(-8, 8); y = 40 + j * 250 + r.randint(-8, 8)
                o.append(f'<rect x="{x}" y="{y}" width="260" height="215" rx="14" fill="{r.choice(G)}" stroke="#A7B9A5" stroke-width="5"/>')
                for k in range(2):
                    cx, cy = x + 80 + k * 100, y + 105
                    o.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#F7F5EF" opacity=".7"/><circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="#F7F5EF" opacity=".4" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="#F7F5EF" opacity=".2" stroke-width="2"/>')
    elif kind == "frozen":
        for _ in range(70):
            x, y, s = r.randint(0, 1200), r.randint(0, 800), r.randint(20, 70); c = r.choice(["#A7B9A5", "#F7F5EF", "#D9D0BE"])
            for a in ((s, 0), (0, s), (s * .7, s * .7), (s * .7, -s * .7)):
                o.append(f'<line x1="{x-a[0]}" y1="{y-a[1]}" x2="{x+a[0]}" y2="{y+a[1]}" stroke="{c}" stroke-width="3" opacity=".5"/>')
    elif kind == "food":
        for _ in range(26):
            x, y, s = r.randint(60, 1140), r.randint(60, 740), r.randint(40, 110)
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{s}" ry="{s*.7:.0f}" fill="{r.choice(["#B88B5A","#D9D0BE","#1b5444"])}" opacity=".85" transform="rotate({r.randint(0,180)} {x} {y})"/>')
    elif kind == "ingredient":
        for _ in range(220):
            o.append(f'<circle cx="{r.randint(0,1200)}" cy="{r.randint(0,800)}" r="{r.randint(4,30)}" fill="{r.choice(["#B88B5A","#D9D0BE","#A7B9A5","#2a6b57"])}" opacity=".8"/>')
    elif kind == "brand":
        for i in range(5):
            x = 80 + i * 220; h = r.randint(300, 560)
            o.append(f'<rect x="{x}" y="{780-h}" width="170" height="{h}" rx="8" fill="{r.choice(G)}" stroke="#D9D0BE" stroke-width="3"/><rect x="{x}" y="{780-h+h*.35:.0f}" width="170" height="60" fill="#B88B5A"/>')
    else:
        pts = [(r.randint(80, 1120), r.randint(80, 720)) for _ in range(16)]
        for a in pts:
            for b in pts:
                if abs(a[0] - b[0]) + abs(a[1] - b[1]) < 380: o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#A7B9A5" opacity=".4" stroke-width="2"/>')
        for a in pts: o.append(f'<circle cx="{a[0]}" cy="{a[1]}" r="{r.randint(8,18)}" fill="#B88B5A"/>')
    o.append('<text x="24" y="776" font-size="22" fill="#F7F5EF" opacity=".6" font-family="sans-serif">Placeholder image</text></svg>')
    return "".join(o)


SLOTS = {"hero": ("pond", 1)}          # only 7 real image files are made; everything else re-uses them
for i, d in enumerate(DIVS): SLOTS[f"div{i+1}"] = (d["kind"], 20 + i)
ALIAS = {"intro": "div1", "phil": "div2", "growth": "div6", "about": "div1", "sus": "div1", "markets": "div5", "innov": "div3", "heritage": "div4", "farm": "div1",
         "ph-about": "hero", "ph-portfolio": "hero", "ph-markets": "hero", "ph-sus": "hero", "ph-innov": "hero", "ph-news": "hero", "ph-contact": "hero", "ph-legal": "hero",
         "news1": "div1", "news2": "div3", "news3": "div2"}
PHOTOMAP = {"hero": "m-hero.jpg", "intro": "m-man.jpg", "phil": "m-walk.jpg", "growth": "m-reflect.jpg", "heritage": "m-clear.jpg", "about": "m-sticks.jpg", "sus": "m-water.jpg",
            "markets": "m-harvest.jpg", "innov": "m-aerators.jpg", "farm": "m-harvest.jpg", "div1": "m-aerators.jpg", "div2": "m-basket.jpg", "div3": "m-net.jpg", "div4": "m-water.jpg",
            "div5": "m-walk.jpg", "div6": "m-sticks.jpg", "inset1": "m-harvest.jpg", "inset2": "m-basket.jpg", "ph-about": "m-sticks.jpg", "ph-portfolio": "m-hero.jpg", "ph-markets": "m-reflect.jpg",
            "ph-sus": "m-water.jpg", "ph-innov": "m-aerators.jpg", "ph-news": "m-walk.jpg", "ph-contact": "m-man.jpg", "ph-legal": "m-clear.jpg", "news1": "m-man.jpg", "news2": "m-harvest.jpg", "news3": "m-aerators.jpg"}
ALIAS.update({"inset1": "div1", "inset2": "div2", "s1": "div1", "s2": "div2", "s3": "div3", "s4": "div4", "s5": "div5", "s6": "div6", "r1": "div1", "r2": "div2", "r3": "div3", "r4": "div4"})
PHOTOMAP.update({"s1": "m-harvest.jpg", "s2": "m-aerators.jpg", "s3": "m-water.jpg", "s4": "m-basket.jpg", "s5": "m-sticks.jpg", "s6": "m-walk.jpg", "r1": "m-man.jpg", "r2": "m-net.jpg", "r3": "m-reflect.jpg", "r4": "m-aerators.jpg"})
BASKET_VIDEO = None
GREEN_VIDEO = None
IMGFILE = {}
HERO_VIDEO = None


def load_media():
    """Your farm photos and videos live inside _worker.js. They come from a _media folder if present, otherwise from the existing _worker.js."""
    import base64
    found = {}; md = os.path.join(ROOT, "_media")
    if os.path.isdir(md):
        for f in os.listdir(md): found[f] = open(os.path.join(md, f), "rb").read()
    elif os.path.isfile(os.path.join(ROOT, "_worker.js")):
        s = open(os.path.join(ROOT, "_worker.js"), encoding="utf-8").read()
        for k, v in json.loads(s[s.index("const FILES = ") + 14: s.index(";\nconst TOKEN")]).items():
            if k.startswith("/m-"): found[k[1:]] = base64.b64decode(v[1])
    for n, d in found.items(): open(os.path.join(OUT, n), "wb").write(d)
    return found


def make_images():
    global HERO_VIDEO, BASKET_VIDEO, GREEN_VIDEO
    os.makedirs(IMG, exist_ok=True)
    for slot, (kind, seed) in SLOTS.items():
        found = [f for ext in ("jpg", "jpeg", "png", "webp", "avif") for f in glob.glob(os.path.join(PHOTOS, f"photo-{slot}.{ext}"))]
        if found:
            IMGFILE[slot] = os.path.basename(found[0])
        else:
            name = f"img-{slot}.svg"; open(os.path.join(IMG, name), "w").write(art(kind, seed)); IMGFILE[slot] = name
    for a, tg in ALIAS.items(): IMGFILE[a] = IMGFILE[tg]
    media = load_media()
    for slot, fn in PHOTOMAP.items():
        if fn in media: IMGFILE[slot] = fn
    if "m-hero.mp4" in media: HERO_VIDEO = "/m-hero.mp4"
    if "m-basket.mp4" in media: BASKET_VIDEO = "/m-basket.mp4"
    if "m-green.mp4" in media: GREEN_VIDEO = "/m-green.mp4"


def img(slot, alt, lazy=True, cls=""):
    return f'<img src="/{IMGFILE[slot]}" alt="{e(alt)}" width="1200" height="800"{" loading=lazy decoding=async" if lazy else ""}{f" class={cls}" if cls else ""}>'


# ---------------- logo, favicon, social image ----------------
MARK = '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4c12 2 20 12 17 24-2 8-9 14-17 16 2-8 0-14-6-18 5 0 9-3 10-8-6 1-10-3-11-9 3-3 6-4 7-5z" fill="#B88B5A"/><path d="M24 44C12 42 6 34 7 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>'


def logo(l): return f'<a class="logo" href="{P(l)}" aria-label="EDVert">{MARK}<span>EDVert</span></a>'


def make_brand():
    os.makedirs(OUT, exist_ok=True)
    fav = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="10" fill="#123D32"/><g transform="translate(6 6) scale(.75)">' + MARK.split(">", 1)[1].replace("currentColor", "#F7F5EF").replace("</svg>", "") + "</g></svg>"
    open(os.path.join(OUT, "favicon.svg"), "w").write(fav)
    try:
        from PIL import Image, ImageDraw, ImageFont
        def font(sz):
            for f in ("DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"):
                try: return ImageFont.truetype(f, sz)
                except Exception: pass
            return ImageFont.load_default()
        def icon(n):
            im = Image.new("RGB", (n, n), "#123D32"); d = ImageDraw.Draw(im)
            d.ellipse((n*.22, n*.18, n*.78, n*.74), fill="#B88B5A"); d.text((n*.5, n*.5), "E", fill="#F7F5EF", font=font(int(n*.5)), anchor="mm"); return im
        icon(64).save(os.path.join(OUT, "favicon.ico"), sizes=[(32, 32), (48, 48)])
        og = Image.new("RGB", (1200, 630), "#092C25")
        ph = os.path.join(OUT, "m-hero.jpg")
        if os.path.isfile(ph):
            im = Image.open(ph).convert("RGB"); im = im.resize((1200, round(im.height * 1200 / im.width))); top = max(0, (im.height - 630) // 3); im = im.crop((0, top, 1200, top + 630))
            og = Image.blend(im, Image.new("RGB", (1200, 630), "#092C25"), 0.62)
        d = ImageDraw.Draw(og)
        d.rectangle((0, 0, 14, 630), fill="#B88B5A"); d.text((80, 250), "EDVert", fill="#F7F5EF", font=font(130), anchor="lm")
        d.text((80, 380), S["tagline"]["en"], fill="#D9D0BE", font=font(40), anchor="lm"); d.text((80, 450), S["group"]["en"], fill="#A7B9A5", font=font(28), anchor="lm")
        og.save(os.path.join(OUT, "og-image.jpg"), quality=78)
    except Exception as ex:
        print("Note: PNG icons skipped (", ex, ")")


# ---------------- page shell ----------------
def head(l, path, title, desc):
    alts = "".join(f'<link rel="alternate" hreflang="{HL[x]}" href="{SITE_URL}{P(x, path)}">' for x in L) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{P("en", path)}">'
    ga = f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}")</script>' if GA_ID else ""
    gsc = f'<meta name="google-site-verification" content="{e(GSC_VERIFY)}">' if GSC_VERIFY else ""
    u = SITE_URL + P(l, path)
    return (f'<!doctype html><html lang="{HL[l]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{u}">{alts}<meta name="theme-color" content="#092C25">'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="EDVert"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{u}"><meta property="og:image" content="{SITE_URL}/og-image.jpg"><meta property="og:locale" content="{OG[l]}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE_URL}/og-image.jpg">'
            f'{gsc}{ga}<link rel="stylesheet" href="/style.css"><script>document.documentElement.classList.add("js")</script>')


def header(l, path):
    items = "".join(f'<li><a href="{P(l, p)}"{" aria-current=page" if path.startswith(p) else ""}>{e(tr(k, l))}</a></li>' for k, p in NAV)
    langs = "".join(f'<li><a href="{P(x, path)}" hreflang="{HL[x]}" lang="{HL[x]}"{" aria-current=true" if x == l else ""}>{NATIVE[x]}</a></li>' for x in L)
    return (f'<a class="skip" href="#main">{e(tr("skip", l))}</a><header class="hdr"><div class="wrap">{logo(l)}'
            f'<nav id="nav" aria-label="Main"><ul>{items}</ul></nav>'
            f'<details class="lang"><summary aria-label="{e(tr("lang", l))}">&#127760; {SHORT[l]}</summary><ul>{langs}</ul></details>'
            f'<a class="btn" href="{P(l, "contact/")}" data-modal>{e(tr("contact", l))}</a>'
            f'<button class="menu-btn" aria-expanded="false" aria-controls="nav">{e(tr("menu", l))}</button></div></header>')


def footer(l):
    divs = "".join(f'<li><a href="{P(l, "portfolio/") + "#" + d["slug"]}">{e(d["name"][l])}</a></li>' for d in DIVS)
    comp = "".join(f'<li><a href="{P(l, p)}">{e(tr(k, l))}</a></li>' for k, p in [("home", "")] + NAV + [("contact", "contact/")])
    soc = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in SOCIAL.items() if u)
    langs = "".join(f'<a href="{P(x, "")}" hreflang="{HL[x]}" lang="{HL[x]}"{" aria-current=true" if x == l else ""}>{NATIVE[x]}</a>' for x in L)
    cont = "".join((f'<li><a href="mailto:{e(v)}">{e(v)}</a></li>' if "@" in v else f"<li>{e(v)}</li>") for v in (CONTACT_EMAIL, PHONE, ADDRESS) if v)
    return (f'<footer class="ftr"><div class="fband">{img("hero", "")}<div class="wrap fb"><div><p class="fq">{e(tr("tagline", l))}</p><p class="fg">{e(tr("group", l))}</p></div>'
            f'<a class="btn" href="{P(l, "contact/")}" data-modal>{e(tr("cta_conv", l))}</a></div></div>'
            f'<div class="wrap fmain"><div class="g"><div>{logo(l)}<p class="fd">{e(tr("intro_p", l))}</p></div>'
            f'<div><h4>EDVert</h4><ul class="two">{comp}</ul></div><div><h4>{e(tr("portfolio", l))}</h4><ul>{divs}</ul></div>'
            f'<div><h4>{e(tr("contact", l))}</h4><ul>{cont}{soc}</ul></div></div>'
            f'<div class="bar"><span>&copy; EDVert. {e(tr("rights", l))}</span><span class="langs">{langs}</span>'
            f'<span><a href="{P(l, "legal/") + "#privacy"}">{e(tr("privacy", l))}</a> &nbsp; <a href="{P(l, "legal/") + "#terms"}">{e(tr("terms", l))}</a></span></div></div></footer>')


def enq_form(l, pid):
    t = lambda k: tr(k, l)
    opts = "".join(f"<option>{e(c)}</option>" for c in t("cats"))
    ac = {"name": "name", "company": "organization", "email": "email", "country": "country-name", "phone": "tel"}
    fld = lambda k, name, typ="text", req=True: f'<div><label for="f-{pid}-{name}">{e(t(k))}{" *" if req else ""}</label><input id="f-{pid}-{name}" name="{name}" type="{typ}"{" required" if req else ""} autocomplete="{ac[name]}"><div class="err" aria-live="polite"></div></div>'
    return (f'<form class="enq" novalidate data-req="{e(t("e_req"))}" data-email="{e(t("e_email"))}" data-ok="{e(t("e_ok"))}" data-fail="{e(t("e_fail"))}">'
            f'<div class="row2">{fld("f_name", "name")}{fld("f_company", "company")}</div><div class="row2">{fld("f_email", "email", "email")}{fld("f_country", "country")}</div>'
            f'<div class="row2">{fld("f_phone", "phone", "tel", False)}<div><label for="f-{pid}-category">{e(t("f_cat"))}</label><select id="f-{pid}-category" name="category">{opts}</select></div></div>'
            f'<div><label for="f-{pid}-message">{e(t("f_msg"))} *</label><textarea id="f-{pid}-message" name="message" required></textarea><div class="err" aria-live="polite"></div></div>'
            f'<div><div class="chk"><input id="f-{pid}-consent" name="consent" type="checkbox"><label for="f-{pid}-consent">{e(t("f_consent"))}</label></div><div class="err" aria-live="polite"></div></div>'
            f'<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn" type="submit">{e(t("f_send"))}</button><div class="status" role="status"></div></form>')


def modal(l):
    return (f'<dialog id="enquiry" aria-labelledby="mh"><button class="x" data-close aria-label="{e(tr("close", l))}">&times;</button>'
            f'<h2 id="mh">{e(tr("pop_h", l))}</h2><p>{e(tr("pop_p", l))}</p>{enq_form(l, "m")}</dialog>')


def page(l, path, title, desc, body, crumbs=(), home=False):
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "EDVert", "url": SITE_URL + "/", "logo": SITE_URL + "/favicon.svg",
           "slogan": S["tagline"]["en"], "description": S["intro_p"]["en"], "areaServed": ["SG", "MY"]}]
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + P(l, p)} for i, (n, p) in enumerate([(tr("home", l), "")] + list(crumbs))]})
    cfg = f'<script>window.EDV={{formEndpoint:"/api/contact",notify:"https://formsubmit.co/ajax/{NOTIFY_EMAIL}"}}</script>'
    fab = "" if path.startswith("contact") else f'<a class="btn fab" href="{P(l, "contact/")}" data-modal>{e(tr("contact", l))}</a>'
    out = (head(l, path, title, desc) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body{" data-home=1" if home else ""}>'
           + header(l, path) + f'<main id="main">{body}</main>' + footer(l) + fab + modal(l) + cfg + '<script src="/main.js" defer></script></body></html>')
    open(os.path.join(OUT, P(l, path).lstrip("/") + ".html"), "w", encoding="utf-8").write(out)
    SITEMAP.append(path)


def phero(l, slot, title, lead, crumbs):
    vsrc = GREEN_VIDEO if slot in ("ph-sus", "ph-about") else HERO_VIDEO
    vid = (f'<video class="vbg" autoplay muted loop playsinline preload="metadata" poster="/{IMGFILE[slot]}" aria-hidden="true"><source src="{vsrc}" type="video/mp4"></video>' if vsrc and slot in ("ph-portfolio", "ph-sus", "ph-innov", "ph-about") else img(slot, "", lazy=False))
    c = "".join(f'<li>{"<a href=" + P(l, p) + ">" + e(n) + "</a>" if p is not None else e(n)}</li>' for n, p in [(tr("home", l), "")] + list(crumbs))
    return (f'<header class="phero">{vid}<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><ol>{c}</ol></nav>'
            f'<h1>{e(title)}</h1><p class="lead">{e(lead)}</p></div></header>')


def cta(l, slot="ph-contact"):
    return (f'<section class="sand ctas"><div class="wrap split cta"><div><h2>{e(tr("partner_h", l))}</h2><p>{e(tr("partner_p", l))}</p>'
            f'<div class="btns"><a class="btn" href="{P(l, "contact/")}" data-modal style="background:var(--g);border-color:var(--g);color:var(--iv)">{e(tr("cta_conv", l))}</a>'
            f'<button class="btn ghost" data-modal style="color:var(--g)">{e(tr("pop_cta", l))}</button></div></div>'
            f'<div class="media" data-reveal>{img(slot, e(tr("partner_h", l)))}</div></div></section>')


def split(l, slot, h, ps, rev=False, extra="", cls="", alt="", video=None, inset=None):
    inner = (f'<video autoplay muted loop playsinline preload="metadata" poster="/{IMGFILE[slot]}" aria-label="{e(alt or h)}"><source src="{video}" type="video/mp4"></video>' if video else img(slot, alt or h))
    ins = f'<div class="inset" data-reveal>{img(inset, "")}</div>' if inset else ""
    return (f'<section class="{cls}"><div class="wrap split {"rev mr" if rev else "ml"}"><div class="mwrap"><div class="media{" tall" if video else ""}" data-reveal>{inner}</div>{ins}</div>'
            f'<div><h2>{e(h)}</h2>{"".join(f"<p>{e(p)}</p>" for p in ps)}{extra}</div></div></section>')


def plist(items): return '<ul class="pts">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"
def title(l, name): return f"{name} | EDVert"


SITEMAP = []


ICONS = {
 "waves": '<path d="M2 6c.6.5 1.2 1 2.5 1C7 7 7 5 9.5 5c2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M2 12c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M2 18c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/>',
 "net": '<circle cx="10" cy="10" r="7"/><path d="M3 10h14M10 3v14M5 5l10 10M15 5L5 15"/><path d="M15 15l6 6"/>',
 "factory": '<path d="M2 20a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8l-7 5V8l-7 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M17 18h1M12 18h1M7 18h1"/>',
 "flask": '<path d="M10 2v7.5a2 2 0 0 1-.2.9L4.7 20.5a1 1 0 0 0 .9 1.5h12.8a1 1 0 0 0 .9-1.5l-5.1-10.1a2 2 0 0 1-.2-.9V2"/><path d="M8.5 2h7M7 16h10"/>',
 "tag": '<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4z"/><circle cx="7.5" cy="7.5" r="1" fill="currentColor"/>',
 "truck": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.7a1 1 0 0 0-.2-.6l-3.5-4.4A1 1 0 0 0 17.5 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9"/><path d="M16 3.1a4 4 0 0 1 0 7.8"/>',
 "layers": '<path d="M12.8 2.2a2 2 0 0 0-1.6 0L2.6 6.1a1 1 0 0 0 0 1.8l8.6 3.9a2 2 0 0 0 1.6 0l8.6-3.9a1 1 0 0 0 0-1.8Z"/><path d="m22 17.7-9.2 4.1a2 2 0 0 1-1.6 0L2 17.7"/><path d="m22 12.7-9.2 4.1a2 2 0 0 1-1.6 0L2 12.7"/>',
 "package": '<path d="M11 21.7a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.7l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.7z"/><path d="M12 22V12"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="m7.5 4.3 9 5.2"/>',
 "trend": '<path d="M16 7h6v6"/><path d="m22 7-8.5 8.5-5-5L2 17"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 "link": '<circle cx="8.5" cy="12" r="6"/><circle cx="15.5" cy="12" r="6"/>',
}
CHAIN_ICONS = ["waves", "net", "factory", "flask", "tag", "truck", "users"]
INNOV_ICONS = ["layers", "package", "factory", "tag", "trend", "globe", "link"]


def icon(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'


def chain_html(l, names, descs, icons, cls=""):
    li = "".join(f'<li><button type="button" class="st" data-t="{e(nm)}" data-d="{e(ds)}" aria-pressed="false"><span class="ic">{icon(ic)}</span><span class="nm">{e(nm)}</span></button></li>' for nm, ds, ic in zip(names, descs, icons))
    return f'<div class="chainx" data-chain><ol class="chain {cls}" data-reveal>{li}</ol><div class="cd" aria-live="polite"><span class="ic"></span><div><h3></h3><p></p></div></div></div>'


def roadmap(l):
    sl = ["r1", "r2", "r3", "r4"]
    c = "".join(f'<li class="rm-i" data-reveal><span class="rm-dot"></span><div class="rm-c"><div class="rm-m">{img(sl[i], tr("road_h4", l)[i])}<span class="rm-y">{e(tr("road_t", l)[i])}</span><span class="rm-n">0{i + 1}</span></div>'
                f'<div class="rm-t"><h3>{e(tr("road_h4", l)[i])}</h3><p>{e(tr("road_p4", l)[i])}</p></div></div></li>' for i in range(4))
    return f'<section class="rmsec"><div class="wrap"><h2>{e(tr("road_h", l))}</h2><p class="note">{e(tr("road_note", l))}</p><ol class="rm">{c}</ol></div></section>'


def ents(l):
    names = ["Penggarang Farms Sdn Bhd", "Repromax Sdn Bhd", "EDVert Pte Ltd"]
    c = "".join(f'<div><span class="tag" style="margin:0">{e(tr("ent_r", l)[i])}</span><h3>{names[i]}</h3><p>{e(tr("ent_p", l)[i])}</p></div>' for i in range(3))
    return f'<section class="dark"><div class="wrap"><h2>{e(tr("ent_h", l))}</h2><div class="ents">{c}</div></div></section>'


def build_lang(l):
    t = lambda k: tr(k, l)
    # ---- home ----
    eco_rows = "".join(f'<a class="eco-row" href="{P(l, "portfolio/") + "#" + d["slug"]}"><h3>{e(d["name"][l])}</h3><p>{e(d["desc"][l])}</p>'
                       f'<span class="go">{e(t("explore_div"))} &rarr;</span><div class="m">{img(f"div{i+1}", d["name"][l])}</div></a>' for i, d in enumerate(DIVS))
    stage = "".join(img(f"div{i+1}", d["name"][l]) for i, d in enumerate(DIVS))
    chain = "".join(f'<li style="--i:{i}">{e(s)}</li>' for i, s in enumerate(t("chain")))
    mk = "".join(f"<li>{e(m)}</li>" for m in t("mk"))
    vid = f'<video class="vbg" autoplay muted loop playsinline preload="auto" poster="/{IMGFILE["hero"]}" aria-hidden="true"><source src="{HERO_VIDEO}" type="video/mp4"></video>' if HERO_VIDEO else ""
    gal = "".join(img(s, t("farm_h")) for s in ("div1", "inset1", "about", "div3", "growth", "phil", "heritage"))
    chainvid = f'<video class="vbg" autoplay muted loop playsinline preload="none" poster="/{IMGFILE["hero"]}" aria-hidden="true"><source src="{HERO_VIDEO}" type="video/mp4"></video>' if HERO_VIDEO else ""
    body = (f'<section class="hero" aria-labelledby="h1">{img("hero", t("hero_h"), lazy=False, cls="hero-bg")}{vid}<div class="wrap"><p class="eyebrow">{e(t("eyebrow"))}</p><h1 id="h1"><span><i>{e(t("hero_h"))}</i></span></h1>'
            f'<p>{e(t("hero_p"))}</p><div class="btns"><a class="btn" href="{P(l, "portfolio/")}">{e(t("cta_explore"))}</a><a class="btn ghost" href="{P(l, "contact/")}" data-modal>{e(t("cta_partner"))}</a></div></div>'
            f'<a class="scroll" href="#intro"><span>{e(t("scroll"))}</span><b></b></a></section>'
            f'<section id="intro" class="intro"><div class="wrap split"><div><h2 class="h2s">{e(t("intro_h"))}</h2><p class="lead">{e(t("intro_p"))}</p><div class="btns"><a class="link" href="{P(l, "about/")}">{e(t("cta_discover"))} &rarr;</a></div></div>'
            f'<div class="mwrap"><div class="media" data-reveal>{img("intro", t("intro_h"))}</div><div class="inset" data-reveal>{img("inset1", "")}</div></div></div></section>'
            + "<!--LATEST--><!--/LATEST-->" + (f'<section class="sand heritage"><div class="wrap split"><div><h2>{e(t("heritage_h"))}</h2><p class="lead">{e(t("heritage_p"))}</p><div class="btns"><a class="link" href="{P(l, "about/")}">{e(t("story_h"))} &rarr;</a></div></div>'
              f'<div class="mosaic"><div class="media" data-reveal>{img("inset1", t("heritage_h"))}</div><div class="media" data-reveal>{img("heritage", t("heritage_h"))}</div><div class="media" data-reveal>{img("div3", t("heritage_h"))}</div></div></div></section>') +
            f'<section class="dark"><div class="wrap"><h2>{e(t("eco_h"))}</h2><div class="eco"><div class="eco-list">{eco_rows}</div><div class="eco-stage" aria-hidden="true">{stage}</div></div></div></section>'
            f'<section class="gal"><div class="wrap"><h2>{e(t("gallery_h"))}</h2><p class="lead">{e(t("farm_p"))}</p></div><div class="strip" tabindex="0" role="region" aria-label="{e(t("gallery_h"))}">{gal}</div></section>'
            f'<section class="vsec dark">{chainvid}<div class="wrap"><h2>{e(t("chain_h"))}</h2><p class="lead">{e(t("chain_p"))}</p>{chain_html(l, t("chain"), t("chain_d"), CHAIN_ICONS, "light")}</div></section>'
            f'<section class="green phil"><div class="wrap split"><div><h2 class="big">{e(t("phil_h"))}</h2><p>{e(t("phil_p"))}</p></div><div class="mwrap"><div class="media" data-reveal>{img("phil", t("phil_h"))}</div><div class="inset" data-reveal>{img("inset2", "")}</div></div></div></section>'
            f'<section><div class="wrap cols"><div><h2>{e(t("markets_h"))}</h2><p class="lead">{e(t("markets_p"))}</p><div class="btns"><a class="link" href="{P(l, "markets/")}">{e(t("mk_page_h"))} &rarr;</a></div></div><ul class="rows">{mk}</ul></div></section>'
            + split(l, "growth", t("growth_h"), [t("growth_p")], rev=False, cls="sand grow", extra=f'<div class="btns"><a class="link" href="{P(l, "innovation/")}">{e(t("cta_vision"))} &rarr;</a></div>') + cta(l))
    page(l, "", f'EDVert | {t("group")}', t("intro_p"), body, home=True)

    # ---- about ----
    vm = (f'<section class="green"><div class="wrap cols even"><div><h2>{e(t("vision_h"))}</h2><p>{e(t("vision_p"))}</p></div><div><h2>{e(t("mission_h"))}</h2><p>{e(t("mission_p"))}</p></div></div></section>')
    body = (phero(l, "ph-about", t("about_h"), t("tagline"), [(t("about_h"), None)]) + split(l, "about", t("who_h"), [t("intro_p"), t("hero_p")], inset="inset2") + split(l, "ph-about", t("story_h"), [t("story_p"), t("story2_p")], rev=True, cls="sand") + ents(l)
            + vm + split(l, "phil", t("phil_h"), [t("phil_p")]) + f'<section class="sand"><div class="wrap cols"><div><h2>{e(t("approach_h"))}</h2></div><p class="lead" style="margin-top:0">{e(t("approach_p"))}</p></div></section>'
            + split(l, "growth", t("growth_h"), [t("growth_p")], rev=True) + f'<section class="dark"><div class="wrap cols"><h2>{e(t("leader_h"))}</h2><p class="lead" style="margin-top:0">{e(t("leader_p"))}</p></div></section>' + cta(l))
    page(l, "about/", title(l, t("about_h")), t("intro_p"), body, [(t("about_h"), "about/")])

    # ---- portfolio (all six divisions on one page) ----
    farm = split(l, "farm", t("farm_h"), [t("farm_p")], rev=False, cls="sand", extra=f'<h3 style="margin-top:2rem">{e(t("species_h"))}</h3><ul class="pts"><li><b>{e(t("tiger_h"))}.</b> {e(t("tiger_p"))}</li><li><b>{e(t("vann_h"))}.</b> {e(t("vann_p"))}</li></ul>')
    secs = ""
    for i, d in enumerate(DIVS):
        note = f'<p class="note">{e(t("concept_note"))}</p>' if d["slug"] == "consumer-brands-retail" else ""
        if "plan" in d: note += f'<p class="note"><b>{e(t("plan"))}:</b> {e(d["plan"][l])}</p>'
        secs += split(l, f"div{i+1}", d["name"][l], [d["desc"][l]], rev=i % 2 == 1, cls="sand" if i % 2 else "", extra=plist(d["items"][l]) + note, video=BASKET_VIDEO if i == 1 else None).replace('<section class="', f'<section id="{d["slug"]}" class="', 1)
        if i == 0: secs += farm
    body = phero(l, "ph-portfolio", t("port_h"), t("group"), [(t("portfolio"), None)]) + secs + cta(l)
    page(l, "portfolio/", title(l, t("port_h")), f'{t("group")}. {t("eco_h")}.', body, [(t("portfolio"), "portfolio/")])

    # ---- markets ----
    acc = "".join(f'<li class="ac"><button type="button" class="ac-h" aria-expanded="false" aria-controls="ac{i}"><span>{e(nm)}</span><i aria-hidden="true"></i></button><div class="ac-p" id="ac{i}" role="region"><div><p>{e(ds)}</p><a class="link" href="{P(l, "contact/")}" data-modal>{e(t("cta_conv"))} &rarr;</a></div></div></li>'
                  for i, (nm, ds) in enumerate(zip(t("mk"), t("mk_d"))))
    body = (phero(l, "ph-markets", t("mk_page_h"), t("markets_h"), [(t("markets"), None)]) + f'<section><div class="wrap cols"><div><h2>{e(t("markets_h"))}</h2><p class="lead">{e(t("markets_p"))}</p></div><ul class="acl">{acc}</ul></div></section>' + cta(l))
    page(l, "markets/", title(l, t("mk_page_h")), t("markets_p"), body, [(t("markets"), "markets/")])

    # ---- sustainability ----
    sli = "".join(f'<li class="sl-i"><button type="button" class="sl-b" data-i="{i}" aria-expanded="false"><span>{e(s)}</span><i aria-hidden="true"></i></button><div class="sl-p"><div><p>{e(d)}</p><div class="m">{img(f"s{i + 1}", s)}</div></div></div></li>'
                   for i, (s, d) in enumerate(zip(t("sus_items"), t("sus_d"))))
    sst = "".join(img(f"s{i + 1}", s) for i, s in enumerate(t("sus_items")))
    body = (phero(l, "ph-sus", t("sus_h"), t("sus_p"), [(t("sustain"), None)]) + f'<section><div class="wrap"><h2>{e(t("sus_h"))}</h2><div class="sl"><ul class="sl-list">{sli}</ul><div class="sl-stage" aria-hidden="true">{sst}</div></div></div></section>' + cta(l))
    page(l, "sustainability/", title(l, t("sus_h")), t("sus_p"), body, [(t("sustain"), "sustainability/")])

    # ---- innovation ----
    body = (phero(l, "ph-innov", t("innov_h"), t("growth_p"), [(t("innov"), None)]) + f'<section><div class="wrap"><h2>{e(t("chain_h"))}</h2><p class="lead">{e(t("chain_p"))}</p>{chain_html(l, t("chain"), t("chain_d"), CHAIN_ICONS)}</div></section>'
            + f'<section class="green"><div class="wrap"><h2>{e(t("innov_h"))}</h2>{chain_html(l, t("innov_items"), t("innov_d"), INNOV_ICONS, "light")}</div></section>' + roadmap(l) + cta(l))
    page(l, "innovation/", title(l, t("innov_h")), t("growth_p"), body, [(t("innov"), "innovation/")])

    # ---- news ----
    cards = "".join(f'<article class="post"><div class="media">{img(f"news{i+1}", n["title"][l])}</div><span class="tag" style="margin:1rem 0 0">{e(t("sample"))}</span><h3>{e(n["title"][l])}</h3><p>{e(n["ex"][l])}</p></article>' for i, n in enumerate(NEWS))
    body = phero(l, "ph-news", t("news_h"), t("news_p"), [(t("news"), None)]) + f'<section><div class="wrap"><!--POSTS--><div class="grid3">{cards}</div><p class="note">{e(t("sample_note"))}</p><!--/POSTS--></div></section>' + cta(l)
    page(l, "news/", title(l, t("news_h")), t("news_p"), body, [(t("news"), "news/")])

    # ---- contact ----
    form = enq_form(l, "c")
    rows = [(t("c_email"), CONTACT_EMAIL), (t("c_tel"), PHONE), (t("c_addr"), ADDRESS)]
    info = '<dl class="info">' + "".join((f'<dt>{e(k)}</dt><dd><a href="mailto:{e(v)}">{e(v)}</a></dd>' if "@" in v else f"<dt>{e(k)}</dt><dd>{e(v)}</dd>") for k, v in rows if v) + "</dl>" if any(v for _, v in rows) else f'<p>{e(t("partner_p"))}</p>'
    body = phero(l, "ph-contact", t("contact_h"), t("partner_p"), [(t("contact"), None)]) + f'<section><div class="wrap cols"><div><h2>{e(t("contact"))}</h2>{info}</div>{form}</div></section>'
    page(l, "contact/", title(l, t("contact")), t("partner_p"), body, [(t("contact"), "contact/")])

    # ---- legal (privacy + terms on one page) ----
    secs = "".join(f'<section id="{k}"><div class="wrap prose"><h2>{e(t(k))}</h2><p>{e(t("legal_ph"))}</p></div></section>' for k in ("privacy", "terms"))
    page(l, "legal/", title(l, f'{t("privacy")} & {t("terms")}'), t("tagline"), phero(l, "ph-legal", f'{t("privacy")} & {t("terms")}', t("tagline"), [(t("privacy"), None)]) + secs, [(t("privacy"), "legal/")])


def finish():
    paths = sorted(set(SITEMAP), key=lambda p: (p != "", p))
    urls = ""
    for p in paths:
        for l in L:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HL[x]}" href="{SITE_URL}{P(x, p)}"/>' for x in L) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{P("en", p)}"/>'
            urls += f"<url><loc>{SITE_URL}{P(l, p)}</loc>{alts}</url>"
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + "</urlset>")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /admin\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>EDVert</title><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="canonical" href="{SITE_URL}/en">'
        f'<meta name="description" content="{e(S["intro_p"]["en"])}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta http-equiv="refresh" content="0;url=/en">'
        '<script>var m={id:"id",zh:"zh",es:"es"},c=(navigator.language||"en").slice(0,2);location.replace("/"+(m[c]||"en"))</script></head><body><a href="/en">EDVert</a></body></html>')
    open(os.path.join(OUT, "style.css"), "w", encoding="utf-8").write(CSS); open(os.path.join(OUT, "main.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>404 | EDVert</title></head><body style="font-family:system-ui;padding:4rem"><h1>404</h1><p><a href="/en">EDVert</a></p></body></html>')


TYPES = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".svg": "image/svg+xml", ".xml": "application/xml", ".txt": "text/plain; charset=utf-8", ".png": "image/png", ".ico": "image/x-icon", ".jpg": "image/jpeg", ".mp4": "video/mp4"}


ASSET_LABELS = {"m-hero.jpg": "Main banner photo (home hero poster, Businesses page header)", "m-man.jpg": "Home: introduction photo", "m-clear.jpg": "Home: family heritage photo", "m-reflect.jpg": "Markets page header, growth section",
    "m-net.jpg": "Value-added products photo", "m-sticks.jpg": "About page photo, strategic ventures", "m-aerators.jpg": "Aquaculture & Innovation photo", "m-water.jpg": "Sustainability & ingredients photo",
    "m-walk.jpg": "Philosophy section & news header", "m-basket.jpg": "Fresh seafood photo (basket of prawns)", "m-harvest.jpg": "Harvest photo (farm, markets, news)", "m-hero.mp4": "Home hero video (also Businesses & Innovation headers)",
    "m-basket.mp4": "Fresh & Frozen section video", "m-green.mp4": "Sustainability & About header video", "og-image.jpg": "Link preview image (when your site is shared online)"}
WORKER_JS = r'''// EDVert website + admin dashboard. Generated by build.py. Contains every page, style, image and the admin app. Do not edit by hand.
const FILES = __FILES__;
const TOKEN = __TOKEN__;
const EDIT = __EDIT__;
const I18N = __I18N__;
const ASSETS = __ASSETS__;
const ADMIN_HASH = __ADMINHASH__;
const ADMIN_HTML = __ADMINHTML__;
const LANGS = ["en", "id", "zh", "es"];
const SEC = {"X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin", "X-Frame-Options": "SAMEORIGIN"};
const enc = new TextEncoder();
const esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#x27;");
const JR = (o, status, extra) => new Response(JSON.stringify(o), {status: status || 200, headers: Object.assign({"Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store"}, SEC, extra || {})});
const pick = (o, l) => (o && (o[l] || o.en)) || "";

// ---------- binary helpers ----------
const DEC = {};
function decode(b64) { const s = atob(b64), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; }
function bytes(p, f) { if (!DEC[p]) DEC[p] = decode(f[1]); return DEC[p]; }
function rangeOf(request, size) {
  const m = /bytes=(\d*)-(\d*)/.exec(request.headers.get("Range") || "");
  if (!m || (!m[1] && !m[2])) return null;
  let a, z = size - 1;
  if (m[1] === "") a = Math.max(0, size - Number(m[2])); else { a = Number(m[1]); if (m[2]) z = Math.min(Number(m[2]), z); }
  return [a, z];
}
function binary(p, f, request) {
  const u = bytes(p, f), h = Object.assign({"Content-Type": f[0], "Cache-Control": "public, max-age=604800", "Accept-Ranges": "bytes"}, SEC);
  const r = rangeOf(request, u.length);
  if (r && r[0] <= r[1] && r[0] < u.length) { h["Content-Range"] = "bytes " + r[0] + "-" + r[1] + "/" + u.length; return new Response(u.slice(r[0], r[1] + 1), {status: 206, headers: h}); }
  return new Response(request.method === "HEAD" ? null : u, {headers: h});
}

// ---------- database ----------
let READY = false;
const SCHEMA = [
  "CREATE TABLE IF NOT EXISTS settings (k TEXT PRIMARY KEY, v TEXT)",
  "CREATE TABLE IF NOT EXISTS texts (k TEXT, lang TEXT, v TEXT, PRIMARY KEY (k, lang))",
  "CREATE TABLE IF NOT EXISTS swaps (path TEXT PRIMARY KEY, media_id INTEGER)",
  "CREATE TABLE IF NOT EXISTS media (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, mime TEXT, size INTEGER, nchunks INTEGER, ready INTEGER DEFAULT 0, created TEXT)",
  "CREATE TABLE IF NOT EXISTS chunks (media_id INTEGER, idx INTEGER, data TEXT, PRIMARY KEY (media_id, idx))",
  "CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY AUTOINCREMENT, type TEXT, slug TEXT UNIQUE, date TEXT, location TEXT, image INTEGER, video_url TEXT, title TEXT, excerpt TEXT, body TEXT, published INTEGER DEFAULT 1, pinned INTEGER DEFAULT 0, created TEXT)",
  "CREATE TABLE IF NOT EXISTS enquiries (id INTEGER PRIMARY KEY AUTOINCREMENT, time TEXT, name TEXT, company TEXT, email TEXT, country TEXT, phone TEXT, category TEXT, message TEXT, lang TEXT, is_read INTEGER DEFAULT 0)"
];
async function getDB(env) {
  if (!env || !env.DB) return null;
  if (!READY) { await env.DB.batch(SCHEMA.map(s => env.DB.prepare(s))); READY = true; }
  return env.DB;
}
let SC = null, SCT = 0;
async function site(env) {
  const db = await getDB(env); if (!db) return null;
  if (SC && Date.now() - SCT < 8000) return SC;
  const r = await db.batch([
    db.prepare("SELECT k, lang, v FROM texts"), db.prepare("SELECT path, media_id FROM swaps"),
    db.prepare("SELECT id, type, slug, date, location, image, video_url, title, excerpt, body FROM posts WHERE published = 1 ORDER BY pinned DESC, date DESC, id DESC LIMIT 60")]);
  const js = s => { try { return JSON.parse(s || "{}"); } catch (e) { return {}; } };
  SC = {texts: r[0].results, swaps: r[1].results, posts: r[2].results.map(p => Object.assign(p, {title: js(p.title), excerpt: js(p.excerpt), body: js(p.body)}))};
  SCT = Date.now(); return SC;
}
const bust = () => { SCT = 0; };

// ---------- public pages ----------
function fmt(d, l) { try { return new Date(d + "T00:00:00").toLocaleDateString(l === "zh" ? "zh-CN" : l, {year: "numeric", month: "long", day: "numeric"}); } catch (e) { return d || ""; } }
function cardHtml(p, l) {
  const T = I18N[l], img = p.image ? "/media/" + p.image : "/m-harvest.jpg";
  return '<article class="post"><a href="/' + l + "-news-" + p.slug + '"><div class="media"><img src="' + img + '" alt="' + esc(pick(p.title, l)) + '" width="1200" height="800" loading="lazy" decoding="async"></div>' +
    '<span class="tag" style="margin:1rem 0 0">' + esc(T[p.type] || "") + " · " + esc(fmt(p.date, l)) + "</span><h3>" + esc(pick(p.title, l)) + "</h3><p>" + esc(pick(p.excerpt, l)) + "</p></a></article>";
}
function between(h, tag, inner) {
  const a = h.indexOf("<!--" + tag + "-->"), end = "<!--/" + tag + "-->", b = h.indexOf(end);
  return a < 0 || b < 0 ? h : h.slice(0, a) + inner + h.slice(b + end.length);
}
async function renderHtml(p, f, origin, env) {
  let h = f[1].split(TOKEN).join(origin);
  const l = p.slice(1, 3), S = await site(env).catch(() => null);
  if (S) {
    if (S.posts.length) {
      h = between(h, "POSTS", '<div class="grid3">' + S.posts.map(x => cardHtml(x, l)).join("") + "</div>");
      h = between(h, "LATEST", '<section><div class="wrap"><h2>' + esc(I18N[l].latest) + '</h2><div class="grid3" style="margin-top:2rem">' + S.posts.slice(0, 3).map(x => cardHtml(x, l)).join("") +
        '</div><p style="margin-top:2rem"><a class="link" href="/' + l + '-news">' + esc(I18N[l].all) + " &rarr;</a></p></div></section>");
    }
    for (const o of S.texts) { const d = EDIT[o.k]; if (d && d[l] && o.lang === l) h = h.split(esc(d[l])).join(esc(o.v)); }
    for (const s of S.swaps) h = h.split(s.path).join("/media/" + s.media_id);
  }
  return h;
}
async function article(request, env, l, slug, origin) {
  const S = await site(env).catch(() => null), post = S && S.posts.find(x => x.slug === slug), base = FILES["/" + l + "-news"];
  if (!post) return notFound();
  const T = I18N[l], title = pick(post.title, l), ex = pick(post.excerpt, l);
  const img = post.image ? "/media/" + post.image : "/m-harvest.jpg";
  const paras = pick(post.body, l).split(/\n\s*\n/).map(x => x.trim()).filter(Boolean).map(x => "<p>" + esc(x).replace(/\n/g, "<br>") + "</p>").join("");
  let yt = ""; const ym = /(?:youtu\.be\/|v=|embed\/)([\w-]{11})/.exec(post.video_url || "");
  if (ym) yt = '<div class="media" style="margin:1.5rem 0"><iframe src="https://www.youtube-nocookie.com/embed/' + ym[1] + '" title="' + esc(title) + '" style="width:100%;height:100%;border:0" allowfullscreen loading="lazy"></iframe></div>';
  const meta = esc(T[post.type] || "") + " · " + esc(fmt(post.date, l)) + (post.location ? " · " + esc(post.location) : "");
  const main = '<header class="phero"><img src="' + img + '" alt="" width="1200" height="800"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/' + l + '">' + esc(I18N[l].home) + '</a></li><li><a href="/' + l + '-news">' + esc(I18N[l].newsh) + "</a></li><li>" + esc(title) + "</li></ol></nav><h1>" + esc(title) + '</h1><p class="lead">' + esc(ex) + "</p></div></header>" +
    '<section><div class="wrap prose"><span class="tag" style="margin:0">' + meta + "</span>" + yt + paras + '<div class="btns"><a class="link" href="/' + l + '-news">&larr; ' + esc(I18N[l].newsh) + "</a></div></div></section>";
  let h = await renderHtml("/" + l + "-news", base, origin, env);
  h = h.replace(/<main id="main">[\s\S]*<\/main>/, () => '<main id="main">' + main + "</main>");
  h = h.replace(/<title>[^<]*<\/title>/, () => "<title>" + esc(title) + " | EDVert</title>")
    .replace(/(<meta name="description" content=")[^"]*/, (m, a) => a + esc(ex)).replace(/(<meta property="og:title" content=")[^"]*/, (m, a) => a + esc(title))
    .replace(/(<meta property="og:description" content=")[^"]*/, (m, a) => a + esc(ex)).replace(/(<meta name="twitter:title" content=")[^"]*/, (m, a) => a + esc(title))
    .replace(/(<meta name="twitter:description" content=")[^"]*/, (m, a) => a + esc(ex))
    .replace(/="(https?:\/\/[^"]*\/(?:en|id|zh|es)-news)"/g, (m, u) => '="' + u + "-" + slug + '"');
  if (post.image) h = h.replace(/(<meta property="og:image" content=")[^"]*/, (m, a) => a + origin + "/media/" + post.image);
  return new Response(request.method === "HEAD" ? null : h, {headers: Object.assign({"Content-Type": "text/html; charset=utf-8", "Cache-Control": "public, max-age=30"}, SEC)});
}
async function sitemap(request, env, origin) {
  let x = FILES["/sitemap.xml"][1].split(TOKEN).join(origin); const S = await site(env).catch(() => null);
  if (S && S.posts.length) x = x.replace("</urlset>", S.posts.map(p => LANGS.map(l => "<url><loc>" + origin + "/" + l + "-news-" + p.slug + "</loc></url>").join("")).join("") + "</urlset>");
  return new Response(x, {headers: Object.assign({"Content-Type": "application/xml", "Cache-Control": "public, max-age=300"}, SEC)});
}
function notFound() { return new Response(FILES["/404"][1], {status: 404, headers: Object.assign({"Content-Type": "text/html; charset=utf-8"}, SEC)}); }

// ---------- uploaded media ----------
const CH = 524288;
async function media(request, env, idStr) {
  const db = await getDB(env); if (!db) return notFound();
  const id = Number(idStr), m = await db.prepare("SELECT mime, size, nchunks FROM media WHERE id = ? AND ready = 1").bind(id).first();
  if (!m) return notFound();
  const h = Object.assign({"Content-Type": m.mime, "Cache-Control": "public, max-age=31536000, immutable", "Accept-Ranges": "bytes"}, SEC);
  const chunk = async i => { const r = await db.prepare("SELECT data FROM chunks WHERE media_id = ? AND idx = ?").bind(id, i).first(); return r ? decode(r.data) : new Uint8Array(0); };
  const rg = rangeOf(request, m.size);
  if (!rg && m.mime.indexOf("image/") === 0) {
    const parts = []; for (let i = 0; i < m.nchunks; i++) parts.push(await chunk(i));
    return new Response(request.method === "HEAD" ? null : new Blob(parts), {headers: h});
  }
  let a = rg ? rg[0] : 0, z = rg ? rg[1] : m.size - 1;
  if (a > z || a >= m.size) return new Response(null, {status: 416, headers: Object.assign({"Content-Range": "bytes */" + m.size}, SEC)});
  const i = Math.floor(a / CH); z = Math.min(z, (i + 1) * CH - 1);
  const u = (await chunk(i)).slice(a - i * CH, z - i * CH + 1);
  if (!rg && m.nchunks === 1) return new Response(request.method === "HEAD" ? null : u, {headers: h});
  h["Content-Range"] = "bytes " + a + "-" + z + "/" + m.size;
  return new Response(request.method === "HEAD" ? null : u, {status: 206, headers: h});
}

// ---------- enquiries ----------
async function enquiry(request, env) {
  try {
    const d = await request.json();
    if (!d.name || !d.email || !d.message || String(d.message).length > 5000 || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email)) return JR({ok: false}, 400);
    const c = x => String(x || "").slice(0, 600);
    console.log("ENQUIRY " + JSON.stringify({name: d.name, email: d.email, category: d.category}));
    const db = await getDB(env);
    if (db) await db.prepare("INSERT INTO enquiries (time, name, company, email, country, phone, category, message, lang) VALUES (?,?,?,?,?,?,?,?,?)")
      .bind(new Date().toISOString(), c(d.name), c(d.company), c(d.email), c(d.country), c(d.phone), c(d.category), String(d.message), c(d.language)).run();
    return JR({ok: true});
  } catch (e) { return JR({ok: false}, 400); }
}

// ---------- admin ----------
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("");
const sha = async s => hex(await crypto.subtle.digest("SHA-256", enc.encode(s)));
async function hmac(key, msg) { const k = await crypto.subtle.importKey("raw", enc.encode(key), {name: "HMAC", hash: "SHA-256"}, false, ["sign"]); return hex(await crypto.subtle.sign("HMAC", k, enc.encode(msg))); }
async function adminHash(db) { const r = await db.prepare("SELECT v FROM settings WHERE k = 'admin_hash'").first(); return (r && r.v) || ADMIN_HASH; }
async function authed(request, db) {
  const m = /edv_s=(\d+)\.([a-f0-9]+)/.exec(request.headers.get("Cookie") || "");
  return !!m && Number(m[1]) > Date.now() && (await hmac(await adminHash(db), m[1])) === m[2];
}
let FAILS = 0, LOCK = 0;
const slugify = s => String(s || "post").toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60) || "post";
async function adminApi(request, env, path) {
  const db = await getDB(env), url = new URL(request.url), method = request.method;
  if (!db) return JR({error: "nodb"}, 503);
  if (method !== "GET") { const o = request.headers.get("Origin"); if (o && o !== url.origin) return JR({error: "origin"}, 403); }
  if (path === "login" && method === "POST") {
    if (Date.now() < LOCK) return JR({error: "locked"}, 429);
    const b = await request.json().catch(() => ({})), ok = (await sha(String(b.password || "") + "|edv")) === (await adminHash(db));
    if (!ok) { FAILS++; if (FAILS >= 8) { LOCK = Date.now() + 600000; FAILS = 0; } await new Promise(r => setTimeout(r, 600)); return JR({error: "bad"}, 401); }
    FAILS = 0; const exp = String(Date.now() + 7 * 864e5), sig = await hmac(await adminHash(db), exp);
    return JR({ok: true}, 200, {"Set-Cookie": "edv_s=" + exp + "." + sig + "; Path=/; Max-Age=604800; HttpOnly; Secure; SameSite=Strict"});
  }
  if (path === "logout") return JR({ok: true}, 200, {"Set-Cookie": "edv_s=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict"});
  if (!(await authed(request, db))) return JR({error: "auth"}, 401);
  const body = (method === "POST" || method === "PUT") ? (path.indexOf("/chunk/") > 0 ? await request.text() : await request.json().catch(() => ({}))) : {};
  let m;
  if (path === "me") return JR({ok: true});
  if (path === "stats") {
    const one = async q => (await db.prepare(q).first()).n;
    return JR({posts: await one("SELECT COUNT(*) n FROM posts"), live: await one("SELECT COUNT(*) n FROM posts WHERE published=1"), unread: await one("SELECT COUNT(*) n FROM enquiries WHERE is_read=0"), enquiries: await one("SELECT COUNT(*) n FROM enquiries"),
      media: await one("SELECT COUNT(*) n FROM media WHERE ready=1"), texts: await one("SELECT COUNT(*) n FROM texts"), swaps: await one("SELECT COUNT(*) n FROM swaps"),
      recent: (await db.prepare("SELECT id, time, name, company, category, is_read FROM enquiries ORDER BY id DESC LIMIT 5").all()).results});
  }
  if (path === "posts" && method === "GET") return JR((await db.prepare("SELECT * FROM posts ORDER BY pinned DESC, date DESC, id DESC").all()).results);
  if (path === "posts" && method === "POST") {
    const b = body, now = new Date().toISOString(), j = x => JSON.stringify(x || {});
    if (!pick(b.title, "en").trim()) return JR({error: "title"}, 400);
    if (b.id) {
      await db.prepare("UPDATE posts SET type=?, date=?, location=?, image=?, video_url=?, title=?, excerpt=?, body=?, published=?, pinned=? WHERE id=?")
        .bind(b.type || "news", b.date || now.slice(0, 10), b.location || "", b.image || null, b.video_url || "", j(b.title), j(b.excerpt), j(b.body), b.published ? 1 : 0, b.pinned ? 1 : 0, b.id).run();
      bust(); return JR({id: b.id});
    }
    let slug = slugify(b.title.en); const ex = await db.prepare("SELECT 1 x FROM posts WHERE slug=?").bind(slug).first(); if (ex) slug += "-" + Date.now().toString(36).slice(-4);
    const r = await db.prepare("INSERT INTO posts (type, slug, date, location, image, video_url, title, excerpt, body, published, pinned, created) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)")
      .bind(b.type || "news", slug, b.date || now.slice(0, 10), b.location || "", b.image || null, b.video_url || "", j(b.title), j(b.excerpt), j(b.body), b.published ? 1 : 0, b.pinned ? 1 : 0, now).run();
    bust(); return JR({id: r.meta.last_row_id, slug});
  }
  if ((m = /^posts\/(\d+)$/.exec(path)) && method === "DELETE") { await db.prepare("DELETE FROM posts WHERE id=?").bind(Number(m[1])).run(); bust(); return JR({ok: true}); }
  if (path === "texts" && method === "GET") return JR({defaults: EDIT, overrides: (await db.prepare("SELECT k, lang, v FROM texts").all()).results});
  if (path === "texts" && method === "POST") {
    if (!EDIT[body.k] || LANGS.indexOf(body.lang) < 0) return JR({error: "key"}, 400);
    if (body.v == null || String(body.v).trim() === "") await db.prepare("DELETE FROM texts WHERE k=? AND lang=?").bind(body.k, body.lang).run();
    else await db.prepare("INSERT INTO texts (k, lang, v) VALUES (?,?,?) ON CONFLICT(k, lang) DO UPDATE SET v=excluded.v").bind(body.k, body.lang, String(body.v)).run();
    bust(); return JR({ok: true});
  }
  if (path === "assets") return JR({assets: ASSETS, swaps: (await db.prepare("SELECT path, media_id FROM swaps").all()).results});
  if (path === "swaps" && method === "POST") {
    if (!ASSETS.some(a => a.path === body.path)) return JR({error: "path"}, 400);
    if (!body.media_id) await db.prepare("DELETE FROM swaps WHERE path=?").bind(body.path).run();
    else await db.prepare("INSERT INTO swaps (path, media_id) VALUES (?,?) ON CONFLICT(path) DO UPDATE SET media_id=excluded.media_id").bind(body.path, Number(body.media_id)).run();
    bust(); return JR({ok: true});
  }
  if (path === "media" && method === "GET") return JR((await db.prepare("SELECT id, name, mime, size, created FROM media WHERE ready=1 ORDER BY id DESC").all()).results);
  if (path === "media/new" && method === "POST") {
    const ok = /^(image\/(jpeg|png|webp|gif)|video\/(mp4|webm))$/.test(body.mime || "");
    if (!ok || !(body.size > 0) || body.size > 13e6 || body.nchunks > 30) return JR({error: "type"}, 400);
    const r = await db.prepare("INSERT INTO media (name, mime, size, nchunks, ready, created) VALUES (?,?,?,?,0,?)").bind(String(body.name || "file").slice(0, 120), body.mime, body.size, body.nchunks, new Date().toISOString()).run();
    return JR({id: r.meta.last_row_id});
  }
  if ((m = /^media\/(\d+)\/chunk\/(\d+)$/.exec(path)) && method === "PUT") {
    if (body.length > 800000) return JR({error: "big"}, 413);
    await db.prepare("INSERT OR REPLACE INTO chunks (media_id, idx, data) VALUES (?,?,?)").bind(Number(m[1]), Number(m[2]), body).run(); return JR({ok: true});
  }
  if ((m = /^media\/(\d+)\/done$/.exec(path)) && method === "POST") { await db.prepare("UPDATE media SET ready=1 WHERE id=?").bind(Number(m[1])).run(); return JR({ok: true}); }
  if ((m = /^media\/(\d+)$/.exec(path)) && method === "DELETE") {
    const id = Number(m[1]);
    await db.batch([db.prepare("DELETE FROM chunks WHERE media_id=?").bind(id), db.prepare("DELETE FROM media WHERE id=?").bind(id), db.prepare("DELETE FROM swaps WHERE media_id=?").bind(id), db.prepare("UPDATE posts SET image=NULL WHERE image=?").bind(id)]);
    bust(); return JR({ok: true});
  }
  if (path === "enquiries" && method === "GET") return JR((await db.prepare("SELECT * FROM enquiries ORDER BY id DESC LIMIT 300").all()).results);
  if ((m = /^enquiries\/(\d+)\/read$/.exec(path)) && method === "POST") { await db.prepare("UPDATE enquiries SET is_read=? WHERE id=?").bind(body.read === false ? 0 : 1, Number(m[1])).run(); return JR({ok: true}); }
  if ((m = /^enquiries\/(\d+)$/.exec(path)) && method === "DELETE") { await db.prepare("DELETE FROM enquiries WHERE id=?").bind(Number(m[1])).run(); return JR({ok: true}); }
  if (path === "password" && method === "POST") {
    if ((await sha(String(body.old || "") + "|edv")) !== (await adminHash(db))) return JR({error: "bad"}, 401);
    if (String(body.new || "").length < 8) return JR({error: "short"}, 400);
    await db.prepare("INSERT INTO settings (k, v) VALUES ('admin_hash', ?) ON CONFLICT(k) DO UPDATE SET v=excluded.v").bind(await sha(String(body.new) + "|edv")).run();
    const exp = String(Date.now() + 7 * 864e5), sig = await hmac(await sha(String(body.new) + "|edv"), exp);
    return JR({ok: true}, 200, {"Set-Cookie": "edv_s=" + exp + "." + sig + "; Path=/; Max-Age=604800; HttpOnly; Secure; SameSite=Strict"});
  }
  return JR({error: "nf"}, 404);
}

// ---------- router ----------
export default {
  async fetch(request, env) {
    const url = new URL(request.url); let p; try { p = decodeURIComponent(url.pathname); } catch (e) { p = "/"; }
    if (p.length > 1 && p.endsWith("/")) p = p.slice(0, -1);
    if (p.endsWith(".html")) p = p.slice(0, -5);
    const origin = url.origin;
    try {
      if (p === "/api/contact" && request.method === "POST") return await enquiry(request, env);
      if (p === "/admin") return new Response(ADMIN_HTML, {headers: Object.assign({"Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex"}, SEC)});
      if (p.indexOf("/admin/api/") === 0) return await adminApi(request, env, p.slice(11));
      if (p.indexOf("/media/") === 0) return await media(request, env, p.slice(7));
      if (p === "/sitemap.xml") return await sitemap(request, env, origin);
      const am = /^\/(en|id|zh|es)-news-([a-z0-9-]+)$/.exec(p);
      if (am) return await article(request, env, am[1], am[2], origin);
    } catch (e) { return new Response("Error", {status: 500}); }
    const f = FILES[p];
    if (f && p !== "/404") {
      if (f[2]) return binary(p, f, request);
      const type = f[0], html = type.indexOf("text/html") === 0;
      let out;
      if (html && /^\/(en|id|zh|es)(-|$)/.test(p)) out = await renderHtml(p, f, origin, env);
      else if (html || type.indexOf("application/xml") === 0 || type.indexOf("text/plain") === 0) out = f[1].split(TOKEN).join(origin);
      else out = f[1];
      return new Response(request.method === "HEAD" ? null : out, {headers: Object.assign({"Content-Type": type, "Cache-Control": html ? "public, max-age=30" : "public, max-age=3600"}, SEC)});
    }
    return notFound();
  }
};
'''
ADMIN_HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>EDVert Admin</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
:root{--g:#123D32;--ev:#092C25;--iv:#F7F5EF;--sg:#A7B9A5;--sd:#D9D0BE;--ch:#252B28;--cu:#B88B5A;--red:#9b2c1f;--serif:"Iowan Old Style","Palatino Linotype",Georgia,serif;--sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
body{font:15px/1.5 var(--sans);color:var(--ch);background:#eeece4}
button,input,select,textarea{font:inherit;color:inherit}
h1{font:500 1.9rem var(--serif);letter-spacing:-.01em}h2{font:500 1.25rem var(--serif)}
.shell{display:grid;grid-template-columns:240px 1fr;min-height:100vh}
aside{background:var(--ev);color:var(--iv);padding:1.4rem 1rem;position:sticky;top:0;height:100vh;display:flex;flex-direction:column;gap:.3rem}
aside .brand{font:600 1.4rem var(--serif);display:flex;align-items:center;gap:.6rem;padding:.2rem .6rem 1.2rem}
aside .brand i{width:2rem;height:2rem;border-radius:8px;background:var(--cu);display:grid;place-items:center;font:700 1rem var(--serif);color:var(--ev);font-style:normal}
aside button.nav{background:none;border:0;color:inherit;text-align:left;padding:.7rem .8rem;border-radius:8px;cursor:pointer;display:flex;gap:.7rem;align-items:center;opacity:.8}
aside button.nav:hover{background:rgba(255,255,255,.08);opacity:1}
aside button.nav.on{background:var(--g);opacity:1;box-shadow:inset 3px 0 var(--cu)}
aside .sp{flex:1}
aside a{color:var(--sg);font-size:.85rem;padding:.4rem .8rem;text-decoration:none}
.badge{margin-left:auto;background:var(--cu);color:var(--ev);border-radius:99px;font-size:.72rem;padding:.05rem .5rem;font-weight:700}
main{padding:2rem clamp(1rem,3vw,2.6rem) 4rem;max-width:1180px;width:100%}
.top{display:flex;gap:1rem;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-bottom:1.6rem}
.top p{opacity:.7}
.btn{display:inline-flex;align-items:center;gap:.4rem;border:0;border-radius:8px;padding:.6rem 1.1rem;background:var(--g);color:var(--iv);cursor:pointer;font-weight:600;text-decoration:none;transition:.15s}
.btn:hover{background:var(--ev)}.btn.cu{background:var(--cu);color:var(--ev)}.btn.cu:hover{filter:brightness(1.08)}
.btn.ghost{background:#fff;color:var(--ch);border:1px solid #cfcbbd}.btn.ghost:hover{background:var(--sd)}
.btn.red{background:#fff;color:var(--red);border:1px solid #e1b9b3}.btn.sm{padding:.3rem .7rem;font-size:.85rem}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:1rem;margin-bottom:1.6rem}
.card,.panel{background:#fff;border-radius:12px;box-shadow:0 1px 2px rgba(9,44,37,.08);padding:1.1rem 1.2rem}
.stat b{display:block;font:500 2.2rem var(--serif);color:var(--g);line-height:1.1}.stat span{opacity:.7;font-size:.88rem}
.panel{margin-bottom:1.2rem}.panel>h2{margin-bottom:.8rem}
table{width:100%;border-collapse:collapse}th{text-align:left;font-size:.78rem;text-transform:uppercase;letter-spacing:.06em;opacity:.6;padding:.5rem .6rem}
td{padding:.65rem .6rem;border-top:1px solid #ece9df;vertical-align:middle}tr.row:hover td{background:#faf8f2}
.pill{display:inline-block;border-radius:99px;font-size:.75rem;padding:.1rem .6rem;background:var(--sd);font-weight:600}
.pill.news{background:#dfeadd;color:var(--g)}.pill.event{background:#f4e6d3;color:#7a5628}.pill.announcement{background:#dde6ee;color:#2b4a63}.pill.off{background:#eee;color:#777}
.dot{display:inline-block;width:.6rem;height:.6rem;border-radius:50%;background:var(--cu);margin-right:.4rem}
label{display:block;font-weight:600;font-size:.85rem;margin:.9rem 0 .25rem}
input[type=text],input[type=date],input[type=password],select,textarea{width:100%;padding:.6rem .75rem;border:1px solid #cfcbbd;border-radius:8px;background:#fff}
textarea{min-height:5rem;resize:vertical}input:focus,textarea:focus,select:focus{outline:2px solid var(--cu);outline-offset:0}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.tabs{display:flex;gap:.3rem;margin:1.2rem 0 0;border-bottom:2px solid #ece9df}
.tabs button{background:none;border:0;padding:.5rem .9rem;cursor:pointer;border-bottom:3px solid transparent;margin-bottom:-2px;font-weight:600;opacity:.6}
.tabs button.on{border-color:var(--cu);opacity:1}
.drawer{position:fixed;inset:0;background:rgba(9,44,37,.55);display:none;justify-content:flex-end;z-index:30}
.drawer.open{display:flex}.drawer>div{background:var(--iv);width:min(720px,100%);height:100%;overflow:auto;padding:1.6rem;animation:slide .25s}
@keyframes slide{from{transform:translateX(40px);opacity:0}}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:1rem}
.tile{background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 1px 2px rgba(9,44,37,.08);display:flex;flex-direction:column}
.tile .pv{aspect-ratio:4/3;background:var(--ev);display:grid;place-items:center;overflow:hidden}
.tile .pv img,.tile .pv video{width:100%;height:100%;object-fit:cover}
.tile .tx{padding:.7rem .8rem;display:flex;flex-direction:column;gap:.5rem;flex:1}.tile small{opacity:.65;line-height:1.3}
.tile .acts{display:flex;gap:.4rem;flex-wrap:wrap;margin-top:auto}
.tile.sel{outline:3px solid var(--cu)}
.drop{border:2px dashed #bdb8a6;border-radius:12px;padding:1.4rem;text-align:center;cursor:pointer;background:#fbfaf6}.drop:hover{border-color:var(--cu)}
.bar{height:6px;background:#e5e1d3;border-radius:9px;overflow:hidden;margin-top:.5rem}.bar i{display:block;height:100%;background:var(--cu);width:0;transition:width .2s}
.toast{position:fixed;bottom:1.2rem;left:50%;transform:translateX(-50%);background:var(--ev);color:#fff;padding:.7rem 1.2rem;border-radius:99px;z-index:60;box-shadow:0 8px 30px rgba(0,0,0,.3);animation:slide .25s}
.toast.bad{background:var(--red)}
.login{min-height:100vh;display:grid;place-items:center;background:linear-gradient(160deg,var(--ev),var(--g))}
.login form{background:var(--iv);padding:2.2rem;border-radius:16px;width:min(380px,92vw);box-shadow:0 30px 80px rgba(0,0,0,.4)}
.login h1{margin:.6rem 0 .2rem}.login p{opacity:.7;margin-bottom:.6rem}
.txt{border-top:1px solid #ece9df;padding:1rem 0}.txt:first-child{border:0}.txt h3{font-size:.8rem;opacity:.6;font-weight:600;text-transform:uppercase;letter-spacing:.05em;margin-bottom:.4rem}
.txt .langs{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:.7rem}
.txt textarea{min-height:3.4rem;font-size:.9rem}.txt .mod{border-color:var(--cu);background:#fff9ee}
.txt small{display:block;opacity:.6;margin-bottom:.15rem;font-weight:600}
.msg{background:#faf8f2;border-radius:8px;padding:.9rem;white-space:pre-wrap;margin:.5rem 0}
.hint{font-size:.85rem;opacity:.7;margin-top:.3rem}
.menu{display:none}
@media(max-width:860px){.shell{grid-template-columns:1fr}aside{position:fixed;inset:0 auto 0 0;width:260px;z-index:20;transform:translateX(-100%);transition:.25s}aside.open{transform:none}.menu{display:inline-flex}.row2{grid-template-columns:1fr}table .hm{display:none}}
</style></head><body><div id="app"></div><div id="tt"></div>
<script>
const $=s=>document.querySelector(s),E=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const LN={en:"English",id:"Bahasa",zh:"中文",es:"Español"},LK=Object.keys(LN);
let view="dash",unread=0,DEF=null;
function toast(m,bad){const t=document.createElement("div");t.className="toast"+(bad?" bad":"");t.textContent=m;$("#tt").appendChild(t);setTimeout(()=>t.remove(),3200)}
async function api(p,o){o=o||{};const r=await fetch("/admin/api/"+p,{method:o.method||"GET",headers:o.raw!=null?{}:{"Content-Type":"application/json"},body:o.raw!=null?o.raw:(o.body?JSON.stringify(o.body):undefined),credentials:"same-origin"});
 if(r.status===401&&p!=="login"&&p!=="password"){showLogin();throw new Error("auth")} const j=await r.json().catch(()=>({}));if(!r.ok){const e=new Error(j.error||"error");e.code=j.error;throw e}return j}
function showLogin(){$("#app").innerHTML=`<div class="login"><form id="lf"><div style="display:flex;gap:.6rem;align-items:center"><span style="width:2.4rem;height:2.4rem;border-radius:10px;background:var(--cu);display:grid;place-items:center;font:700 1.3rem Georgia;color:var(--ev)">E</span><b style="font:600 1.4rem Georgia">EDVert</b></div><h1>Admin sign in</h1><p>Manage your website content.</p><label>Password</label><input type="password" id="pw" autofocus autocomplete="current-password"><button class="btn cu" style="width:100%;margin-top:1.2rem;justify-content:center">Sign in</button></form></div>`;
 $("#lf").onsubmit=async e=>{e.preventDefault();try{await api("login",{method:"POST",body:{password:$("#pw").value}});boot()}catch(x){toast(x.code==="locked"?"Too many attempts. Try again in 10 minutes.":"Incorrect password",1)}}}
const NAV=[["dash","Dashboard","▦"],["posts","News & events","✎"],["texts","Page text","¶"],["media","Images & videos","▣"],["inbox","Enquiries","✉"],["settings","Settings","⚙"]];
function shell(){$("#app").innerHTML=`<div class="shell"><aside id="sb"><div class="brand"><i>E</i>EDVert</div>${NAV.map(n=>`<button class="nav ${view===n[0]?"on":""}" data-v="${n[0]}"><span>${n[2]}</span>${n[1]}${n[0]==="inbox"&&unread?`<span class="badge">${unread}</span>`:""}</button>`).join("")}<div class="sp"></div><a href="/en" target="_blank">View website ↗</a><button class="nav" id="lo"><span>⎋</span>Sign out</button></aside><main id="mn"></main></div>`;
 document.querySelectorAll("button.nav[data-v]").forEach(b=>b.onclick=()=>go(b.dataset.v));$("#lo").onclick=async()=>{await api("logout",{method:"POST"});showLogin()}}
async function go(v){view=v;shell();$("#sb").classList.remove("open");({dash,posts,texts,media:mediaView,inbox,settings})[v]()}
const head=(t,s,extra)=>`<div class="top"><div><button class="btn ghost menu sm" onclick="$('#sb').classList.toggle('open')">☰ Menu</button><h1>${t}</h1><p>${s||""}</p></div><div>${extra||""}</div></div>`;
async function boot(){try{await api("me");const s=await api("stats");unread=s.unread;go("dash")}catch(e){if(e.message!=="auth")showLogin()}}
const fmtD=t=>{try{return new Date(t).toLocaleString([], {dateStyle:"medium",timeStyle:"short"})}catch(e){return t}};

// ---------- dashboard ----------
async function dash(){const s=await api("stats");unread=s.unread;shell();
 $("#mn").innerHTML=head("Welcome back","Everything on your website, in one place.")+`<div class="cards"><div class="card stat"><b>${s.live}</b><span>Published posts (${s.posts} total)</span></div><div class="card stat"><b>${s.unread}</b><span>Unread enquiries (${s.enquiries} total)</span></div><div class="card stat"><b>${s.media}</b><span>Uploaded images & videos</span></div><div class="card stat"><b>${s.texts+s.swaps}</b><span>Edits made to pages</span></div></div>
 <div class="panel"><h2>Quick actions</h2><div style="display:flex;gap:.7rem;flex-wrap:wrap;margin-top:.6rem"><button class="btn cu" onclick="go('posts');setTimeout(()=>editPost(),50)">+ New news / announcement / event</button><button class="btn" onclick="go('media')">Replace images & videos</button><button class="btn" onclick="go('texts')">Edit page text</button><button class="btn ghost" onclick="go('inbox')">Read enquiries</button></div></div>
 <div class="panel"><h2>Latest enquiries</h2>${s.recent.length?`<table>${s.recent.map(r=>`<tr class="row"><td>${r.is_read?"":'<span class="dot"></span>'}<b>${E(r.name)}</b><br><small>${E(r.company)}</small></td><td class="hm">${E(r.category)}</td><td>${fmtD(r.time)}</td></tr>`).join("")}</table>`:'<p class="hint">No enquiries yet. They appear here as soon as someone uses the contact form.</p>'}</div>
 <div class="panel"><h2>How it works</h2><p class="hint" style="font-size:.92rem;opacity:.85">Changes you make here appear on your live website within a few seconds. Posts show on the News page and on the home page. Replaced images and videos update everywhere they are used. Edited text only changes the language you edit; clear a box to go back to the original wording.</p></div>`}

// ---------- uploads ----------
function b64(blob){return new Promise((res,rej)=>{const r=new FileReader();r.onload=()=>res(String(r.result).split(",")[1]);r.onerror=rej;r.readAsDataURL(blob)})}
async function shrink(file){const bmp=await createImageBitmap(file);let w=Math.min(1800,bmp.width),q=.82,blob;
 for(let i=0;i<14;i++){const c=document.createElement("canvas");c.width=w;c.height=Math.round(bmp.height*w/bmp.width);c.getContext("2d").drawImage(bmp,0,0,c.width,c.height);blob=await new Promise(r=>c.toBlob(r,"image/jpeg",q));if(blob.size<=500000)return blob;q>.5?q-=.08:w=Math.round(w*.82)}throw new Error("Image too complex to compress")}
async function upload(file,prog){let blob=file,mime=file.type;
 if(/^image\/(jpeg|png|webp)$/.test(mime)){blob=await shrink(file);mime="image/jpeg"}
 else if(mime==="image/gif"){if(file.size>500000)throw new Error("GIF too large (max 0.5 MB). Use a JPG instead.")}
 else if(/^video\/(mp4|webm)$/.test(mime)){if(file.size>12e6)throw new Error("Video is "+(file.size/1e6).toFixed(1)+" MB. Maximum 12 MB. Tip: record or export at 720p, keep it under 20 seconds, or paste a YouTube link on a post instead.")}
 else throw new Error("Use JPG, PNG, WebP, MP4 or WebM files. (iPhone .MOV files must be exported as MP4 first.)");
 const CH=524288,n=Math.max(1,Math.ceil(blob.size/CH)),{id}=await api("media/new",{method:"POST",body:{name:file.name,mime,size:blob.size,nchunks:n}});
 for(let i=0;i<n;i++){await api(`media/${id}/chunk/${i}`,{method:"PUT",raw:await b64(blob.slice(i*CH,(i+1)*CH))});prog&&prog((i+1)/n)}
 await api(`media/${id}/done`,{method:"POST"});return id}
function pickFile(accept,cb){const i=document.createElement("input");i.type="file";i.accept=accept;i.onchange=()=>i.files[0]&&cb(i.files[0]);i.click()}

// ---------- posts ----------
let POSTS=[],cur=null,curLang="en";
async function posts(){POSTS=await api("posts");shell();
 $("#mn").innerHTML=head("News, announcements & events","Add or edit what visitors see on your News page and home page.",'<button class="btn cu" onclick="editPost()">+ New post</button>')+
 `<div class="panel">${POSTS.length?`<table><tr><th>Title</th><th>Type</th><th class="hm">Date</th><th>Status</th><th></th></tr>${POSTS.map(p=>{let t={};try{t=JSON.parse(p.title)}catch(e){}return `<tr class="row"><td><b>${E(t.en||"(untitled)")}</b>${p.pinned?' <span class="pill">pinned</span>':""}</td><td><span class="pill ${p.type}">${p.type}</span></td><td class="hm">${E(p.date)}</td><td>${p.published?"Live":'<span class="pill off">Draft</span>'}</td><td style="text-align:right;white-space:nowrap"><button class="btn ghost sm" onclick="editPost(${p.id})">Edit</button> <a class="btn ghost sm" href="/en-news-${E(p.slug)}" target="_blank">View</a> <button class="btn red sm" onclick="delPost(${p.id})">Delete</button></td></tr>`}).join("")}</table>`:'<p class="hint">No posts yet. Click “New post” to add your first announcement. Until then the News page shows sample articles.</p>'}</div><div class="drawer" id="dw"></div>`}
async function delPost(id){if(!confirm("Delete this post permanently?"))return;await api("posts/"+id,{method:"DELETE"});toast("Deleted");posts()}
function editPost(id){const p=id?POSTS.find(x=>x.id===id):null,j=s=>{try{return JSON.parse(s||"{}")}catch(e){return{}}};
 cur=p?{id:p.id,type:p.type,date:p.date,location:p.location||"",image:p.image,video_url:p.video_url||"",title:j(p.title),excerpt:j(p.excerpt),body:j(p.body),published:!!p.published,pinned:!!p.pinned}:{type:"news",date:new Date().toISOString().slice(0,10),location:"",image:null,video_url:"",title:{},excerpt:{},body:{},published:true,pinned:false};
 curLang="en";drawPost();$("#dw").classList.add("open")}
function keepLang(){const l=curLang;["title","excerpt","body"].forEach(k=>{const el=$("#f_"+k);if(el)cur[k][l]=el.value})}
function drawPost(){const l=curLang;$("#dw").innerHTML=`<div><div style="display:flex;justify-content:space-between;align-items:center"><h1>${cur.id?"Edit post":"New post"}</h1><button class="btn ghost sm" onclick="closeDw()">Close ✕</button></div>
 <div class="row2"><div><label>Type</label><select id="f_type"><option value="news">News</option><option value="announcement">Announcement</option><option value="event">Event</option></select></div><div><label>Date ${cur.type==="event"?"of event":""}</label><input type="date" id="f_date" value="${E(cur.date)}"></div></div>
 <div id="locw" style="${cur.type==="event"?"":"display:none"}"><label>Location (events)</label><input type="text" id="f_loc" value="${E(cur.location)}" placeholder="e.g. Johor Bahru"></div>
 <label>Cover image</label><div style="display:flex;gap:.8rem;align-items:center">${cur.image?`<img src="/media/${cur.image}" style="width:110px;height:76px;object-fit:cover;border-radius:8px">`:'<span class="hint">None selected (a farm photo is used)</span>'}<button class="btn ghost sm" onclick="chooseImg()">Choose / upload</button>${cur.image?'<button class="btn red sm" onclick="cur.image=null;keepLang();drawPost()">Remove</button>':""}</div>
 <label>YouTube link (optional)</label><input type="text" id="f_vid" value="${E(cur.video_url)}" placeholder="https://www.youtube.com/watch?v=...">
 <div style="display:flex;gap:1.5rem;margin-top:.9rem"><label style="display:flex;gap:.5rem;align-items:center;margin:0"><input type="checkbox" id="f_pub" ${cur.published?"checked":""}> Published (visible on website)</label><label style="display:flex;gap:.5rem;align-items:center;margin:0"><input type="checkbox" id="f_pin" ${cur.pinned?"checked":""}> Pin to top</label></div>
 <div class="tabs">${LK.map(k=>`<button class="${k===l?"on":""}" onclick="keepLang();curLang='${k}';drawPost()">${LN[k]}${cur.title[k]?" ✓":""}</button>`).join("")}</div>
 <label>Title ${l==="en"?"*":""}</label><input type="text" id="f_title" value="${E(cur.title[l]||"")}"><label>Short summary</label><textarea id="f_excerpt" rows="2">${E(cur.excerpt[l]||"")}</textarea><label>Full article <span class="hint">(leave a blank line between paragraphs)</span></label><textarea id="f_body" style="min-height:11rem">${E(cur.body[l]||"")}</textarea>
 ${l!=="en"?'<p class="hint">If you leave this language empty, visitors see the English version.</p>':""}
 <div style="display:flex;gap:.7rem;margin-top:1.4rem"><button class="btn cu" onclick="savePost()">Save post</button><button class="btn ghost" onclick="closeDw()">Cancel</button></div></div>`;
 $("#f_type").value=cur.type;$("#f_type").onchange=e=>{cur.type=e.target.value;$("#locw").style.display=cur.type==="event"?"":"none"}}
function closeDw(){$("#dw").classList.remove("open")}
async function savePost(){keepLang();cur.type=$("#f_type").value;cur.date=$("#f_date").value;cur.location=$("#f_loc").value;cur.video_url=$("#f_vid").value;cur.published=$("#f_pub").checked;cur.pinned=$("#f_pin").checked;
 if(!(cur.title.en||"").trim()){toast("Please add an English title",1);curLang="en";drawPost();return}
 try{await api("posts",{method:"POST",body:cur});toast("Saved");closeDw();posts()}catch(e){toast("Could not save",1)}}
async function chooseImg(){keepLang();const ms=(await api("media")).filter(m=>m.mime.indexOf("image/")===0);const o=document.createElement("div");o.className="drawer open";o.style.zIndex=40;o.style.justifyContent="center";o.style.alignItems="center";
 o.innerHTML=`<div style="background:var(--iv);width:min(860px,94vw);max-height:88vh;overflow:auto;padding:1.4rem;border-radius:14px;height:auto"><div style="display:flex;justify-content:space-between"><h2>Choose an image</h2><button class="btn ghost sm" id="cx">Close</button></div><div class="drop" id="up" style="margin:1rem 0">Click to upload a new image<div class="bar" style="display:none"><i></i></div></div><div class="grid">${ms.map(m=>`<div class="tile" data-id="${m.id}" style="cursor:pointer"><div class="pv"><img src="/media/${m.id}" loading="lazy"></div></div>`).join("")}</div></div>`;document.body.appendChild(o);
 $("#cx",o).onclick=()=>o.remove();o.querySelectorAll(".tile").forEach(t=>t.onclick=()=>{cur.image=+t.dataset.id;o.remove();drawPost()});
 o.querySelector("#up").onclick=()=>pickFile("image/*",async f=>{const bar=o.querySelector(".bar");bar.style.display="block";try{const id=await upload(f,p=>bar.firstChild.style.width=p*100+"%");cur.image=id;o.remove();drawPost()}catch(e){toast(e.message,1);bar.style.display="none"}})}

// ---------- page text ----------
let TX=null,SHOWN=30;
async function texts(){const r=await api("texts");TX={def:r.defaults,ov:{}};r.overrides.forEach(o=>TX.ov[o.k+"|"+o.lang]=o.v);shell();SHOWN=30;
 $("#mn").innerHTML=head("Edit page text","Change any heading or paragraph on your website, in each language.")+`<div class="panel"><input type="text" id="q" placeholder="Search text (e.g. vision, partner, farm)…"><p class="hint">Highlighted boxes have been changed from the original. Clear a box and save to go back to the original wording.</p></div><div class="panel" id="tl"></div>`;
 $("#q").oninput=()=>{SHOWN=30;drawTexts()};drawTexts()}
function drawTexts(){const q=($("#q").value||"").toLowerCase(),ks=Object.keys(TX.def).filter(k=>!q||k.toLowerCase().includes(q)||LK.some(l=>(TX.def[k][l]||"").toLowerCase().includes(q)||(TX.ov[k+"|"+l]||"").toLowerCase().includes(q)));
 $("#tl").innerHTML=ks.slice(0,SHOWN).map(k=>`<div class="txt"><h3>${E(k.replace("#"," item ").replace("."," ").replace(/_/g," "))}</h3><div class="langs">${LK.map(l=>{const ov=TX.ov[k+"|"+l],v=ov!=null?ov:TX.def[k][l];return `<div><small>${LN[l]}</small><textarea data-k="${E(k)}" data-l="${l}" class="${ov!=null?"mod":""}" rows="${Math.min(6,Math.ceil(v.length/48)+1)}">${E(v)}</textarea></div>`}).join("")}</div></div>`).join("")+(ks.length>SHOWN?`<button class="btn ghost" id="more">Show more (${ks.length-SHOWN})</button>`:"")||'<p class="hint">Nothing matches.</p>';
 document.querySelectorAll("#tl textarea").forEach(t=>t.onchange=async()=>{const k=t.dataset.k,l=t.dataset.l,v=t.value.trim(),d=TX.def[k][l];try{if(!v||v===d){await api("texts",{method:"POST",body:{k,lang:l,v:null}});delete TX.ov[k+"|"+l];t.value=d;t.classList.remove("mod");toast("Back to original")}else{await api("texts",{method:"POST",body:{k,lang:l,v}});TX.ov[k+"|"+l]=v;t.classList.add("mod");toast("Saved")}}catch(e){toast("Could not save",1)}});
 const m=$("#more");if(m)m.onclick=()=>{SHOWN+=40;drawTexts()}}

// ---------- images & videos ----------
async function mediaView(){const [a,lib]=await Promise.all([api("assets"),api("media")]);shell();const sw={};a.swaps.forEach(s=>sw[s.path]=s.media_id);
 const tile=x=>{const cur=sw[x.path],src=cur?"/media/"+cur:x.path,vid=x.kind==="video";return `<div class="tile"><div class="pv">${vid?`<video src="${src}" muted loop playsinline preload="metadata" onmouseenter="this.play()" onmouseleave="this.pause()"></video>`:`<img src="${src}" loading="lazy">`}</div><div class="tx"><b style="font-size:.9rem">${E(x.label)}</b>${cur?'<small style="color:var(--cu)">● Replaced by you</small>':"<small>Original</small>"}<div class="acts"><button class="btn sm" data-rep="${E(x.path)}" data-kind="${x.kind}">Replace</button>${cur?`<button class="btn ghost sm" data-reset="${E(x.path)}">Reset</button>`:""}</div><div class="bar" style="display:none"><i></i></div></div></div>`};
 $("#mn").innerHTML=head("Images & videos","Replace the photos and videos used across your website, or build a library for news posts.")+`<div class="panel"><h2>Website images</h2><p class="hint" style="margin-bottom:1rem">Replacing a picture changes it everywhere it appears. Photos are automatically resized for fast loading.</p><div class="grid">${a.assets.filter(x=>x.kind==="image").map(tile).join("")}</div></div><div class="panel"><h2>Website videos</h2><p class="hint" style="margin-bottom:1rem">MP4 or WebM, up to 12 MB each. Short looping clips (10–20 seconds, 720p) work best.</p><div class="grid">${a.assets.filter(x=>x.kind==="video").map(tile).join("")}</div></div>
 <div class="panel"><h2>Media library</h2><div class="drop" id="libup">Click to upload images or videos for your news posts<div class="bar" style="display:none"><i></i></div></div><div class="grid" style="margin-top:1rem">${lib.map(m=>`<div class="tile"><div class="pv">${m.mime.indexOf("video")===0?`<video src="/media/${m.id}" muted preload="metadata"></video>`:`<img src="/media/${m.id}" loading="lazy">`}</div><div class="tx"><small>${E(m.name)}<br>${(m.size/1024).toFixed(0)} KB</small><div class="acts"><button class="btn ghost sm" data-copy="${m.id}">Copy link</button><button class="btn red sm" data-del="${m.id}">Delete</button></div></div></div>`).join("")}</div></div>`;
 document.querySelectorAll("[data-rep]").forEach(b=>b.onclick=()=>pickFile(b.dataset.kind==="video"?"video/mp4,video/webm":"image/*",async f=>{const bar=b.closest(".tx").querySelector(".bar");bar.style.display="block";try{const id=await upload(f,p=>bar.firstChild.style.width=p*100+"%");await api("swaps",{method:"POST",body:{path:b.dataset.rep,media_id:id}});toast("Replaced");mediaView()}catch(e){toast(e.message,1);bar.style.display="none"}}));
 document.querySelectorAll("[data-reset]").forEach(b=>b.onclick=async()=>{await api("swaps",{method:"POST",body:{path:b.dataset.reset,media_id:null}});toast("Back to original");mediaView()});
 document.querySelectorAll("[data-copy]").forEach(b=>b.onclick=()=>{navigator.clipboard&&navigator.clipboard.writeText(location.origin+"/media/"+b.dataset.copy);toast("Link copied")});
 document.querySelectorAll("[data-del]").forEach(b=>b.onclick=async()=>{if(confirm("Delete this file? Anywhere it is used will go back to the original.")){await api("media/"+b.dataset.del,{method:"DELETE"});mediaView()}});
 $("#libup").onclick=()=>pickFile("image/*,video/mp4,video/webm",async f=>{const bar=$("#libup .bar");bar.style.display="block";try{await upload(f,p=>bar.firstChild.style.width=p*100+"%");toast("Uploaded");mediaView()}catch(e){toast(e.message,1);bar.style.display="none"}})}

// ---------- inbox ----------
async function inbox(){const rows=await api("enquiries");unread=rows.filter(r=>!r.is_read).length;shell();
 $("#mn").innerHTML=head("Enquiries","Messages sent from the contact form and pop-up form. A copy is also emailed to you.")+`<div class="panel">${rows.length?rows.map(r=>`<div class="txt" style="padding:.8rem 0"><div style="display:flex;gap:1rem;justify-content:space-between;cursor:pointer" data-t="${r.id}"><div>${r.is_read?"":'<span class="dot"></span>'}<b>${E(r.name)}</b> · ${E(r.company)}<br><small style="opacity:.65">${E(r.category)} · ${fmtD(r.time)}</small></div><span style="opacity:.5">▾</span></div><div id="m${r.id}" style="display:none"><div class="msg">${E(r.message)}</div><p class="hint">${E(r.email)} · ${E(r.phone)} · ${E(r.country)}</p><div style="display:flex;gap:.5rem;margin-top:.6rem"><a class="btn sm" href="mailto:${E(r.email)}?subject=Re: EDVert enquiry">Reply by email</a><button class="btn ghost sm" data-r="${r.id}">${r.is_read?"Mark unread":"Mark read"}</button><button class="btn red sm" data-x="${r.id}">Delete</button></div></div></div>`).join(""):'<p class="hint">No enquiries yet.</p>'}</div>`;
 document.querySelectorAll("[data-t]").forEach(d=>d.onclick=async()=>{const m=$("#m"+d.dataset.t),open=m.style.display==="none";m.style.display=open?"block":"none";const r=rows.find(x=>x.id==d.dataset.t);if(open&&!r.is_read){r.is_read=1;await api(`enquiries/${r.id}/read`,{method:"POST",body:{}});d.querySelector(".dot")&&d.querySelector(".dot").remove()}});
 document.querySelectorAll("[data-r]").forEach(b=>b.onclick=async()=>{const r=rows.find(x=>x.id==b.dataset.r);await api(`enquiries/${r.id}/read`,{method:"POST",body:{read:!r.is_read}});inbox()});
 document.querySelectorAll("[data-x]").forEach(b=>b.onclick=async()=>{if(confirm("Delete this enquiry?")){await api("enquiries/"+b.dataset.x,{method:"DELETE"});inbox()}})}

// ---------- settings ----------
function settings(){shell();$("#mn").innerHTML=head("Settings","")+`<div class="panel" style="max-width:480px"><h2>Change password</h2><label>Current password</label><input type="password" id="op" autocomplete="current-password"><label>New password (at least 8 characters)</label><input type="password" id="np" autocomplete="new-password"><button class="btn cu" style="margin-top:1rem" id="cp">Update password</button></div>
 <div class="panel" style="max-width:640px"><h2>Good to know</h2><p class="hint" style="font-size:.92rem;opacity:.85">Your dashboard address is <b>${location.origin}/admin</b> — bookmark it. Enquiries are stored here and also emailed to julian.chua.business@gmail.com. Everything you edit is stored in your free Cloudflare D1 database.</p></div>`;
 $("#cp").onclick=async()=>{try{await api("password",{method:"POST",body:{old:$("#op").value,new:$("#np").value}});toast("Password updated");$("#op").value=$("#np").value=""}catch(e){toast(e.code==="short"?"New password is too short":"Current password is incorrect",1)}}}
boot();
</script></body></html>
'''


def pack():
    """Put the whole website into ONE file, _worker.js, which Cloudflare Pages runs."""
    import base64
    files = {}
    files_media = [f for f in os.listdir(OUT) if f.startswith("m-") or f == "og-image.jpg"]
    pages = b"".join(open(os.path.join(OUT, f), "rb").read() for f in os.listdir(OUT) if f.endswith(".html"))
    for f in sorted(os.listdir(OUT)):
        ext = os.path.splitext(f)[1]; data = open(os.path.join(OUT, f), "rb").read()
        if f.startswith("img-") and f.encode() not in pages: continue   # unused placeholder art
        key = "/" if f == "index.html" else "/" + (f[:-5] if ext == ".html" else f)
        binary = ext in (".png", ".ico", ".jpg", ".mp4")
        files[key] = [TYPES[ext], base64.b64encode(data).decode() if binary else data.decode("utf-8"), 1 if binary else 0]
    js = json.dumps(files, ensure_ascii=False).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    def lst(k, l): return S[k][l]
    edit = {}
    for k, v in S.items():
        if isinstance(v["en"], str):
            if len(v["en"]) >= 12: edit[k] = {l: v[l] for l in L}
        else:
            for n in range(len(v["en"])):
                if len(v["en"][n]) >= 12: edit[f"{k}#{n}"] = {l: v[l][n] for l in L}
    for n, d in enumerate(DIVS):
        edit[f"division {n + 1} name"] = dict(d["name"]); edit[f"division {n + 1} text"] = dict(d["desc"])
        for m, _ in enumerate(d["items"]["en"]): edit[f"division {n + 1} item {m + 1}"] = {l: d["items"][l][m] for l in L}
    i18n = {l: {"news": S["t_news"][l], "announcement": S["t_ann"][l], "event": S["t_event"][l], "latest": S["latest_h"][l], "all": S["view_all"][l], "home": S["home"][l], "newsh": S["news_h"][l]} for l in L}
    assets = [{"path": "/" + f, "label": ASSET_LABELS[f], "kind": "video" if f.endswith(".mp4") else "image"} for f in sorted(files_media) if f in ASSET_LABELS]
    worker = (WORKER_JS.replace("__FILES__", js).replace("__TOKEN__", json.dumps(SITE_URL)).replace("__EDIT__", json.dumps(edit, ensure_ascii=False)).replace("__I18N__", json.dumps(i18n, ensure_ascii=False))
              .replace("__ASSETS__", json.dumps(assets)).replace("__ADMINHASH__", json.dumps(ADMIN_PASSWORD_SHA256)).replace("__ADMINHTML__", json.dumps(ADMIN_HTML, ensure_ascii=False)))
    open(os.path.join(ROOT, "_worker.js"), "w", encoding="utf-8").write(worker)




# ================= STYLES (CSS) =================
CSS = r''':root{--gut:2cm;--g:#123D32;--ev:#092C25;--iv:#F7F5EF;--sg:#A7B9A5;--sd:#D9D0BE;--ch:#252B28;--cu:#B88B5A;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Songti SC","Noto Serif SC","Source Han Serif SC",serif;
--sans:system-ui,-apple-system,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font:400 1.0625rem/1.65 var(--sans);color:var(--ch);background:var(--iv);-webkit-font-smoothing:antialiased}
body.lock{overflow:hidden}
img,svg{display:block;max-width:100%}
a{color:inherit}
ul,ol{list-style:none}
h1,h2,h3{font-family:var(--serif);font-weight:500;line-height:1.08;letter-spacing:-.015em}
h1{font-size:clamp(2.5rem,7.2vw,5.8rem)}
h2{font-size:clamp(1.9rem,4.6vw,3.5rem)}
h3{font-size:1.4rem;line-height:1.2}
:lang(zh-Hans) h1,:lang(zh-Hans) h2,:lang(zh-Hans) h3{letter-spacing:0;line-height:1.25}
p{max-width:62ch}
.wrap{width:min(1200px,100% - 2 * var(--gut));margin-inline:auto}
section{padding:1.5cm 0}
@media(max-width:700px){:root{--gut:.9cm}}
.dark{background:var(--ev);color:var(--iv)}
.green{background:var(--g);color:var(--iv)}
.sand{background:var(--sd)}
.lead{font-size:clamp(1.1rem,2vw,1.35rem);margin-top:1.4rem}
:focus-visible{outline:3px solid var(--cu);outline-offset:3px}
.skip{position:absolute;left:-999px;top:0;background:var(--cu);color:var(--ev);padding:.6rem 1rem;z-index:99}
.skip:focus{left:0}
.btn{display:inline-block;text-decoration:none;font-weight:600;padding:.95rem 1.7rem;border-radius:3px;background:var(--cu);color:var(--ev);border:2px solid var(--cu);transition:background .25s,color .25s,transform .25s;cursor:pointer;font-family:inherit;font-size:1rem}
.btn:hover{background:transparent;color:var(--cu)}
.btn.ghost{background:transparent;color:inherit;border-color:currentColor}
.btn.ghost:hover{background:var(--iv);color:var(--ev)}
.link{font-weight:600;text-decoration:none;border-bottom:2px solid var(--cu);padding-bottom:2px}
.link:hover{color:var(--cu)}
.btns{display:flex;gap:1rem;flex-wrap:wrap;margin-top:2rem}
/* header */
.hdr{position:fixed;inset:0 0 auto;z-index:50;color:var(--iv);transition:background .3s,box-shadow .3s}
.hdr.scrolled,.hdr.open{background:rgba(9,44,37,.96);backdrop-filter:blur(8px)}
.hdr .wrap{display:flex;align-items:center;gap:1.5rem;height:4.5rem}
.logo{display:flex;align-items:center;gap:.6rem;text-decoration:none;font:600 1.5rem var(--serif);margin-right:auto}
.logo svg{width:2.1rem;height:2.1rem}
#nav ul{display:flex;gap:1.6rem;align-items:center}
#nav a{text-decoration:none;font-size:.95rem;opacity:.85;padding:.3rem 0;border-bottom:2px solid transparent}
#nav a:hover,#nav a[aria-current]{opacity:1;border-color:var(--cu)}
.hdr .btn{padding:.6rem 1.1rem;font-size:.9rem}
.lang{position:relative}
.lang summary{cursor:pointer;list-style:none;font-size:.9rem;padding:.4rem .7rem;border:1px solid rgba(247,245,239,.4);border-radius:3px}
.lang summary::-webkit-details-marker{display:none}
.lang ul{position:absolute;right:0;top:calc(100% + .4rem);background:var(--iv);color:var(--ch);border-radius:4px;min-width:11rem;padding:.4rem;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.lang li a{display:block;padding:.5rem .7rem;text-decoration:none;border-radius:3px}
.lang li a:hover,.lang li a[aria-current]{background:var(--sd)}
.menu-btn{display:none;background:none;border:0;color:inherit;font:inherit;cursor:pointer;padding:.5rem}
@media(max-width:1100px){
 .menu-btn{display:block}
 #nav{position:fixed;inset:4.5rem 0 0;background:var(--ev);padding:2rem 1.5rem;transform:translateX(100%);transition:transform .35s;overflow:auto}
 .hdr.open #nav{transform:none}
 #nav ul{flex-direction:column;align-items:flex-start;gap:1.2rem}
 #nav a{font:500 1.8rem var(--serif);opacity:1}
 .hdr .wrap>.btn{display:none}
}
/* hero */
.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;color:var(--iv);overflow:hidden;padding:8rem 0 clamp(4.5rem,11vh,7rem);background:var(--ev)}
.hero-bg,.hero video{position:absolute;inset:-6%;width:112%;height:112%;object-fit:cover;animation:drift 45s ease-in-out infinite alternate}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,44,37,.55) 0%,rgba(9,44,37,.35) 40%,rgba(9,44,37,.9) 100%)}
.hero .wrap{position:relative;z-index:1}
.hero h1{max-width:15ch}
:lang(zh-Hans) .hero h1,:lang(zh-Hans) .phero h1{max-width:14em}
.hero h1 span{display:block;overflow:hidden;padding-bottom:.1em}
.hero h1 i{display:block;font-style:normal;transform:translateY(105%);animation:up 1.1s .15s cubic-bezier(.2,.7,.2,1) forwards}
.hero p{font-size:clamp(1.05rem,2vw,1.35rem);margin-top:1.6rem;max-width:46ch;opacity:0;animation:fade 1s .9s forwards}
.hero .btns{opacity:0;animation:fade 1s 1.15s forwards}
.scroll{position:absolute;right:max(var(--gut),calc(50% - 600px));bottom:2rem;z-index:1;display:flex;flex-direction:column;align-items:center;gap:.6rem;font-size:.8rem;color:var(--iv);text-decoration:none}
.scroll b{width:1px;height:3.5rem;background:rgba(247,245,239,.3);position:relative;overflow:hidden}
.scroll b::after{content:"";position:absolute;inset:0;background:var(--cu);animation:line 2s infinite}
@keyframes up{to{transform:none}}
@keyframes fade{to{opacity:1}}
@keyframes drift{from{transform:scale(1) translate(0,0)}to{transform:scale(1.08) translate(-2%,-1.5%)}}
@keyframes line{0%{transform:translateY(-100%)}100%{transform:translateY(100%)}}
/* page hero */
.phero{position:relative;background:var(--ev);color:var(--iv);padding:10rem 0 clamp(3rem,7vw,5.5rem);overflow:hidden}
.phero img,.phero .vbg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.6}
.phero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,44,37,.72),rgba(9,44,37,.55) 55%,rgba(9,44,37,.92))}
.phero .wrap{z-index:1}
.phero .wrap{position:relative}

.phero .lead{max-width:56ch;opacity:.9}
.crumbs{font-size:.88rem;margin-bottom:1.6rem;opacity:.8}
.crumbs ol{display:flex;flex-wrap:wrap;gap:.5rem}
.crumbs li+li::before{content:"/";margin-right:.5rem;opacity:.6}
.crumbs a{text-decoration:none;border-bottom:1px solid rgba(247,245,239,.4)}
/* splits */
.split{display:grid;gap:clamp(2rem,6vw,5rem);align-items:center}
@media(min-width:900px){.split{grid-template-columns:1fr 1fr}.split.rev .mwrap,.split.rev>.media{order:2}.split.wide{grid-template-columns:5fr 6fr}}
.split p+p,.split h2+p{margin-top:1.2rem}
.media{overflow:hidden;border-radius:2px;aspect-ratio:4/3;background:var(--g)}
.media img{width:100%;height:100%;object-fit:cover}
.js [data-reveal].media{clip-path:inset(0 100% 0 0);transition:clip-path 1.1s cubic-bezier(.2,.7,.2,1)}
.js [data-reveal].media img{transform:scale(1.15);transition:transform 1.6s cubic-bezier(.2,.7,.2,1)}
.js [data-reveal].media.in{clip-path:inset(0 0 0 0)}
.js [data-reveal].media.in img{transform:none}
/* ecosystem */
.eco{display:grid;gap:3rem;margin-top:3rem}
.eco-row{display:block;text-decoration:none;border-top:1px solid rgba(247,245,239,.25);padding:1.6rem 0;transition:padding .35s}
.eco-row:last-child{border-bottom:1px solid rgba(247,245,239,.25)}
.eco-row h3{font-size:clamp(1.4rem,3vw,2.1rem);transition:color .3s}
.eco-row p{margin-top:.6rem;opacity:.8;max-width:46ch}
.eco-row .go{display:inline-block;margin-top:.9rem;font-size:.95rem;color:var(--cu);font-weight:600}
.eco-row .m{margin-top:1.2rem;aspect-ratio:16/9;overflow:hidden;border-radius:2px}
.eco-row .m img{width:100%;height:100%;object-fit:cover}
.eco-stage{display:none}
@media(min-width:900px){
 .eco{grid-template-columns:1fr 1fr;align-items:start}
 .eco-row .m{display:none}
 .eco-row{opacity:.55}.eco-row.on,.eco-row:hover{opacity:1;padding-left:1rem}
 .eco-row.on h3,.eco-row:hover h3{color:var(--cu)}
 .eco-stage{display:block;position:sticky;top:6rem;aspect-ratio:4/3;overflow:hidden;border-radius:2px}
 .eco-stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.06);transition:opacity .6s,transform 1.2s}
 .eco-stage img.on{opacity:1;transform:none}
}
/* chain (interactive icons) */
.chain{--icbg:var(--iv);display:grid;gap:.5rem;margin-top:3rem;position:relative}
.chain.light{--icbg:#0c3a2f}
.chain li{position:relative}
.chain .st{display:flex;align-items:center;gap:1rem;width:100%;background:none;border:0;color:inherit;font:inherit;cursor:pointer;padding:.4rem 0;text-align:left}
.ic{flex:none;width:3.4rem;height:3.4rem;border-radius:50%;border:2px solid var(--cu);display:grid;place-items:center;background:var(--icbg);color:var(--cu);position:relative;z-index:1;transition:transform .35s cubic-bezier(.2,.8,.2,1),background .3s,color .3s,box-shadow .3s}
.ic svg{width:1.55rem;height:1.55rem;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.chain .nm{font:500 1.2rem/1.2 var(--serif)}
.chain .st:hover .ic{transform:translateY(-4px) rotate(-8deg) scale(1.06);background:var(--cu);color:var(--ev)}
.chain .st.on .ic{background:var(--cu);color:var(--ev);box-shadow:0 0 0 6px rgba(184,139,90,.28);transform:scale(1.1)}
.chain .st.on .nm{color:var(--cu)}
.chain::before{content:"";position:absolute;left:1.7rem;top:1.7rem;bottom:1.7rem;width:2px;background:var(--cu);opacity:.55;transform:scaleY(0);transform-origin:top;transition:transform 1.4s}
.chain.in::before{transform:none}
.js .chain:not(.in) li{opacity:.25}.chain li{transition:opacity .6s calc(var(--i,0)*.1s)}
@media(min-width:900px){
 .chain{grid-template-columns:repeat(7,1fr);gap:.4rem}
 .chain .st{flex-direction:column;text-align:center;gap:.8rem}
 .chain .nm{font-size:1.05rem}
 .chain::before{left:0;right:0;top:1.7rem;bottom:auto;width:auto;height:2px;transform:scaleX(0);transform-origin:left}
 .chain.in::before{transform:none}
}
.cd{display:flex;gap:1.2rem;align-items:center;margin-top:2rem;padding:1.2rem 1.4rem;border-left:3px solid var(--cu);background:rgba(184,139,90,.1);border-radius:0 6px 6px 0;min-height:6.4rem}
.cd .ic{width:3.6rem;height:3.6rem;background:var(--cu);color:var(--ev)}
.cd h3{font-size:1.3rem}.cd p{margin-top:.2rem;opacity:.9;max-width:60ch}
.cd.sw>div,.cd.sw .ic{animation:cdin .45s cubic-bezier(.2,.8,.2,1)}
@keyframes cdin{from{opacity:0;transform:translateY(8px)}}
/* markets accordion */
.acl{border-bottom:1px solid rgba(37,43,40,.25)}
.ac-h{width:100%;display:flex;justify-content:space-between;align-items:center;gap:1rem;background:none;border:0;border-top:1px solid rgba(37,43,40,.25);padding:1.1rem 0;font:500 clamp(1.25rem,2.6vw,1.8rem) var(--serif);cursor:pointer;text-align:left;color:inherit;transition:color .2s,padding .3s}
.ac-h:hover{color:var(--g);padding-left:.6rem}
.ac-h i{flex:none;width:2rem;height:2rem;border-radius:50%;border:2px solid var(--cu);position:relative;transition:transform .35s,background .3s}
.ac-h i::before,.ac-h i::after{content:"";position:absolute;left:50%;top:50%;width:.8rem;height:2px;background:var(--cu);transform:translate(-50%,-50%);transition:transform .35s,background .3s}
.ac-h i::after{transform:translate(-50%,-50%) rotate(90deg)}
.ac-h[aria-expanded=true] i{background:var(--cu);transform:rotate(180deg)}
.ac-h[aria-expanded=true] i::before,.ac-h[aria-expanded=true] i::after{background:var(--ev)}
.ac-h[aria-expanded=true] i::after{transform:translate(-50%,-50%) rotate(0)}
.ac-h[aria-expanded=true]{color:var(--g)}
.ac-p{display:grid;grid-template-rows:0fr;transition:grid-template-rows .4s ease}
.ac-p>div{overflow:hidden}.ac-h[aria-expanded=true]+.ac-p{grid-template-rows:1fr}
.ac-p p{padding:0 .6rem .6rem;max-width:52ch}.ac-p .link{display:inline-block;margin:0 .6rem 1.3rem}
/* sustainability list + stage */
.sl{display:grid;gap:2rem;margin-top:2rem;align-items:center}
.sl-b{width:100%;display:flex;justify-content:space-between;align-items:center;gap:1rem;background:none;border:0;border-top:1px solid rgba(37,43,40,.25);padding:1rem 0 1rem .2rem;font:500 clamp(1.2rem,2.4vw,1.6rem) var(--serif);cursor:pointer;text-align:left;color:inherit;transition:color .2s,padding .3s;box-shadow:inset 0 0 0 var(--cu)}
.sl-list{border-bottom:1px solid rgba(37,43,40,.25)}
.sl-b:hover{color:var(--g);padding-left:.8rem}
.sl-b[aria-expanded=true]{color:var(--g);padding-left:1rem;box-shadow:inset 4px 0 var(--cu)}
.sl-b i{flex:none;width:1.4rem;height:1.4rem;border-right:2px solid var(--cu);border-bottom:2px solid var(--cu);transform:rotate(45deg) scale(.6);transition:transform .35s;margin-right:.4rem}
.sl-b[aria-expanded=true] i{transform:rotate(-135deg) scale(.6)}
.sl-p{display:grid;grid-template-rows:0fr;transition:grid-template-rows .4s}
.sl-p>div{overflow:hidden}.sl-b[aria-expanded=true]+.sl-p{grid-template-rows:1fr}
.sl-p p{padding:0 1rem 1.2rem;max-width:52ch}
.sl-p .m{display:block;aspect-ratio:16/10;margin:0 0 1.2rem;overflow:hidden;border-radius:2px}.sl-p .m img{width:100%;height:100%;object-fit:cover}
.sl-stage{display:none}
@media(min-width:900px){
 .sl{grid-template-columns:1fr 1fr;gap:4rem}
 .sl-p .m{display:none}
 .sl-stage{display:block;position:relative;aspect-ratio:4/3;overflow:hidden;border-radius:2px;background:var(--g);box-shadow:0 24px 50px rgba(9,44,37,.18)}
 .sl-stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.07);transition:opacity .7s,transform 1.4s}
 .sl-stage img.on{opacity:1;transform:none}
}
/* roadmap */
.rmsec .note{margin-bottom:2.5rem}
.rm{position:relative;--p:0%}
.rm::before,.rm::after{content:"";position:absolute;left:1rem;top:0;width:3px;border-radius:3px}
.rm::before{bottom:0;background:rgba(37,43,40,.14)}
.rm::after{height:var(--p);background:linear-gradient(var(--cu),#d7b185)}
.rm-i{position:relative;padding:0 0 2.6rem 3rem}
.rm-dot{position:absolute;left:.35rem;top:1.4rem;width:1.3rem;height:1.3rem;border-radius:50%;background:var(--iv);border:3px solid var(--cu);z-index:1;transition:background .4s,transform .4s}
.rm-i.in .rm-dot{background:var(--cu);transform:scale(1.15)}
.rm-c{background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 14px 40px rgba(9,44,37,.12);transition:transform .45s cubic-bezier(.2,.8,.2,1),box-shadow .45s}
.rm-c:hover{transform:translateY(-6px);box-shadow:0 22px 50px rgba(9,44,37,.2)}
.rm-m{position:relative;aspect-ratio:16/8;overflow:hidden;background:var(--g)}
.rm-m img{width:100%;height:100%;object-fit:cover;transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.rm-c:hover .rm-m img{transform:scale(1.07)}
.rm-m::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,44,37,.05),rgba(9,44,37,.7))}
.rm-y{position:absolute;left:1rem;top:1rem;z-index:1;background:var(--cu);color:var(--ev);font-weight:700;font-size:.85rem;padding:.25rem .8rem;border-radius:99px}
.rm-n{position:absolute;right:1rem;bottom:-.6rem;z-index:1;font:500 clamp(4rem,8vw,6.5rem)/1 var(--serif);color:rgba(247,245,239,.9);letter-spacing:-.04em}
.rm-t{padding:1.2rem 1.4rem 1.5rem}.rm-t h3{font-size:1.45rem}.rm-t p{margin-top:.5rem}
.js .rm-i[data-reveal]{opacity:0;transform:translateY(34px);transition:opacity .8s,transform .9s cubic-bezier(.2,.7,.2,1)}
.js .rm-i[data-reveal].in{opacity:1;transform:none}
@media(min-width:900px){
 .rm::before,.rm::after{left:50%;margin-left:-1.5px}
 .rm-i{display:grid;grid-template-columns:1fr 1fr;padding:0 0 3rem}
 .rm-dot{left:50%;margin-left:-.65rem;top:2rem}
 .rm-i:nth-child(odd) .rm-c{grid-column:1;margin-right:3.2rem}
 .rm-i:nth-child(even) .rm-c{grid-column:2;margin-left:3.2rem}
 .rm-i:nth-child(odd).in{transform:none}
}
.phero h1{font-size:clamp(2.1rem,4.4vw,3.8rem);max-width:26ch;text-wrap:balance}
/* philosophy */
.big{font-size:clamp(2.2rem,6.2vw,5rem);max-width:16ch}
.phil p{margin-top:1.6rem;font-size:1.15rem}
/* markets list */
.rows li{border-top:1px solid rgba(37,43,40,.25);padding:1.1rem 0;font:500 clamp(1.3rem,3vw,2rem) var(--serif);display:flex;align-items:center;gap:1rem;transition:padding .3s}
.rows li:last-child{border-bottom:1px solid rgba(37,43,40,.25)}
.rows li:hover{padding-left:1rem;color:var(--g)}
.rows li::before{content:"";width:.6rem;height:.6rem;border-radius:50%;background:var(--cu);flex:none}
.cols{display:grid;gap:2.5rem}
@media(min-width:900px){.cols{grid-template-columns:1fr 1.3fr;gap:5rem}.cols.even{grid-template-columns:1fr 1fr}}
.cols h2+p{margin-top:1.2rem}
/* lists */
.pts{display:grid;gap:.2rem;margin-top:1.4rem}
.pts li{padding:.8rem 0;border-bottom:1px solid rgba(37,43,40,.2);font-weight:500}
.tag{display:inline-block;font-size:.8rem;border:1px solid var(--cu);color:var(--cu);border-radius:99px;padding:.1rem .7rem;margin-left:.6rem;font-weight:400;vertical-align:middle}
.green .tag,.dark .tag{color:var(--sg);border-color:var(--sg)}
.note{font-size:.9rem;opacity:.75;margin-top:1.2rem;border-left:3px solid var(--cu);padding-left:.8rem}
.divs{display:flex;flex-wrap:wrap;gap:.6rem 1.4rem;margin-top:1.2rem}
/* news */
.grid3{display:grid;gap:2rem}
@media(min-width:760px){.grid3{grid-template-columns:repeat(3,1fr)}}
.post a{text-decoration:none;display:block}
.post .media{aspect-ratio:3/2}
.post h3{margin-top:1rem}
.post p{margin-top:.5rem;opacity:.85}
.post:hover h3{color:var(--g);text-decoration:underline;text-decoration-color:var(--cu);text-underline-offset:4px}
.prose p{margin-top:1.2rem}
/* cta band */
.cta{text-align:left}
.cta h2{max-width:16ch}
.cta p{margin-top:1.2rem}
/* form */
form{display:grid;gap:1.1rem}
.row2{display:grid;gap:1.1rem}
@media(min-width:640px){.row2{grid-template-columns:1fr 1fr}}
label{display:block;font-weight:600;font-size:.92rem;margin-bottom:.3rem}
input,select,textarea{width:100%;font:inherit;padding:.8rem .9rem;border:1px solid rgba(37,43,40,.4);border-radius:3px;background:#fff;color:var(--ch)}
textarea{min-height:9rem;resize:vertical}
.err{color:#9b2c1f;font-size:.85rem;min-height:1.1em;margin-top:.2rem}
.chk{display:flex;gap:.7rem;align-items:flex-start}
.chk input{width:1.3rem;height:1.3rem;margin-top:.2rem;flex:none}
.chk label{font-weight:400;margin:0}
.hp{position:absolute;left:-9999px}
.status{padding:1rem;border-radius:3px;display:none}
.status.ok{display:block;background:#dfeadd;color:var(--g)}
.status.bad{display:block;background:#f3d9d4;color:#7d2418}
.info dt{font-weight:600;margin-top:1.2rem}
.info dd{opacity:.85}
/* group + roadmap */
.ents{display:grid;gap:2rem;margin-top:2.5rem}
.ents>div{border-top:2px solid var(--cu);padding-top:1.2rem}
.ents h3{margin:.8rem 0 .5rem}
@media(min-width:900px){.ents{grid-template-columns:repeat(3,1fr)}}
.road{margin-top:2.5rem}
.road li{display:grid;gap:.6rem;padding:1.8rem 0;border-top:1px solid rgba(37,43,40,.25)}
.road li:last-child{border-bottom:1px solid rgba(37,43,40,.25)}
.road .when{font:500 1.3rem var(--serif);color:var(--cu)}
.road p{margin-top:.5rem}
@media(min-width:900px){.road li{grid-template-columns:14rem 1fr;gap:3rem}}
/* footer */
.ftr{background:var(--ev);color:var(--iv);font-size:.92rem}
.fband{position:relative;overflow:hidden;isolation:isolate;padding:2.2rem 0}
.fband img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.fband::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(9,44,37,.92),rgba(9,44,37,.55));z-index:-1}
.fb{display:flex;align-items:center;justify-content:space-between;gap:1.5rem;flex-wrap:wrap}
.fq{font:500 clamp(1.4rem,3vw,2.2rem)/1.15 var(--serif)}.fg{opacity:.8;margin-top:.3rem}
.fmain{padding:2rem 0 1rem}
.ftr .g{display:grid;gap:1.6rem}
@media(min-width:900px){.ftr .g{grid-template-columns:1.3fr 1.1fr 1.4fr 1.1fr}}
.ftr h4{font:600 .8rem var(--sans);letter-spacing:.12em;text-transform:uppercase;margin-bottom:.6rem;color:var(--cu)}
.ftr li{margin:.22rem 0}
.ftr .two{columns:2;column-gap:1.2rem}.ftr .two li{break-inside:avoid}
.ftr a{text-decoration:none;opacity:.85}.ftr a:hover{opacity:1;color:var(--cu)}
.ftr .logo{margin-bottom:.7rem}.ftr .fd{opacity:.75;font-size:.88rem;max-width:34ch;line-height:1.5}
.ftr .bar{margin-top:1.6rem;padding-top:1rem;border-top:1px solid rgba(247,245,239,.18);display:flex;flex-wrap:wrap;gap:.6rem 2rem;justify-content:space-between;align-items:center;opacity:.85;font-size:.82rem}
.ftr .langs{display:flex;gap:.5rem;flex-wrap:wrap}.ftr .langs a{border:1px solid rgba(247,245,239,.3);border-radius:99px;padding:.1rem .7rem}.ftr .langs a[aria-current]{background:var(--cu);color:var(--ev);border-color:var(--cu);opacity:1}
/* home refinements */
.h2s{font-size:clamp(1.7rem,3vw,2.55rem);max-width:none;text-wrap:balance}
.intro .lead{max-width:none}
@media(min-width:900px){.intro .split{grid-template-columns:5fr 6fr}.intro .media{aspect-ratio:5/4}.phil .split{grid-template-columns:1.1fr 1fr;align-items:center}.heritage .split{grid-template-columns:5fr 6fr}}
.big{font-size:clamp(1.9rem,3.5vw,3rem);max-width:none;text-wrap:balance}
@media(min-width:900px){.split.ml{grid-template-columns:6fr 5fr}.split.mr{grid-template-columns:5fr 6fr}.split.ml .media,.split.mr .media{aspect-ratio:5/4}.split.ml .media.tall,.split.mr .media.tall{aspect-ratio:3/4}}
.mosaic{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:.8rem;aspect-ratio:6/5}
.mosaic .media{aspect-ratio:auto;height:100%}.mosaic .media:first-child{grid-row:span 2}
.grow{padding-bottom:2cm}.ctas{padding-top:2cm}
.ctas .media{aspect-ratio:16/10}
.cta h2{max-width:none}
/* floating cta + modal */
.fab{position:fixed;right:1.1rem;bottom:1.1rem;z-index:40;box-shadow:0 8px 24px rgba(0,0,0,.3);transform:translateY(150%);transition:transform .4s}
.fab.show{transform:none}
dialog{border:0;border-radius:4px;padding:2rem;width:min(40rem,calc(100% - 1.5rem));max-height:94vh;overflow:auto;margin:auto;background:var(--iv);color:var(--ch);box-shadow:0 30px 80px rgba(0,0,0,.4)}
dialog[open]{animation:pop .4s cubic-bezier(.2,.7,.2,1)}
dialog::backdrop{background:rgba(9,44,37,.7);backdrop-filter:blur(3px)}
dialog h2{font-size:1.9rem}
dialog p{margin:.6rem 0 1rem}dialog form{gap:.8rem}dialog textarea{min-height:5.5rem}
dialog .x{position:absolute;right:.8rem;top:.6rem;background:none;border:0;font-size:1.8rem;cursor:pointer;line-height:1;color:var(--ch);padding:.3rem .6rem}
@keyframes pop{from{opacity:0;transform:translateY(20px) scale(.97)}}
@media(prefers-reduced-motion:reduce){
 *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
 .hero h1 i{transform:none}.hero p,.hero .btns{opacity:1}
 .js [data-reveal].media{clip-path:none}.js [data-reveal].media img{transform:none}
 .chain::before,.chain li::before{transform:none}.js .chain:not(.in) li{opacity:1}
}

section[id]{scroll-margin-top:4.5rem}
.hdr:not(.scrolled):not(.open)::before{content:"";position:absolute;inset:0 0 -2.5rem;background:linear-gradient(rgba(9,44,37,.6),transparent);z-index:-1;pointer-events:none}
.eyebrow{max-width:none;font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;color:var(--cu);margin-bottom:1.2rem;opacity:0;animation:fade 1s .5s forwards}
:lang(zh-Hans) .eyebrow{letter-spacing:.08em}
.vbg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero .vbg{inset:-6%;width:112%;height:112%}
.vsec{position:relative;overflow:hidden;isolation:isolate}
.vsec .vbg{z-index:-2}
.vsec::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,44,37,.82),rgba(9,44,37,.7),rgba(9,44,37,.88));z-index:-1}
.mwrap{position:relative}
.inset{position:absolute;right:-.8rem;bottom:-2.2rem;width:36%;aspect-ratio:3/4;border:6px solid var(--iv);overflow:hidden;box-shadow:0 18px 40px rgba(9,44,37,.3)}
.sand .inset{border-color:var(--sd)}.green .inset{border-color:var(--g)}
.inset img{width:100%;height:100%;object-fit:cover}
@media(max-width:899px){.inset{right:.6rem;bottom:-1.5rem;width:30%}.mwrap{margin-bottom:1.5rem}}
.js [data-reveal].inset{opacity:0;transform:translateY(40px);transition:opacity .9s .5s,transform 1.1s .5s cubic-bezier(.2,.7,.2,1)}
.js [data-reveal].inset.in{opacity:1;transform:none}
.media video{width:100%;height:100%;object-fit:cover}
.media.tall{aspect-ratio:3/4;max-width:28rem;margin-inline:auto}
@media(min-width:900px){.media.tall{max-height:36rem}}
.gal{padding-bottom:1.5cm}
.strip{display:flex;gap:1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:2.5rem max(var(--gut),calc(50% - 600px)) 1rem;scrollbar-width:thin;scrollbar-color:var(--cu) transparent}
.strip img{flex:none;height:clamp(16rem,52vh,30rem);width:auto;aspect-ratio:4/3;object-fit:cover;scroll-snap-align:center;border-radius:2px;transition:transform .6s}
.strip img:hover{transform:scale(1.02)}
.media img{transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.media:hover img{transform:scale(1.04)}
.btn{box-shadow:0 0 0 0 rgba(184,139,90,.5)}.btn:hover{box-shadow:0 8px 24px rgba(184,139,90,.25)}
'''

# ================= SCRIPT (JS) =================
JS = r'''(function () {
  var d = document, rm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };

  // header: solid background after scrolling, mobile menu
  var hdr = $(".hdr"), btn = $(".menu-btn");
  function onScroll() { hdr.classList.toggle("scrolled", scrollY > 30); }
  onScroll(); addEventListener("scroll", onScroll, { passive: true });
  if (btn) btn.addEventListener("click", function () {
    var o = hdr.classList.toggle("open");
    btn.setAttribute("aria-expanded", o); d.body.classList.toggle("lock", o);
  });
  $$("#nav a").forEach(function (a) { a.addEventListener("click", function () { hdr.classList.remove("open"); d.body.classList.remove("lock"); }); });

  // reveal on scroll (images wipe in, supply chain draws)
  // (a hidden image has no visible area, so we watch its parent box instead)
  var els = $$("[data-reveal]");
  function showAll() { els.forEach(function (el) { el.classList.add("in"); }); }
  if ("IntersectionObserver" in window && !rm) {
    var groups = new Map();
    els.forEach(function (el) {
      var t = (el.classList.contains("media") || el.classList.contains("inset")) ? el.parentElement : el;
      if (!groups.has(t)) groups.set(t, []);
      groups.get(t).push(el);
    });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { (groups.get(e.target) || []).forEach(function (el) { el.classList.add("in"); }); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    groups.forEach(function (v, t) { io.observe(t); });
    setTimeout(function () { els.forEach(function (el) { if (el.getBoundingClientRect().top < innerHeight) el.classList.add("in"); }); }, 3000);
    setTimeout(showAll, 9000);   // safety net: never leave an image hidden
  } else { showAll(); }

  // business ecosystem: swap the stage image on hover / focus
  var rows = $$(".eco-row"), stage = $$(".eco-stage img");
  function pick(i) {
    rows.forEach(function (r, n) { r.classList.toggle("on", n === i); });
    stage.forEach(function (s, n) { s.classList.toggle("on", n === i); });
  }
  rows.forEach(function (r, i) { ["mouseenter", "focus"].forEach(function (ev) { r.addEventListener(ev, function () { pick(i); }); }); });
  if (rows.length) pick(0);

  // gentle hero parallax
  var hb = $(".hero-bg");
  if (hb && !rm) addEventListener("scroll", function () { if (scrollY < innerHeight) hb.style.marginTop = (scrollY * 0.12) + "px"; }, { passive: true });

  // videos: respect reduced motion; only play while on screen
  var vids = $$("video");
  if (rm) vids.forEach(function (v) { v.removeAttribute("autoplay"); v.pause(); });
  else if ("IntersectionObserver" in window) {
    var vo = new IntersectionObserver(function (es) { es.forEach(function (e) { var v = e.target; if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); }); }, { threshold: 0.05 });
    vids.forEach(function (v) { vo.observe(v); });
  }

  // interactive icon charts (hover / focus / click)
  $$("[data-chain]").forEach(function (c) {
    var bs = $$(".st", c), panel = $(".cd", c);
    function act(i) {
      bs.forEach(function (b, n) { b.classList.toggle("on", n === i); b.setAttribute("aria-pressed", n === i); });
      var b = bs[i]; panel.classList.remove("sw"); void panel.offsetWidth;
      $(".ic", panel).innerHTML = $(".ic", b).innerHTML; $("h3", panel).textContent = b.dataset.t; $("p", panel).textContent = b.dataset.d; panel.classList.add("sw");
    }
    bs.forEach(function (b, i) { ["mouseenter", "focus", "click"].forEach(function (ev) { b.addEventListener(ev, function () { act(i); }); }); });
    act(0);
  });

  // markets accordion (one open at a time)
  var acs = $$(".ac-h");
  acs.forEach(function (h) { h.addEventListener("click", function () {
    var open = h.getAttribute("aria-expanded") === "true";
    acs.forEach(function (x) { x.setAttribute("aria-expanded", "false"); });
    h.setAttribute("aria-expanded", open ? "false" : "true");
  }); });
  if (acs.length) acs[0].setAttribute("aria-expanded", "true");

  // sustainability goals: click a goal to read more and see its photo
  var sb = $$(".sl-b"), simg = $$(".sl-stage img");
  function sact(i) { sb.forEach(function (x, n) { x.setAttribute("aria-expanded", n === i); }); simg.forEach(function (x, n) { x.classList.toggle("on", n === i); }); }
  sb.forEach(function (x, i) { x.addEventListener("click", function () { sact(i); }); });
  if (sb.length) sact(0);

  // roadmap: the gold line fills as you scroll
  var rm = $(".rm");
  if (rm) { var upd = function () { var r = rm.getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight * 0.6 - r.top) / r.height)); rm.style.setProperty("--p", (p * 100).toFixed(1) + "%"); };
    upd(); addEventListener("scroll", upd, { passive: true }); addEventListener("resize", upd); }

  // floating contact button
  var fab = $(".fab");
  var ft = $("footer");
  if (fab) addEventListener("scroll", function () { fab.classList.toggle("show", scrollY > 600 && (!ft || ft.getBoundingClientRect().top > innerHeight - 40)); }, { passive: true });

  // pop-up enquiry form: opens from any [data-modal] button, and once per visit on the homepage after 35s
  var dlg = $("#enquiry");
  if (dlg && dlg.showModal) {
    $$("[data-modal]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); hdr.classList.remove("open"); d.body.classList.remove("lock"); dlg.showModal(); }); });
    $$("[data-close]", dlg).forEach(function (b) { b.addEventListener("click", function () { dlg.close(); }); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    if (d.body.dataset.home) {
      var seen = false; try { seen = sessionStorage.getItem("edv_pop"); } catch (e) {}
      if (!seen) setTimeout(function () {
        if (!d.querySelector("dialog[open]")) { dlg.showModal(); try { sessionStorage.setItem("edv_pop", "1"); } catch (e) {} }
      }, 35000);
    }
  }

  // enquiry forms (contact page + pop-up): saved to the admin inbox and emailed
  var cfg = window.EDV || {}, t0 = Date.now();
  function bad(el, msg) { var e = el.closest("div").querySelector(".err"); if (e) e.textContent = msg; el.setAttribute("aria-invalid", msg ? "true" : "false"); return !msg; }
  $$("form.enq").forEach(function (f) {
    var m = location.search.match(/[?&]c=(\d)/); if (m && f.category && !f.closest("dialog")) f.category.selectedIndex = +m[1];
    var status = $(".status", f);
    f.addEventListener("submit", function (ev) {
      ev.preventDefault(); status.className = "status"; status.textContent = "";
      var ok = true;
      ["name", "company", "email", "country", "message"].forEach(function (n) {
        var el = f[n], v = el.value.trim(), msg = "";
        if (!v) msg = f.dataset.req; else if (n === "email" && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) msg = f.dataset.email;
        if (!bad(el, msg)) ok = false;
      });
      if (!f.consent.checked) { bad(f.consent, f.dataset.req); ok = false; } else bad(f.consent, "");
      if (!ok) return;
      function done() { status.className = "status ok"; status.textContent = f.dataset.ok; f.reset(); }
      if (f.website.value || Date.now() - t0 < 2500) { done(); return; } // bots: pretend success
      var data = {}; ["name", "company", "email", "country", "phone", "category", "message"].forEach(function (n) { data[n] = f[n].value; });
      data.language = d.documentElement.lang; data.page = location.href;
      var hd = { "Content-Type": "application/json", "Accept": "application/json" }, saved = false, mailed = false;
      var a = fetch(cfg.formEndpoint, { method: "POST", headers: hd, body: JSON.stringify(data) }).then(function (r) { saved = r.ok; }).catch(function () {});
      var mail = Object.assign({ _subject: "EDVert website enquiry: " + data.category, _template: "table", _captcha: "false" }, data);
      var c = fetch(cfg.notify, { method: "POST", headers: hd, body: JSON.stringify(mail) }).then(function (r) { mailed = r.ok; }).catch(function () {});
      Promise.all([a, c]).then(function () { if (saved || mailed) done(); else { status.className = "status bad"; status.textContent = f.dataset.fail; } });
    });
  });
})();
'''


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    make_images(); make_brand()
    for lang in L: build_lang(lang)
    finish()
    pack(); shutil.rmtree(OUT, ignore_errors=True)
    print("Done. Website written to _worker.js | pages:", len(set(SITEMAP)) * len(L))

