package me.gordi.mineapi.api;

/**
 * Avisos por el webhook de Discord del núcleo (módulo discord-webhook). Si está apagado, no hace nada.
 * Discord webhook notices; no-op when the module is off.
 */
public interface DiscordApi {

    /** true si el webhook del núcleo está activo y configurado. */
    boolean available();

    /** true si el módulo está activo y puede enviar (webhook del núcleo o uno propio). */
    boolean canSend();

    /** Aviso con el estilo del servidor; {@code player} (puede ser null) pone su cabeza en el embed. */
    void notice(String title, String content, String player);

    /**
     * Aviso con webhook e imagen opcionales.
     * {@code webhookUrl} vacío → usa el del núcleo; {@code imageUrl} vacío → sin imagen grande.
     */
    void notice(String title, String content, String player, String webhookUrl, String imageUrl);

    /** Alerta con color ({@code 0xRRGGBB}). */
    void alert(String title, String content, int color);

    /** Alerta con webhook e imagen opcionales. */
    void alert(String title, String content, int color, String webhookUrl, String imageUrl);

    /** Mensaje con el estilo de los hitos. */
    void send(String title, String content, String player);

    /** Mensaje con webhook e imagen opcionales. */
    void send(String title, String content, String player, String webhookUrl, String imageUrl);
}
