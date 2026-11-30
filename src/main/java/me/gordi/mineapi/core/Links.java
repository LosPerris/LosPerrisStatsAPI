package me.gordi.mineapi.core;

/**
 * Enlaces canónicos del núcleo. Cámbielos solo aquí: plantillas ({@code {{DOCS_URL}}}),
 * /lpa modules, README y agent de Discord usan estas constantes.
 */
public final class Links {

    public static final String SITE = "https://losperris.site";

    public static final String REPO = "https://github.com/LosPerris/LosPerrisStatsAPI";
    public static final String DOCS = REPO + "/blob/main/docs";
    public static final String RELEASES = REPO + "/releases/latest";

    /** Addon oficial (misiones, portales, calendario…). */
    public static final String EXTRAS_REPO = "https://github.com/LosPerris/LosPerrisExtras";
    public static final String EXTRAS_DOCS = EXTRAS_REPO + "/blob/main/docs";
    public static final String EXTRAS_RELEASES = EXTRAS_REPO + "/releases/latest";

    /** Marca de las plantillas que se sustituye por {@link #DOCS}. */
    public static final String DOCS_TOKEN = "{{DOCS_URL}}";

    private Links() {
    }

    /** Guía en el idioma pedido (es o en), con ancla opcional (p. ej. {@code "web"}). */
    public static String guide(String lang, String anchor) {
        String base = DOCS + ("es".equals(lang) ? "/es/GUIA.md" : "/en/GUIDE.md");
        return anchor == null || anchor.isEmpty() ? base : base + "#" + anchor;
    }

    /** Guía del addon LosPerrisExtras. */
    public static String extrasGuide(String lang, String anchor) {
        String base = EXTRAS_DOCS + ("es".equals(lang) ? "/es/GUIA.md" : "/en/GUIDE.md");
        return anchor == null || anchor.isEmpty() ? base : base + "#" + anchor;
    }

    /** Sustituye {@code {{DOCS_URL}}} en el texto de una plantilla. */
    public static String fill(String template) {
        return template == null ? null : template.replace(DOCS_TOKEN, DOCS);
    }
}
