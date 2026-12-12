# ComfyUI Video Subtitle Remover 1.0.1

- 来源为 [维护仓库](https://github.com/allenflux/ComfyUI-Video-Subtitle-Remover/tree/fd0a5b4ed487749734cb44ffb8222e62865b1df4) 和对应 Pod 快照。节点源码、工作流以及 Apache-2.0 许可证随包。
- `VSRRemoveSubtitles` 和 `VSRRemoveWatermark` 的类 ID 和端口沿用现有工作流。可通过随包的本地模型目录执行，不触发下载。
- `detection=rectangle`、`method=OpenCV` 需要镜像提供 OpenCV，无需权重。自动检测还需要 ONNX Runtime 和 `V4/ch_det_fast/inference.onnx`。LaMa 和 STTN 需要各自的模型文件。
- 预装模型参考 [固定版本及 SHA-256 清单](https://github.com/allenflux/ComfyUI-Video-Subtitle-Remover-Models/tree/43085ac35785760c61957372444fcb70b11b3338)。该模型仓库在固定版本的 Git 内容约 277 MB，带来源和校验清单，未发现独立模型授权文件。模型作为离线镜像资源单独准备，例如设置 `VSR_MODELS_DIR=/opt/comfyui/models/video-subtitle-remover-models` 后启动服务。LaMa 合并分片需要模型目录可写，可在制作镜像时预先合并。
- 预分配检查覆盖矩形和遮罩、OCR 批遮罩和输出遮罩、克隆完整帧批次，以及修改区域的转换和工作缓冲区。模型内部的分配和实机峰值仍待目标环境验收。

- 两个节点的 `comfy-nodes.json` 从断网 Linux x86_64 ComfyUI CPU 容器实测生成。

## CPU guard compatibility 1.0.2

The package uses ComfyUI’s allocation preflight when available. If the ComfyUI version only exposes available memory, the CPU preflight uses `model_management.get_free_memory(cpu)` and keeps a 10% margin. The cached target image reports available memory within the container’s cgroup limit.
