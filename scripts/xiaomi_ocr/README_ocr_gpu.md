# Xiaomi-OCR-0：CPU 预处理 + GPU OCR

适用当前电脑的 Ollama、RTX 3050 4GB，以及已下载的 BF16 模型。不会下载模型、修改系统环境变量或停止其他服务。

## 启动

在本文件所在目录打开 PowerShell，运行：

```powershell
$ocrPython = 'C:\Users\UserName\AppData\Local\Programs\Python\Python312\python.exe'
& $ocrPython -u .\start_gpu_ocr.py
```

当前机器实测 CUDA 后端在模型预热时报 `device kernel image is invalid`，所以新入口默认使用已验证的 Vulkan GPU 后端。这里会屏蔽 CUDA 并显式开启 Vulkan，RTX 3050 仍参与计算；这与旧入口同时屏蔽 CUDA、关闭 Vulkan 的纯 CPU 配置不同。复用已有模型目录；设置单请求、最多加载一个模型、模型闲置保留 30 分钟。日志保存在脚本旁边的 `runtime` 目录。

以后更新显卡驱动并完成兼容性验证后，可对没有服务占用的端口运行 `start_gpu_ocr.py --backend cuda`。现有 CUDA 错误尚不能仅凭日志确定根因，不承诺升级驱动就一定解决。

如果端口已有服务，会复用而不会强行重启；此时该服务原有的环境变量不会因运行启动器而改变。可用 `--port 11435` 启动独立服务，并为 OCR 命令指定同样的端口。

## 批量识别

也可以一条命令自动启动服务并识别指定页：

```powershell
.\Run-OCR.ps1 -Pdf 'D:\Work\临时区\力学-舒幼生.pdf' -Pages '11-13,20' -Output 'D:\Work\Problem-Solving-Book\舒幼生力学_做题本\ocr\gpu_pipeline'
```

或分别启动后执行 Python 入口：

```powershell
& $ocrPython -u .\ocr_pipeline.py `
  --pdf 'D:\Work\临时区\力学-舒幼生.pdf' `
  --pages '11-13,20' `
  --output 'D:\Work\Problem-Solving-Book\舒幼生力学_做题本\ocr\gpu_pipeline'
```

页码为 PDF 文件页码，从 1 开始。默认 region 模式、144 DPI、8192 上下文、每区域最多 4096 输出 token。

- CPU 用一个独立线程渲染后续页面，队列最多保留两张待识别页面；GPU 识别当前页面时可以同时准备下一页。
- 版面分析保留在官方 MCP 内，指定 CPU；版面分析不与另一页的版面分析并发，避免共享预测器冲突。当前版本只预取 PDF 渲染，不预取版面分析或区域裁剪。
- 调用已安装的官方 `ocr_image`，保留其提示词、图片准备、区域裁剪、公式/表格后处理；模型推理请求最多一个。
- 官方已安装传输函数默认固定为 32768 上下文；本入口仅在当前 Python 进程中绑定为 8192，避免仅改服务环境变量却无效。
- `.md`、`.json`、渲染 `.png`、错误记录均保存到指定的 `ocr` 目录。缓存包含 PDF SHA256、页码、模型、上下文、DPI 等信息；成功页可跳过。其他配置的现有结果不会被静默覆盖，请改用新的输出子目录。
- 上下文不足或输出截断会报错，不能作为成功结果。可减小题干区域，或用新输出子目录提高 `--num-ctx` / `--max-tokens` 后重试；提高上下文可能导致显存不足及 CPU 分担。

运行识别后检查：

```powershell
& 'C:\Users\UserName\AppData\Local\Programs\Ollama\ollama.exe' ps
nvidia-smi
```

`100% GPU` 指模型加载位置，并不是 GPU 利用率；CPU 仍负责渲染、版面检测和结果保存。GPU 启用与速度提升需以实测为准。本入口不会自动改写旧批处理脚本；后续批量工作请使用本入口。

## 当前电脑验证结果（2026-12-04）

- RTX 3050 Laptop GPU 4GB，驱动 546.33，Ollama 0.40.19。
- CUDA：26/26 层已放入 GPU，但预热时崩溃，报 `CUDA error: device kernel image is invalid`；未修改显卡驱动。
- Vulkan：服务确认使用 `Vulkan0 / NVIDIA GeForce RTX 3050 Laptop GPU`；`/api/ps` 返回模型 `size` 与 `size_vram` 相等，均为 1880778341 字节，上下文 8192。
- 原书《力学-舒幼生.pdf》第 11、12、13 个 PDF 页面，region 模式真实调用全部成功，Markdown 分别为 1086、1265、1314 字符；无输出截断错误。
- 每页版面分析加 OCR 耗时分别为 30.734、24.813、15.640 秒；不同页面内容不同，且前两次含不同程度的初始化开销，不能用于宣称速度提升倍数。
- 第 12、13 页按渲染预取流水线连续完成，总计 40.609 秒；第 11 页正确命中已有缓存。随后再次运行三页，均应命中缓存。
- GPU 识别时一次采样为约 82% 利用率、显存占用 3236MiB（含桌面和其他程序）。未作同条件 CPU 基线对照，也未对全部识别内容作逐字准确率评估。

当前会话没有原来 D 盘目录的写入权限，因此旧启动器及各做题本批处理脚本未覆盖。新文件可放在有写入权限的位置使用，路径在这台电脑上已配置；如需切换旧工作流，请改用这里提供的入口。无需重新下载模型或依赖。
