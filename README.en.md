# Video Subtitle Remover

[简体中文](README.md) · English

## About

Remove burned-in subtitles or watermarks from video. Separate nodes let you select the region and inspect the resulting frames.

**Features**

- Adjustable margins around burned-in subtitles with `padding`
- Restored frames and matching masks as separate outputs
- Watermark selection by mask or bounding box

<details>
<summary>Supported options for common parameters</summary>

- [VSR Remove Subtitles](#node-1) · `method`  
  `LaMa` · `STTN` · `OpenCV`

</details>

<a name="catalog"></a>

[Browse all 2 nodes and wiring diagrams](#ports)

## Examples

<details>
<summary>Remove burned-in subtitles</summary>

1. Load frames with burned-in captions.
2. Mark the subtitle region.
3. Choose an inpainting method.
4. Preview the mask and restored frames.

Nodes · [VSR Remove Subtitles](#node-1)

![Remove burned-in subtitles (Chinese diagram)](docs-cn/art/workflow.svg)

![VSR Remove Subtitles wiring diagram](docs-cn/art/node-001.svg)

</details>

<details>
<summary>Inpaint a rectangular subtitle region</summary>

Inpaint a rectangle with `OpenCV` using `0.25` for both coordinates and dimensions, plus `2` pixels of padding.

Example node · [VSR Remove Subtitles](#node-1)

![Inpaint a rectangular subtitle region](docs-cn/art/node-001.svg)

</details>

## ComfyUI workflow

[Inpaint a rectangular subtitle region · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/101-opencv-inpaint.json)

The preview should measure `96 × 64` pixels.

[Restore areas covered by subtitles with LaMa · JSON](workflows/text_watermark_removal.json) · [Clean up subtitles and a corner overlay separately · JSON](workflows/video_cleanup.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-video-subtitle-remover@1.0.3 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `VSR Remove Subtitles`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

<a name="ports"></a>

## Parameters and wiring

<a name="node-1"></a>

<details>
<summary>VSR Remove Subtitles</summary>

Workflow ID `VSRRemoveSubtitles` · Menu `video/video-subtitle-remover`

![VSR Remove Subtitles · wiring diagram](docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `LaMa` / `STTN` / `OpenCV` |
| Required | `detection` | `COMBO` | Dropdown |
| Required | `x` | `FLOAT` | 0.0 to 1.0 |
| Required | `y` | `FLOAT` | 0.0 to 1.0 |
| Required | `width` | `FLOAT` | 0.0 to 1.0 |
| Required | `height` | `FLOAT` | 0.0 to 1.0 |
| Required | `padding` | `INT` | 0 to 128 |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

</details>

<a name="node-2"></a>

<details>
<summary>VSR Remove Watermark</summary>

Workflow ID `VSRRemoveWatermark` · Menu `video/video-subtitle-remover`

![VSR Remove Watermark · wiring diagram](docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `LaMa` / `STTN` / `OpenCV` |
| Required | `x` | `FLOAT` | 0.0 to 1.0 |
| Required | `y` | `FLOAT` | 0.0 to 1.0 |
| Required | `width` | `FLOAT` | 0.0 to 1.0 |
| Required | `height` | `FLOAT` | 0.0 to 1.0 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `images` | `IMAGE` | Image batch |

</details>

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
