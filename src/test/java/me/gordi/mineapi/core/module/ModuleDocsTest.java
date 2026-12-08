package me.gordi.mineapi.core.module;

import me.gordi.mineapi.core.command.HelpCatalog;
import me.gordi.mineapi.core.config.ConfigLayout;
import org.bukkit.configuration.file.YamlConfiguration;
import org.junit.jupiter.api.Test;

import java.io.File;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Cada módulo del catálogo tiene una página {@code docs/{lang}/modules/<id>.md} (ES y EN) con activación,
 * ajustes, permisos, comandos de ayuda y secciones de qué sí / qué no hace. Las cabeceras YAML enlazan
 * a esa página.
 */
class ModuleDocsTest {

    private static final String[] LANGS = {"es", "en"};

    @Test
    void everyCatalogModuleHasItsPageInBothLanguages() throws IOException {
        for (String lang : LANGS) {
            YamlConfiguration l = YamlConfiguration.loadConfiguration(new File("src/main/resources/lang/" + lang + ".yml"));
            boolean es = "es".equals(lang);
            String can = es ? "## Qué sí hace" : "## What it does";
            String cannot = es ? "## Qué no hace" : "## What it does not";
            for (ModuleCatalog.Info m : ModuleCatalog.all()) {
                Path page = Path.of("docs/" + lang + "/modules/" + m.id() + ".md");
                assertTrue(Files.isRegularFile(page), page + ": falta la página del módulo");
                String text = Files.readString(page, StandardCharsets.UTF_8);
                assertTrue(text.contains("<a id=\"" + m.id() + "\"></a>"), page + ": falta el ancla");
                assertTrue(text.contains("(`" + m.id() + "`)"), page + ": falta el id en el título");
                assertTrue(text.contains("`modules." + m.id() + ": true`"), page + ": falta cómo activarlo");
                if (m.hasSettings()) {
                    assertTrue(text.contains("`" + m.settings() + "`"), page + ": falta " + m.settings());
                }
                assertTrue(text.contains(can), page + ": falta " + can);
                assertTrue(text.contains(cannot), page + ": falta " + cannot);
                for (String p : m.permissions()) {
                    assertTrue(text.contains("`" + p + "`"), page + ": falta el permiso " + p);
                }
                for (HelpCatalog.Entry e : HelpCatalog.of(m.id())) {
                    String usage = l.getString("help.cmd." + e.key() + ".usage");
                    assertNotNull(usage, lang + ": help.cmd." + e.key() + ".usage");
                    assertTrue(text.contains("`" + usage + "`"), page + ": falta el comando " + usage);
                }
            }
        }
    }

    @Test
    void everyAdminPermissionIsInTheGuidePermissionTable() throws IOException {
        String[][] guides = {{"es", "docs/es/GUIA.md"}, {"en", "docs/en/GUIDE.md"}};
        for (String[] g : guides) {
            String text = Files.readString(Path.of(g[1]), StandardCharsets.UTF_8);
            for (HelpCatalog.Entry e : HelpCatalog.all()) {
                if (e.permission() != null) {
                    assertTrue(text.contains("| `" + e.permission() + "` |"),
                            g[1] + ": falta " + e.permission() + " en la tabla de permisos");
                }
            }
        }
    }

    @Test
    void shortGuidesLinkEveryModulePage() throws IOException {
        for (String lang : LANGS) {
            Path guide = Path.of("es".equals(lang) ? "docs/es/GUIA.md" : "docs/en/GUIDE.md");
            String text = Files.readString(guide, StandardCharsets.UTF_8);
            for (ModuleCatalog.Info m : ModuleCatalog.all()) {
                assertTrue(text.contains("modules/" + m.id() + ".md"),
                        guide + ": falta el enlace a modules/" + m.id() + ".md");
            }
        }
    }

    @Test
    void everyModuleHasItsHeaderWhereItsSettingsLive() throws Exception {
        for (String lang : LANGS) {
            String indexUrl = "{{DOCS_URL}}/" + lang + ("es".equals(lang) ? "/GUIA.md" : "/GUIDE.md");
            String dir = "src/main/resources/defaults/" + lang + "/";
            Path cfg = Path.of(dir + "config.yml");
            ConfigLayout.Doc doc = ConfigLayout.parse(Files.readString(cfg, StandardCharsets.UTF_8));
            for (ModuleCatalog.Info m : ModuleCatalog.all()) {
                ConfigLayout.Place place = ConfigLayout.place(m.id());
                boolean inConfig = ConfigLayout.CONFIG.equals(place.file());
                assertEquals(m.hasSettings() && inConfig, doc.has(m.id()), cfg + ": sección " + m.id() + " no coincide con ModuleCatalog");
                if (!m.hasSettings()) continue;
                String moduleUrl = "{{DOCS_URL}}/" + lang + "/modules/" + m.id() + ".md";
                if (inConfig) {
                    List<String> lead = ConfigLayout.lead(doc, m.id());
                    assertEquals(1, lead.size(), cfg + " · " + m.id() + ": cabecera de una línea");
                    String h = lead.get(0);
                    assertTrue(h.startsWith("# ── " + m.id() + " · ") && h.endsWith(" ──"), cfg + " · " + m.id() + ": " + h);
                    continue;
                }
                Path file = Path.of(dir + place.file());
                String text = Files.readString(file, StandardCharsets.UTF_8);
                String where = file + " · " + m.id();
                if (place.whole()) {
                    String header = header(text);
                    assertTrue(header.startsWith("# LosPerrisStatsAPI · ") && header.contains("(" + place.file() + ")"), where + ": cabecera");
                    assertTrue(header.contains("modules." + m.id() + ": true"), where + ": falta cómo activarlo");
                    assertTrue(header.contains(moduleUrl), where + ": falta el enlace " + moduleUrl);
                    assertTrue(text.split("\\R\\R", 2)[0].split("\\R").length <= 5, where + ": cabecera corta (hasta la primera línea vacía)");
                    continue;
                }
                String header = String.join("\n", ConfigLayout.lead(ConfigLayout.parse(text), place.section()));
                assertTrue(header.contains("│ " + m.id() + " · "), where + ": el recuadro no nombra el módulo");
                assertTrue(header.contains("modules." + m.id() + ": true"), where + ": falta cómo activarlo");
                assertTrue(header.contains("/lpa modules enable " + m.id()), where + ": falta /lpa modules enable");
                assertTrue(header.contains(moduleUrl), where + ": falta el enlace " + moduleUrl);
                for (String c : m.commands()) assertTrue(header.contains("/lpa " + c), where + ": falta el comando /lpa " + c);
                for (String p : m.permissions()) assertTrue(header.contains(p), where + ": falta el permiso " + p);
                checkVariables(lang, header, where);
            }
            assertTrue(Files.readString(cfg, StandardCharsets.UTF_8).contains(indexUrl), cfg + ": falta el enlace a la guía");
        }
    }

    private static void checkVariables(String lang, String header, String where) {
        Matcher v = Pattern.compile("\\{\\{DOCS_URL}}/" + lang + "/variables/ \\(([^)]*)\\)").matcher(header);
        if (v.find()) {
            for (String doc : v.group(1).split(",")) {
                Path p = Path.of("docs/" + lang + "/variables/" + doc.trim());
                assertTrue(Files.exists(p), where + ": no existe " + p);
            }
        }
    }

    private static String header(String yml) {
        StringBuilder b = new StringBuilder();
        for (String line : yml.split("\r?\n")) {
            if (!line.isBlank() && !line.startsWith("#")) break;
            b.append(line).append('\n');
        }
        return b.toString();
    }
}
