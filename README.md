# inspyrenet-onnx

ONNX export of the **InSPyReNet** "base" salient-object-detection model, used for
background removal.

- **Model / weights:** InSPyReNet — https://github.com/plemeri/InSPyReNet (MIT License).
- **Source weights:** the released `ckpt_base.pth` (tag `1.2.12` of
  `transparent-background`), re-serialized to ONNX. **Weights are unmodified.**
- **Export:** `torch.onnx.export`, opset 17.
- **License:** MIT — retained from upstream InSPyReNet (see `LICENSE`).

This repository only re-packages the upstream MIT model in ONNX format and adds
no new model training or weight modification.
