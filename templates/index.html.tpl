<!doctype html>
<html lang="{{LANG}}">

<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <title>{{PAGE_TITLE}}</title>
    <meta name="description" content="{{META_DESCRIPTION}}" />
    <meta name="keywords" content="{{META_KEYWORDS}}" />
    <meta name="author" content="{{NAME}}" />
    <meta name="robots" content="index, follow" />
    <meta name="color-scheme" content="light" />
    <link rel="canonical" href="{{SITE_URL}}" />

    <meta property="og:type" content="profile" />
    <meta property="og:title" content="{{NAME}} | {{SUBTITLE}}" />
    <meta property="og:description" content="{{META_DESCRIPTION}}" />
    <meta property="og:url" content="{{SITE_URL}}" />
    <meta property="og:site_name" content="CV {{NAME}}" />
    <meta property="og:image" content="{{SITE_URL}}assets/og/og-image.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="{{NAME}} — {{SUBTITLE}}" />
    <meta property="og:locale" content="es_EC" />

    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{{NAME}} | {{SUBTITLE}}" />
    <meta name="twitter:description" content="{{META_DESCRIPTION}}" />
    <meta name="twitter:image" content="{{SITE_URL}}assets/og/og-image.png" />

    <meta name="theme-color" content="#F3F4EF" />

    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="stylesheet"
        href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&display=swap" />

    <link rel="stylesheet" href="css/styles.css" />

    <link rel="icon" type="image/svg+xml" href="assets/icons/favicon.svg" />
    <link rel="icon" type="image/png" sizes="32x32" href="assets/icons/favicon-32.png" />
    <link rel="icon" type="image/png" sizes="16x16" href="assets/icons/favicon-16.png" />
    <link rel="apple-touch-icon" href="assets/icons/apple-touch-icon.png" />
    <link rel="manifest" href="site.webmanifest" />

    <script type="application/ld+json">{{JSONLD}}</script>
</head>

<body>
    <a class="skip-link" href="#main">Saltar al contenido</a>

    <div class="page page--top">
        <header class="masthead">
            <a class="brand" href="#main" aria-label="{{NAME}}, ir al inicio">
                <span class="brand-mark" aria-hidden="true">KC</span>
                <span class="brand-name">{{NAME}}</span>
            </a>

            <nav class="nav" aria-label="Secciones del CV">
                <a href="#profile">Perfil</a>
                <a href="#experience">Experiencia</a>
                <a href="#projects">Proyectos</a>
                <a href="#services">Servicios</a>
                <a href="#contact">Contacto</a>
            </nav>

            <a class="nav-cta" href="{{PDF_HREF}}" download>CV en PDF</a>
        </header>
    </div>

    <header class="hero">
        <div class="hero-inner">
            <div class="hero-copy">
                <p class="hero-role">{{SUBTITLE}}</p>
                <h1>{{NAME}}</h1>
                <p class="hero-tagline">{{TAGLINE}}</p>

                <div class="hero-actions" role="group" aria-label="Acciones principales">
                    {{HERO_ACTIONS}}
                </div>

                <nav class="hero-links" aria-label="Otros canales de contacto">
                    {{HERO_LINKS}}
                </nav>

                <ul class="facts">
                    {{FACTS}}
                </ul>
            </div>

            <div class="bento" role="group" aria-label="Clientes y empleadores">
                {{CLIENTS}}
            </div>
        </div>
    </header>

    <div class="page">
        <main id="main">
            <div class="layout">
                <div class="col-main">
                    <section id="profile" class="section">
                        <header class="section-head">
                            <h2>Perfil</h2>
                        </header>
                        {{PROFILE}}
                    </section>

                    <section id="experience" class="section">
                        <header class="section-head">
                            <h2>Experiencia</h2>
                            <p class="section-note">Filtra por tecnología para ver solo lo relevante.</p>
                        </header>

                        <div class="filter-container" role="group" aria-label="Filtrar experiencia por tecnología">
                            {{FILTERS}}
                        </div>
                        <p class="filter-status" role="status" aria-live="polite"></p>

                        {{EXPERIENCE}}
                    </section>

                    <section id="projects" class="section">
                        <header class="section-head">
                            <h2>Proyectos</h2>
                        </header>
                        <div class="projects-grid">
                            {{PROJECTS}}
                        </div>
                    </section>

                    <section id="services" class="section">
                        <header class="section-head">
                            <h2>Cómo puedo ayudar</h2>
                            <p class="section-note">Roles full-time y consultoría.</p>
                        </header>
                        <div class="services">
                            {{SERVICES}}
                        </div>
                    </section>
                </div>

                <aside class="col-side">
                    <section id="skills" class="section">
                        <header class="section-head">
                            <h2>Herramientas</h2>
                        </header>
                        {{SKILLS}}
                    </section>

                    <section id="certifications" class="section">
                        <header class="section-head">
                            <h2>Certificaciones</h2>
                        </header>
                        <ul class="cert-list">
                            {{CERTIFICATIONS}}
                        </ul>
                    </section>

                    <section id="education" class="section">
                        <header class="section-head">
                            <h2>Educación</h2>
                        </header>
                        {{EDUCATION}}
                    </section>

                    <section id="languages" class="section">
                        <header class="section-head">
                            <h2>Idiomas</h2>
                        </header>
                        <ul class="lang-list">
                            {{LANGUAGES}}
                        </ul>
                    </section>
                </aside>
            </div>

            <section id="contact" class="contact">
                <div class="contact-copy">
                    <p class="contact-status"><span class="pulse" aria-hidden="true"></span>{{AVAILABILITY_STATUS}}</p>
                    <h2>¿Construimos algo juntos?</h2>
                    <p class="contact-detail">{{AVAILABILITY_DETAIL}}</p>
                </div>
                <div class="contact-actions">
                    {{CONTACT_ACTIONS}}
                </div>
            </section>
        </main>

        <footer class="site-footer">
            <p>{{NAME}} · {{LOCATION}}</p>
            <p class="footer-note">Los logos de clientes y empleadores son marcas de sus respectivos propietarios.</p>
            <p class="footer-meta">actualizado {{UPDATED}} · <a href="{{PDF_HREF}}">descargar PDF</a></p>
        </footer>
    </div>

    <script src="js/script.js"></script>
</body>

</html>
