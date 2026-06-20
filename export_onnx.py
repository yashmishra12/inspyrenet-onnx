import argparse, torch
from transparent_background import Remover

p = argparse.ArgumentParser()
p.add_argument("--ckpt", default="ckpt_base.pth")
p.add_argument("--out", default="inspyrenet_base.onnx")
p.add_argument("--size", type=int, default=1024)
p.add_argument("--opset", type=int, default=17)
a = p.parse_args()

model = Remover(device="cpu", ckpt=a.ckpt).model.eval()
dummy = torch.randn(1, 3, a.size, a.size)
torch.onnx.export(
    model, dummy, a.out,
    input_names=["input"], output_names=["output"],
    opset_version=a.opset, do_constant_folding=True,
    dynamic_axes={"input": {0: "batch"}, "output": {0: "batch"}},
)
print("Exported", a.out)
