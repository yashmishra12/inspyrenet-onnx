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

## Reproduce

The ONNX file is produced by `export_onnx.py` from the upstream MIT checkpoint:

```bash
python3 -m venv ~/onnx-export && source ~/onnx-export/bin/activate
pip install --upgrade pip
pip install "torch==2.3.0" "torchvision==0.18.0" transparent-background onnx numpy Pillow

# Source weights: ckpt_base.pth from transparent-background release 1.2.12
curl -fSL -o ckpt_base.pth \
  https://github.com/plemeri/transparent-background/releases/download/1.2.12/ckpt_base.pth
echo "0a6fe2a73ab0532d6d0b8d82849a9760a226df719e3063d09b4149ece6f80fcd  ckpt_base.pth" | sha256sum -c -

python export_onnx.py --ckpt ckpt_base.pth --out inspyrenet_base.onnx
sha256sum inspyrenet_base.onnx
```

The ONNX asset published in this repo's releases has sha256
`31b7b16a77407d0c4a0d00c6c0e2790a53dacf8c0baf0eaa8ab0cc094951d016`. A fresh
re-export may differ slightly depending on environment; the weights are unchanged.
