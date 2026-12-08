<a id="updates"></a>

### Actualizaciones (`updates`)

English: [English](../../en/modules/updates.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Comprueba en segundo plano si hay una versión nueva y avisa a los administradores.

#### Activar

- Activar: ``modules.updates: true`` en `config.yml` o `/lpa modules enable updates`
- Ajustes: `config.yml → updates`
- Permisos: `losperris.updates.notify`

## Qué sí hace

- Avisa de nuevas versiones del plugin.

## Qué no hace

- No actualiza el JAR automáticamente.
- No gestiona updates de Extras (mirar releases del addon).

#### Detalle

Comprueba en segundo plano si hay una versión nueva y avisa a los administradores.

- Activar: `modules.updates: true` en `config.yml` o `/lpa modules enable updates` (por defecto: activo)
- Ajustes: `config.yml → updates` — `source / id`: dónde buscar (GitHub, Modrinth o Spigot)
- Permisos: `losperris.updates.notify`

## 11. Discord

---

Volver a la [guía](../GUIA.md).
