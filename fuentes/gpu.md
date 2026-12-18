# Guía GPU · Genera video con IA en las GPU gratis de Kaggle

**Cómo se armó:** con la documentación oficial enlazada al final, leída en diciembre de 2026. No corrimos este cuaderno en una cuenta nuestra y las pantallas del video son recreadas. Si un paso te falla, mándanos el error por mensaje.

## 1. Prepara tu cuenta (5 minutos)
1. Crea tu cuenta en kaggle.com (es gratis, sin tarjeta).
2. Entra a tu perfil → **Settings** → **Phone verification** y escribe el código que te llega por SMS. Sin este paso no aparecen ni la GPU ni el internet.
3. Ve a **Code** → **New Notebook**.
4. En el panel de la derecha, **Session options**:
   - **Accelerator:** GPU T4 x2
   - **Internet:** activado

## 2. Pega esto en una celda y córrela
```
!pip install -q -U diffusers transformers accelerate ftfy imageio-ffmpeg
import torch
from diffusers import AutoencoderKLWan, WanPipeline
from diffusers.utils import export_to_video
modelo = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
vae = AutoencoderKLWan.from_pretrained(modelo, subfolder="vae", torch_dtype=torch.float32)
pipe = WanPipeline.from_pretrained(modelo, vae=vae, torch_dtype=torch.float16)
pipe.enable_model_cpu_offload()
video = pipe("Un gato astronauta flotando en una estación espacial, luz cinematográfica", height=480, width=832, num_frames=81, guidance_scale=5.0, num_inference_steps=30).frames[0]
export_to_video(video, "/kaggle/working/video.mp4", fps=16)
```
- Cambia «Un gato astronauta…» por tu idea.
- `num_frames=81` da unos 5 segundos. Para una prueba rápida usa `33` (unos 2 s).
- El video queda en **Output** (`/kaggle/working/video.mp4`) y de ahí lo descargas.
- Si sale negro, cambia `torch.float16` por `torch.float32`: tarda más, pero no falla.

## 3. O que Claude lo haga por ti
Con la extensión **Claude in Chrome** (planes de pago de Claude), abre kaggle.com con tu sesión iniciada y pega:
```
Abre kaggle.com/code y crea un cuaderno nuevo. En Session options elige Accelerator "GPU T4 x2" y activa Internet. Pega en una celda el código que te doy abajo, córrelo y avísame cuando el video esté en Output. Si aparece un error, léelo y corrígelo sin cambiar el modelo.

[pega aquí el código del paso 2]
```
La verificación del teléfono la haces tú: Claude no puede recibir tu SMS.

## 4. La letra chica
| Límite | Qué significa |
|---|---|
| ~30 h de GPU a la semana | Kaggle no publica la cifra y puede cambiarla. Tu cupo aparece en el panel del cuaderno. |
| Sesiones de hasta 12 h | Si cierras la pestaña mucho tiempo, la sesión se apaga. Guarda tu video antes. |
| Se usa 1 de las 2 T4 | El código usa una tarjeta; la segunda solo sirve si el código reparte el trabajo. |
| 480p y clips de 5 s | Es un modelo chico (1,3 mil millones de parámetros). Sirve para practicar, no para un comercial. |
| Espera larga | En una RTX 4090 un clip tarda unos 4 minutos; en la T4, bastante más. |
| Licencia Apache 2.0 | Puedes usar los videos en lo que vendas. |

Fuentes: [Wan2.1-T2V-1.3B en Hugging Face](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B) · [diffusers: Wan](https://huggingface.co/docs/diffusers/api/pipelines/wan) · [Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)

Hecho por @lumiereautomata.
