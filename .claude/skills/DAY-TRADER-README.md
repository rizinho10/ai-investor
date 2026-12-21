# Skills de day trading (de terceros)

Las carpetas `trader-*` vienen de https://github.com/Jakeschincariol/day-trader-skill
(licencia MIT, `LICENSE-day-trader-skill`), commit 3d0f4ef del 2026-10-20.

Se han copiado 10 de las 11. **No se incluye `trader-broker`**, la que envia ordenes a un
broker real: este proyecto es solo simulacion y no se conecta a ninguna cuenta.

Las skills de SEC (`trader-news` con documentos, `trader-analyst`) piden identificarse con
nombre y correo en la variable `SEC_USER_AGENT`; eso lo pone el usuario, nunca se sube al repositorio.
