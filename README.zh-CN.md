<p align="center"><img src="docs/img/capa.png" alt="Lunet，带旋钮编码器的 45 键分体机械键盘" width="100%"></p>

<p align="center"><b>一把分成两半的键盘：45 个按键、一个旋钮、一块主控，中间一根网线。</b></p>

<p align="center">没有屏幕，没有电池，也没有灯光秀。只是一把好用、开源、容易改键的键盘，另有巴西 ABNT2 版本。</p>

<p align="center"><a href="README.md">English</a> · <a href="README.pt-BR.md">Português</a> · <b>简体中文</b></p>

<p align="center">
  <a href="https://github.com/gqat/lunet/actions/workflows/firmware.yml"><img src="https://github.com/gqat/lunet/actions/workflows/firmware.yml/badge.svg" alt="固件构建"></a>
  <img src="https://img.shields.io/badge/KiCad-10-1b1d24" alt="KiCad 10">
  <img src="https://img.shields.io/badge/QMK-VIA-1b1d24" alt="QMK 与 VIA">
  <img src="https://img.shields.io/badge/hardware-CERN--OHL--P--2.0-1b1d24" alt="CERN-OHL-P 2.0">
</p>

> [!IMPORTANT]
> **rev 4.0 尚未打样制造。** 该设计已通过 ERC、DRC 及矩阵仿真，但目前还没有实物原型，页面中的图片均为渲染图。批量下单前请对照 PCB 核对元器件。

## 为什么选择 Lunet

- **只留用得上的。** 字母在该在的位置，音量在旋钮上，Print Screen 有自己的按键。对打字没有帮助的东西都去掉了。
- **焊多少由你决定。** 可以让工厂贴好所有贴片元件和二极管，也可以用普通直插二极管全部手工焊接。
- **一块主控，一根普通网线。** 只需烧录一次固件，插头带锁扣，线缆带保险丝和 ESD 保护。
- **先试后买。** 打印[纸质模板](docs/layout-1-1.pdf)，把手放上去，再[在 Vial 里随意改键](#没有键盘也能试)。不花一分钱。
- **一切公开。** 每个元件都有[理由](docs/design-decisions.md)（英文），每次修改都要通过模拟左右两半的测试。

## 概览

| | |
|---|---|
| **按键** | 45 个：每侧 3×6 加 3 个拇指键，左手内侧 2 个，右手内侧 1 个，位于旋钮上方 |
| **旋钮编码器** | 右手配备带按压开关的 EC11：默认控制音量与静音，支持按层自定义 |
| **轴体** | MX 轴，19.05 mm 间距，热插拔 |
| **主控** | 1 块 RP2040-Zero，仅左手 |
| **互联方式** | 8 芯直通网线（RJ45） |
| **PCB** | 正反通用，2 层板，134.1 × 100.2 mm |
| **固件** | QMK，支持 VIA，另有巴西 ABNT2 版本 |
| **外壳** | 3D 打印，每侧通过 7 颗 M2 螺丝固定，其中 4 颗同时压住定位板 |

<p align="center"><img src="docs/img/render-hero.jpg" alt="Lunet，带旋钮编码器的 45 键分体机械键盘" width="100%"></p>

<p align="center"><img src="docs/img/render-use.gif" alt="按键触发与旋钮编码器旋转演示" width="80%"></p>

## 设计

Lunet 诞生于对 14 款分体键盘的横向对比，尺寸取自各项目公开的源文件，没有源文件的则取自 [Split Keyboard Compare](https://github.com/jhelvy/splitKbCompare)。每项设计取舍都有明确出处：

| 设计取舍 | 参考项目 |
|---|---|
| 阶梯式外轮廓、直角拐角与额外内侧按键 | [Corne](https://github.com/foostan/crkbd) |
| 单主控、RJ45 互联与正反通用 PCB | [Cheapino](https://github.com/tompi/cheapino) |
| 较大幅度的列错位与紧贴键位的 PCB 外形 | [Temper](https://github.com/raeedcho/temper)、Cheapino |
| 带按压功能的旋钮编码器 | [Sofle](https://github.com/josefadamcik/SofleKeyboard) |
| 组装前可打印试手的 1:1 纸模 | [Kyria](https://github.com/splitkb/kyria) |

| | Corne v4.1（Cherry） | Cheapino v2 | **Lunet** |
|---|---|---|---|
| 按键数 | 42，最多 46 | 36 | **45** |
| 旋钮编码器 | 可选，最多 4 个 | 1 个 | **1 个** |
| 显示屏 | 左右各可选装 OLED | 板上没有 | **没有** |
| 列错位，从小指列至内侧列（mm） | 7.2 / 2.4 / 0 / 2.4 / 4.8 | 16.4 / 6.4 / 0 / 6.4 / 8.9 | **15 / 6 / 0 / 6 / 9** |
| 主控 | 2 颗 RP2040，在板上 | 1 块 RP2040-Zero | **1 块 RP2040-Zero** |
| 互联接口 | TRRS | RJ45 | **RJ45** |
| PCB | 左右分板 | 正反通用 | **正反通用** |
| 右手扫描方案 | 独立主控 | 双工矩阵 | **74HC138 译码器，每个按键一颗二极管** |
| 焊接 | 按工厂贴装设计（仓库提供 JLCPCB 文件）；手工只需焊可选的旋钮和显示屏 | 手工：二极管（贴片或直插）、主控模块、旋钮、RJ45、跳线，以及轴体或轴座 | **任选：全部贴片元件（含按键二极管）可由工厂贴装（提供 JLCPCB 文件）或手工焊接；主控模块、旋钮、RJ45、跳线，以及轴座或轴体需手工焊接** |
| 互联线缆保护 | 无（ESD 器件在 USB 上） | 板上没有 | **自恢复保险丝与 ESD 阵列** |
| 免编译改键 | VIA 与 Vial | Vial | **VIA 或 Vial** |

其他项目的数据来自 Corne 的[仓库](https://github.com/foostan/crkbd)、[v4 组装指南](https://github.com/foostan/crkbd/blob/main/docs/corne-cherry/v4/buildguide_en.md)和[固件页面](https://github.com/foostan/crkbd/blob/main/docs/firmware/rev4/firmware_en.md)，以及 Cheapino 的[仓库](https://github.com/tompi/cheapino)和 [v2 组装指南](https://tompi.github.io/cheapino/doc/buildguide_v2.html)（2026 年 12 月查阅）。显示屏、保护器件和列错位读自各项目的 KiCad PCB 文件。

以下情况请选别的键盘：不想焊接；想要经过实际使用验证的设计（Lunet 还没有原型）；想要矮轴（Corne 有 [Choc 版本](https://github.com/foostan/crkbd/blob/main/docs/corne-chocolate/v4/buildguide_en.md)）；或需要无线（Lunet 仅支持有线）。

**为什么用网线？** 因为它不折腾就能把事办好。其他方案也认真比较过：

| 线缆 | 优点 | 缺点 |
|---|---|---|
| **网线（RJ45）** | 8 根芯线，带卡扣，便宜，好焊。右手侧只需一颗译码器 | 接口大，而且看着像以太网，其实不是 |
| **耳机线（TRRS）** | 小巧，在分体键盘上很常见 | 只有 4 根芯线，右手侧需要更多电路。插入时触点会互相短接：通电插拔可能[损坏元件](https://docs.splitkb.com/hc/en-us/articles/360013290200) |
| **USB-C** | 小巧、好看，人人都有线 | 右手侧同样需要更多电路，引脚间距只有 0.5 mm，还容易让人把错的那一半插到充电器上 |

如果电路板只由工厂贴装，USB-C 会是不错的选择。在家手工焊接，网线胜出。为保险起见，插拔网线前请先断开 USB。

**为什么使用 74HC138？** 一根网线有 8 根芯线，而右手侧需要 7 列按键、3 行以及旋钮编码器。Lunet 用 3 根线选择列、3 根线回传行信号、2 根线给译码器供电；旋钮编码器直接占用第 8 列，无需额外芯线。

旋钮上方的按键也没有占用芯线：它把整整一行接到 GND，由固件识别这个特征。代价很小：按住它时，右手最下面一行、内侧拇指键和旋钮按键保持原来的状态。

<p align="center"><img src="docs/img/render-explode.gif" alt="爆炸图：键帽、轴体、定位板、PCB 与底壳" width="80%"></p>

## 固件

![键位图](docs/img/keymap.svg)

外侧列左手为 Tab、Ctrl、Shift，右手为 `[`、`'`、Shift。电脑设为 ABNT2 时，`[`、`'`、`;` 变为 `´`、`~`、`ç`，重音符号全部在基础层。

**主键行修饰键（home row mods）。** 轻按 `A S D F` 或 `J K L ;` 输入字母，按住则是修饰键：

| 按键 | `A` / `;` | `S` / `L` | `D` / `K` | `F` / `J` |
|---|---|---|---|---|
| 按住 | Win | Alt | Ctrl | Shift |

按住 200 ms，或按住后敲另一只手上的键。要配合同一只手上的键，请先等满 200 ms。快速打字过程中，Win、Alt、Ctrl 会按字母输出：按住前稍停一下（120 ms）。Shift 不需要停顿。

**层。** 按住拇指键：

| 按住 | 层 | 内容 |
|---|---|---|
| Space | NAV | 方向键、Home/End、翻页、媒体、鼠标、复制与粘贴 |
| Enter | NUM | 右手数字，左手符号 |
| Win | FUN | F1 至 F12、按键测试、旋钮类型和刷机模式 |

请从[最新版本](https://github.com/gqat/lunet/releases/latest)下载 `.uf2` 固件文件。烧录时按住 **BOOT** 键的同时插入 USB，再将文件复制到 `RPI-RP2` 磁盘即可。

| 版本 | 适用 |
|---|---|
| `default` | 电脑使用美式布局，可在 [VIA](https://usevia.app) 中编辑 |
| `vial` | 同上，可在 [Vial](https://get.vial.today) 中编辑，无需额外文件 |
| `abnt2` | 电脑使用葡萄牙语（巴西 ABNT2）布局：NUM 层符号与 `/` 输出正确，`"`、`'` 和 `;` 位于 NUM 层外侧列。可在 VIA 中编辑 |

从键盘进入刷机模式：按住 **Win + Q** 2 秒。短按无效。

**各层旋钮编码器功能**

| 层 | 旋转 | 按下 |
|---|---|---|
| Base | 音量 | 静音 |
| NAV | 页面滚动 | 鼠标中键 |
| NUM | 切换标签页 | 静音 |
| FUN | 屏幕亮度 | 静音 |

EC11 有两种类型。如果音量每两格才变化一次，请在 VIA 的 *Encoder* 菜单中选择 *30 (15 pulses)*，或按住 **Win** 再按 **T**，或在 `config.h` 中将 `LUNET_ENCODER_30` 设为 `1`。

如需免编译修改任意键位或旋钮功能，请使用 `vial` 版本配合 Vial；另外两个版本请打开 [VIA](https://usevia.app)，并在 *Design* 选项卡中加载 [`lunet-via.json`](firmware/lunet-via.json)。

### 没有键盘也能试

<p align="center"><img src="docs/img/vial.png" alt="在 Vial 中打开的 Lunet：上方是按键，下方是功能" width="90%"></p>

这就是 Vial 里的 Lunet。没有键盘，你也能打开同样的画面：

1. 安装 [Vial](https://get.vial.today)，下载 [`vial.json`](firmware/qmk/lunet/keymaps/vial/vial.json) 和 [`lunet.vil`](firmware/lunet.vil)。
2. 在 **File → Load dummy JSON...** 中打开 `vial.json`，键盘图就会出现，名称是通用的 *[Dummy Keyboard]*。
3. 在 **File → Load saved layout...** 中打开 `lunet.vil`，显示出厂键位。
4. 点一个按键，再在下方选择新功能。上方的数字是各层。
5. 满意了？**File → Save current layout...** 会把一切存成文件，以后可以载入真正的键盘。

插上刷了 `vial` 固件的 Lunet 后，第 2、3、5 步都不需要：它会自动出现，每次修改立即生效。

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```

## PCB

| 左手顶面 | 右手顶面 |
|---|---|
| ![PCB，F 面](docs/img/pcb-left.png) | ![PCB，B 面](docs/img/pcb-right.png) |

- [Gerber 文件](hardware/fabrication/lunet-gerbers.zip)：2 层板，1.6 mm 板厚，哑光黑阻焊
- [贴片物料清单与坐标文件](hardware/fabrication)：左右各一份，用于工厂贴片，元件已选定且全部位于同一面（尚未实际下单验证）
- 在浏览器中直接查看 PCB，无需安装软件：[kicanvas.org](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)
- [原理图 PDF](docs/schematic.pdf)
- [1:1 打印纸模](docs/layout-1-1.pdf)
- [外壳文件（STL）](case/stl)

## 组装

1. 按 100% 比例打印 1:1 纸模并试放手位。
2. 下单打板，并按[物料清单（BOM）](docs/bom.csv)备齐元器件。
3. 按照[组装指南](docs/assembly.zh-CN.md)逐步操作。顺序很关键：RP2040-Zero 位于内侧两颗按键正下方。
4. 烧录固件，并用一根**直通**网线连接左右两半。

> [!CAUTION]
> Lunet 上的 RJ45 接口**不是以太网接口**。切勿将其插入路由器、交换机或墙面网口。

<details>
<summary><b>预估成本</b></summary>

按 2026 年 12 月巴西本地零售价计算，汇率 1 美元 = R$ 5.66。单把键盘：

| 项目 | R$ | US$ |
|---|---:|---:|
| 轴体，2 套 | 149.86 | 26.48 |
| XDA 高度 PBT 键帽 | 61.76 | 10.91 |
| 热插拔轴座 | 42.00 | 7.42 |
| RP2040-Zero | 34.44 | 6.08 |
| 旋钮编码器及旋钮帽（直径不超过 14 mm） | 20.00 | 3.53 |
| 接插件、半导体器件、保护器件、网线及螺丝 | 66.00 | 11.66 |
| 外壳耗材（约 122 g） | 13.00 | 2.30 |
| 巴西境内运费 | 40.00 | 7.07 |
| 5 片 PCB，含运费与税费 | 177 至 283 | 31 至 50 |
| **合计，一把键盘** | **604 至 710** | **107 至 125** |
| **用同一批 PCB 组装两把时，每把** | **516 至 569** | **91 至 101** |

每把键盘用 5 片中的 2 片，一批板子可装两把并剩 1 片。两把的单价把 PCB 费用对半分摊，其余各项（含运费）按每把各计一次。以上均按手工焊接计算：工厂贴片需要左右两半分别下单，各有自己的 PCB 与贴片费用。[物料清单（BOM）](docs/bom.csv)中区分了实查价格与估算项。

</details>

## 验证

- ERC、DRC 以及原理图与 PCB 一致性检查均无报错、无悬空未连网络。
- 测试程序直接解析 KiCad 网表，对左右两半、互联线缆和译码器进行仿真，并运行实际的 `matrix.c`：共 195,488 种情况，覆盖 1 至 4 个触点的全部组合，以及 Print Screen 与其他每个按键的组合，无鬼键。
- `tools/check_fit.py` 检查每一半是否有裸露焊盘位于金属外壳下方，焊点位于轴体下方，或外壳螺柱碰到焊点；共用 PCB 时 DRC 无法发现这些问题。
- 每次修改硬件，GitHub 都会重复上述检查；每次修改固件，都会重新编译并测试。

## 仓库结构

| 目录 | 内容 |
|---|---|
| [`hardware/`](hardware) | KiCad 10 工程、Gerber 文件与封装库 |
| [`firmware/`](firmware) | QMK 键盘、VIA 定义与矩阵测试 |
| [`case/`](case) | 参数化外壳模型与 STL 文件 |
| [`docs/`](docs) | 组装指南、物料清单、原理图与 1:1 纸模 |
| [`CHANGELOG.md`](CHANGELOG.md) | 各版本的变更（英文） |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | 如何提交组装报告或参与改进（英文） |
| [`tools/`](tools) | 基于 [`design.py`](tools/design.py) 生成全部文件的脚本 |

[`lunet.pretty`](hardware/lib/lunet.pretty) 封装库可直接复用于其他键盘项目，包含正反通用热插拔 MX 轴体封装、Choc V1、键帽参考框、旋钮编码器、RP2040-Zero 及正反通用 RJ45 封装。

## 致谢与许可

由 Gabriel Pereira 设计。灵感源自 foostan 的 [Corne](https://github.com/foostan/crkbd) 与 tompi 的 [Cheapino](https://github.com/tompi/cheapino)（正反面共用 RJ45 开孔的思路即来自后者）。轴体 3D 模型来自 [kiswitch](https://github.com/kiswitch/kiswitch)，采用 CC BY-SA 4.0 许可。

硬件采用 [CERN-OHL-P v2](LICENSE) 许可。固件采用 [GPL-2.0-or-later](firmware/LICENSE) 许可。
