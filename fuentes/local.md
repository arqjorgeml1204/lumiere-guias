# Guía LOCAL · corre modelos grandes en tu laptop con Magnitude

## Qué es
Magnitude es un programa gratis para correr IA en tu compu. Reparte el modelo entre tu tarjeta de video (VRAM), tu memoria (RAM) y tu disco NVMe (SSD). Funciona en Apple Silicon, NVIDIA, AMD, Intel o solo con CPU, en macOS, Linux y Windows.

## Por qué cabe un modelo más grande que tu memoria
Los modelos abiertos más nuevos son «MoE»: están partidos en cientos de expertos y en cada palabra solo se activa ~5 %. Magnitude deja en la VRAM lo que más se usa, en la RAM lo siguiente y en el SSD el resto, y adelanta del disco lo que viene. Leer del SSD no lo desgasta (solo lectura).

## Instalar
- macOS / Linux: `curl -fsSL https://magnitude.dev/install.sh | sh`
- Windows (PowerShell): `irm https://magnitude.dev/install.ps1 | iex`
- O la app de escritorio: [magnitude.dev](https://magnitude.dev)

Esos comandos bajan y corren un programa. Cópialos solo de su página oficial.

Antes de bajar un modelo, Magnitude revisa tu máquina y te recomienda los que le quedan.

## Conectarlo a tu agente
Un clic lo conecta a Claude Code, Codex, Cline, OpenCode y otros. Lo demás entra por su API compatible con OpenAI. Tus prompts y archivos se quedan en tu máquina; sin tokens que pagar una vez bajado el modelo.

## Para que vuele
- Déjale espacio libre al disco. Uno NVMe es el más rápido.
- Cierra los programas pesados: entre más tarjeta y memoria libres, más rápido contesta.

Fuentes: [magnitude.dev](https://magnitude.dev) · [código en GitHub](https://github.com/magnitudedev/magnitude)
