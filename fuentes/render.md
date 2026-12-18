# Guía RENDER · De tu vista de SketchUp a render fotorrealista, gratis en Kaggle

Es la segunda parte de la [guía GPU](../gpu/).

**Cómo se armó:** con la documentación oficial enlazada al final, leída en diciembre de 2026. No corrimos este cuaderno en una cuenta nuestra. Las pantallas y el render del video son recreados. Pruébalo con una vista que puedas compartir antes de prometerle algo a un cliente.

## 1. Prepara Kaggle (una vez)
1. Crea tu cuenta en kaggle.com (gratis, sin tarjeta) y verifica tu teléfono en **Settings → Phone verification**.
2. **Code → New Notebook**. En **Session options**: Accelerator **GPU T4 x2** e **Internet** activado.

## 2. Prepara tu vista
- En SketchUp (o Revit, Archicad, Lumion) exporta la vista como PNG. Sirven los colores planos y las aristas negras.
- En el cuaderno: panel derecho → **Upload** → **New dataset** → sube el PNG. Si el dataset se llama `mi-vista` y el
  archivo `vista.png`, la ruta es `/kaggle/input/mi-vista/vista.png`.
- Opcional: sube también una foto o un render con el estilo que quieres copiar. Esa es tu **imagen de referencia**.

## 3. Pega esto en una celda
Cambia `VISTA`, `REFERENCIA` (o déjala en `None`) y los materiales del `PROMPT`. Después córrela.

```
# Cuaderno RENDER · tu vista de SketchUp a render fotorrealista en las GPU gratis de Kaggle
# Lumière Autómata (@lumiereautomata) · modelo Qwen-Image-Edit-2511 (Apache 2.0) + LoRA Lightning de 4 pasos.
#
# Antes de correrlo:
#   1. kaggle.com → Settings → Phone verification (sin eso no hay GPU ni internet).
#   2. Code → New Notebook → Session options: Accelerator «GPU T4 x2» e Internet activado.
#   3. Sube tu vista de SketchUp: panel derecho → Upload → New dataset (por ejemplo «mi-vista»).
#   4. Pega todo este archivo en una celda, cambia VISTA y PROMPT, y córrela.
#
# La primera vez tarda en descargar ~19 GB de modelos. Los siguientes renders salen con el servidor ya cargado.

VISTA = "/kaggle/input/mi-vista/vista.png"     # tu vista base de SketchUp (colores planos sirven)
REFERENCIA = None                               # opcional: una foto o render cuyo estilo quieras copiar
PROMPT = ("Convierte esta vista de SketchUp en una fotografía arquitectónica realista de la misma casa. "
          "Respeta exactamente los volúmenes, los muros, las ventanas y la cámara; no agregues ni quites vanos. "
          "Materiales: aplanado de cal blanco cálido con textura de llana, cancelería de aluminio negro mate, "
          "vidrio claro, puerta de madera de nogal, piso de encino. Jardín con pasto, agaves y grava. "
          "Luz de tarde suave, sombras reales. Las líneas negras del modelo son aristas, no juntas.")
NEGATIVO = ("caricatura, render de videojuego, colores planos o saturados, aristas negras del modelo, "
            "juntas entre losas y muros, verticales inclinadas, objetos flotando, ventanas nuevas, texto, marcas de agua")
SEMILLA = 1234
MEGAPIXELES = 0.6      # 0.6 ≈ 1024×576; súbelo a 1.0 si la memoria alcanza
UNET = "qwen-image-edit-2511-Q4_K_M.gguf"   # si sale «out of memory»: "qwen-image-edit-2511-Q3_K_M.gguf"

import json, os, shutil, subprocess, sys, time, urllib.request, uuid
from pathlib import Path

BASE, SALIDA = Path("/tmp/comfy"), Path("/kaggle/working")
COMFY = BASE / "ComfyUI"
URL = "http://127.0.0.1:8188"
MODELOS = [  # (repo de Hugging Face, archivo, carpeta de ComfyUI, nombre final). Todos Apache 2.0.
    ("unsloth/Qwen-Image-Edit-2511-GGUF", UNET, "unet", None),
    ("unsloth/Qwen2.5-VL-7B-Instruct-GGUF", "Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf", "text_encoders", None),
    ("unsloth/Qwen2.5-VL-7B-Instruct-GGUF", "mmproj-BF16.gguf", "text_encoders", "Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf"),
    ("Comfy-Org/Qwen-Image_ComfyUI", "split_files/vae/qwen_image_vae.safetensors", "vae", None),
    ("lightx2v/Qwen-Image-Edit-2511-Lightning", "Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors", "loras", None),
]

def sh(cmd):
    print("$", cmd, flush=True)
    subprocess.run(cmd, shell=True, check=True)

def preparar():
    BASE.mkdir(parents=True, exist_ok=True)
    if not COMFY.exists():
        sh(f"git clone --depth 1 https://github.com/comfyanonymous/ComfyUI {COMFY}")
        sh(f"git clone --depth 1 https://github.com/city96/ComfyUI-GGUF {COMFY}/custom_nodes/ComfyUI-GGUF")
        reqs = [l for l in (COMFY / "requirements.txt").read_text().splitlines()
                if l.strip() and not l.lower().startswith(("torch", "torchvision", "torchaudio"))]
        (BASE / "req.txt").write_text("\n".join(reqs))
        sh(f"{sys.executable} -m pip install -q -r {BASE}/req.txt -r {COMFY}/custom_nodes/ComfyUI-GGUF/requirements.txt huggingface_hub")
    from huggingface_hub import hf_hub_download
    for repo, archivo, carpeta, nombre in MODELOS:
        destino = COMFY / "models" / carpeta / (nombre or Path(archivo).name)
        if not destino.exists():
            destino.parent.mkdir(parents=True, exist_ok=True)
            os.symlink(hf_hub_download(repo, archivo, cache_dir=str(BASE / "hf")), destino)
    try:
        urllib.request.urlopen(URL + "/system_stats", timeout=3)
    except Exception:
        log = open(SALIDA / "comfy.log", "w")
        subprocess.Popen([sys.executable, "main.py", "--listen", "127.0.0.1", "--port", "8188"], cwd=COMFY,
                         env=dict(os.environ, CUDA_VISIBLE_DEVICES="0"), stdout=log, stderr=subprocess.STDOUT)
        for _ in range(180):
            try:
                urllib.request.urlopen(URL + "/system_stats", timeout=3)
                break
            except Exception:
                time.sleep(2)
        else:
            raise SystemExit("ComfyUI no arrancó: revisa /kaggle/working/comfy.log")

def subir(ruta):
    """Copia la imagen a la carpeta input de ComfyUI y devuelve su nombre."""
    nombre = f"{uuid.uuid4().hex[:8]}_{Path(ruta).name}"
    shutil.copy(ruta, COMFY / "input" / nombre)
    return nombre

def flujo(imagen, referencia=None):
    w = {
        "1": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": UNET}},
        "2": {"class_type": "CLIPLoaderGGUF", "inputs": {"clip_name": "Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf", "type": "qwen_image"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_vae.safetensors"}},
        "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "strength_model": 1.0,
              "lora_name": "Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors"}},
        "5": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["4", 0], "shift": 3.1}},
        "6": {"class_type": "CFGNorm", "inputs": {"model": ["5", 0], "strength": 1.0}},
        "7": {"class_type": "LoadImage", "inputs": {"image": imagen}},
        "8": {"class_type": "ImageScaleToTotalPixels", "inputs": {"image": ["7", 0], "upscale_method": "lanczos",
              "megapixels": MEGAPIXELES, "resolution_steps": 16}},
        "9": {"class_type": "TextEncodeQwenImageEditPlus", "inputs": {"clip": ["2", 0], "prompt": PROMPT, "vae": ["3", 0], "image1": ["8", 0]}},
        "10": {"class_type": "TextEncodeQwenImageEditPlus", "inputs": {"clip": ["2", 0], "prompt": NEGATIVO, "vae": ["3", 0], "image1": ["8", 0]}},
        "11": {"class_type": "FluxKontextMultiReferenceLatentMethod", "inputs": {"conditioning": ["9", 0], "reference_latents_method": "index_timestep_zero"}},
        "12": {"class_type": "FluxKontextMultiReferenceLatentMethod", "inputs": {"conditioning": ["10", 0], "reference_latents_method": "index_timestep_zero"}},
        "13": {"class_type": "VAEEncode", "inputs": {"pixels": ["8", 0], "vae": ["3", 0]}},
        "14": {"class_type": "KSampler", "inputs": {"model": ["6", 0], "seed": SEMILLA, "steps": 4, "cfg": 1.0,
               "sampler_name": "euler", "scheduler": "simple", "positive": ["11", 0], "negative": ["12", 0],
               "latent_image": ["13", 0], "denoise": 1.0}},
        "15": {"class_type": "VAEDecode", "inputs": {"samples": ["14", 0], "vae": ["3", 0]}},
        "16": {"class_type": "SaveImage", "inputs": {"images": ["15", 0], "filename_prefix": "render"}},
    }
    if referencia:  # segunda imagen: el estilo que quieres copiar
        w["17"] = {"class_type": "LoadImage", "inputs": {"image": referencia}}
        w["18"] = {"class_type": "ImageScaleToTotalPixels", "inputs": {"image": ["17", 0], "upscale_method": "lanczos",
                   "megapixels": MEGAPIXELES, "resolution_steps": 16}}
        w["9"]["inputs"]["image2"] = ["18", 0]
        w["10"]["inputs"]["image2"] = ["18", 0]
    return w

def render():
    preparar()
    w = flujo(subir(VISTA), subir(REFERENCIA) if REFERENCIA else None)
    t0 = time.time()
    pid = json.load(urllib.request.urlopen(urllib.request.Request(
        URL + "/prompt", data=json.dumps({"prompt": w}).encode(), headers={"Content-Type": "application/json"})))["prompt_id"]
    while True:
        h = json.load(urllib.request.urlopen(f"{URL}/history/{pid}"))
        if pid in h:
            break
        time.sleep(2)
    if h[pid].get("status", {}).get("status_str") == "error":
        raise SystemExit(json.dumps(h[pid]["status"], indent=1)[:3000])
    for img in h[pid]["outputs"]["16"]["images"]:
        origen = COMFY / "output" / img.get("subfolder", "") / img["filename"]
        shutil.copy(origen, SALIDA / img["filename"])
        print(f"Listo en {time.time() - t0:.0f} s → /kaggle/working/{img['filename']} (descárgalo en Output)")

render()
```

El render queda en **Output** (`/kaggle/working/render_00001_.png`). Para otro render cambia el `PROMPT` o la `SEMILLA`
y vuelve a correr la celda: los modelos ya están descargados.

## 4. Cómo escribir el prompt de materiales
- Empieza por lo que **no** debe cambiar: «Respeta exactamente los volúmenes, los muros, las ventanas y la cámara».
- Nombra cada material con su acabado: «aplanado de cal con textura de llana», «cancelería de aluminio negro mate».
- Di la luz: «luz de tarde suave», «día nublado», «noche con luz cálida interior».
- Si tu modelo trae líneas negras: «las líneas negras del modelo son aristas, no juntas».

## 5. La letra chica
| Límite | Qué significa |
|---|---|
| No llega a GPT Image | En el ranking de edición de Artificial Analysis, el mejor modelo abierto queda unos 80 puntos debajo. |
| Pesa casi 13 GB | Entra justo en la T4 de 16 GB. Si da «out of memory», usa `qwen-image-edit-2511-Q3_K_M.gguf` o baja `MEGAPIXELES`. |
| ~30 h de GPU a la semana | Cupo de Kaggle; no es una cifra oficial. |
| Primera vez lenta | Descarga unos 19 GB de modelos; luego cada render es de 4 pasos. |
| Revisa antes de entregar | Puede inventar detalles: compáralo con tu vista antes de mandarlo al cliente. |
| Licencia Apache 2.0 | Modelo, LoRA y codificador: puedes cobrar los renders. No uses Qwen-Image-2.1, que es solo para uso no comercial. |

Fuentes: [Qwen-Image-Edit-2511](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) · [GGUF de unsloth](https://huggingface.co/unsloth/Qwen-Image-Edit-2511-GGUF) · [LoRA Lightning](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning) · [ComfyUI-GGUF](https://github.com/city96/ComfyUI-GGUF) · [Ranking de edición, modelos abiertos](https://artificialanalysis.ai/image/leaderboard/editing/open-weights)

Hecho por @lumiereautomata.
