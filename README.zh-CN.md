# Lunet

一把 45 键分体键盘，带旋钮。左手的一块 RP2040-Zero 通过网线控制左右两半。

没有屏幕，没有电池，没有灯光。只管打字。

[English](README.md) · [Português](README.pt-BR.md) · **简体中文**

![灰色背景上的 Lunet 左右两半，由一根黄色网线相连](docs/img/hero.jpg)

> [!IMPORTANT]
> 目前还没有人组装过 Lunet。rev 4.0 已通过电气、机械和固件检查，本页图片均为根据真实设计文件制作的渲染图。现在下单打板，你组装的就是第一批。[欢迎告诉我们结果](https://github.com/gqat/lunet/issues/new?template=build-report.yml)。

[组装指南](docs/assembly.zh-CN.md) · [Gerber](hardware/fabrication/lunet-gerbers.zip) · [物料清单](docs/bom.csv) · [固件](https://github.com/gqat/lunet/releases/latest) · [外壳](case/stl) · [原理图](docs/schematic.pdf) · [在浏览器中查看 PCB](https://kicanvas.org/?github=https%3A%2F%2Fgithub.com%2Fgqat%2Flunet%2Fblob%2Fmain%2Fhardware%2Flunet.kicad_pcb)

## 布局

![俯视图。每一半宽 140 mm，深 107 mm。从最外侧列到食指内侧列，按键分别比中指列低 15、15、6、0、6、9 mm。键距 19.05 mm](docs/img/layout.jpg)

每一半尺寸为 140 × 107 mm，有三行六列按键和三颗拇指键。左手内侧多两颗按键，右手在同一位置放 Print Screen 键和旋钮。各列按手指长度错开：中指列比小指列高 15 mm。

购买任何东西之前，可以按 100% 比例打印[纸模](docs/layout-1-1.pdf)，把手放上去试试。

| | |
|---|---|
| 轴体 | MX，热插拔轴座，键距 19.05 mm |
| 旋钮 | 可按压的 EC11 编码器：默认为音量与静音，可自行修改。旋钮帽直径不超过 14 mm |
| 外壳 | 3D 打印，每侧 7 颗 M2 螺丝。可选 10° 倾角垫块让左右两半向外倾斜，凹槽可装 56 mm MagSafe 类磁吸环，用于固定在手机磁吸支架上 |
| 固件 | QMK，支持 VIA 或 Vial |
| 成本 | 手工焊接一把约 107 至 125 美元，含轴体和键帽，按 2026 年 12 月巴西零售价计算（[明细](docs/assembly.zh-CN.md#预估成本)） |

![右手的 Print Screen 键、旋钮和网线](docs/img/corner.jpg)

旋钮上方曾经有一块显示屏。几周之后就没人再看它了，所以最好的位置留给了一颗按键。

## 左右两半共用一块 PCB

![同一块 PCB 的两面：左手与右手](docs/img/boards.jpg)

PCB 正反通用：翻过来就是另一半。常见的起订量是 5 片，可以做两把键盘，还剩一片。

所有贴片元件（包括按键二极管）都在同一面，因此可以交给工厂贴片。也可以手工焊接，按键二极管还可以使用普通直插型号。[JLCPCB 所需文件](hardware/fabrication)已备好，但尚未实际下单验证。左右两半的元件不同，工厂贴片需要分两次下单。

## 键位

![基础层。按键上的小字是按住时的功能](docs/img/keymap.svg)

轻按 `A` 输入字母 A，按住则为 Win。拇指键可打开三个层：方向键与鼠标、数字与符号、F 功能键。

| 文件 | 适用的电脑键盘布局 |
|---|---|
| `lunet_vial.uf2` | 美式布局，用 [Vial](https://get.vial.today) 改键 |
| `lunet_default.uf2` | 美式布局，用 [VIA](https://usevia.app) 改键 |
| `lunet_abnt2.uf2` | 巴西 ABNT2 布局，用 VIA 改键 |

各层、旋钮和按键测试的说明见[固件手册](docs/firmware.zh-CN.md)。

## 没有键盘也能试

![在 Vial 中打开的 Lunet：上方是按键，下方是功能](docs/img/vial.png)

这就是 Vial 里的 Lunet。没有键盘，你也能打开同样的画面：

1. 安装 [Vial](https://get.vial.today)，下载 [`vial.json`](firmware/qmk/lunet/keymaps/vial/vial.json) 和 [`lunet.vil`](firmware/lunet.vil)。
2. 在 **File → Load dummy JSON...** 中打开 `vial.json`，键盘图就会出现，名称是通用的 *[Dummy Keyboard]*。
3. 在 **File → Load saved layout...** 中打开 `lunet.vil`，显示出厂键位。
4. 点一个按键，再在下方选择新功能。上方的数字是各层。
5. 满意了？**File → Save current layout...** 会把一切存成文件，以后可以载入真正的键盘。

插上刷了 `vial` 固件的 Lunet 后，第 2、3、5 步都不需要：它会自动出现，每次修改立即生效。

## 动手组装

![拆开的左手：键帽、轴体、定位板、PCB、主控和外壳](docs/img/exploded.jpg)

1. 打印纸模，确认布局适合你的手。
2. 下单打板，并备齐[元件](docs/bom.csv)。
3. 打印[外壳](case/stl)。
4. 按照[组装指南](docs/assembly.zh-CN.md)操作。顺序很重要：主控位于两颗内侧按键下方。
5. 把固件复制到主控，再用直通网线（最常见的那种，两端水晶头的线序相同）连接两半。

> [!CAUTION]
> 接口与以太网相同，但这不是以太网。切勿将任何一半插入路由器、交换机或墙面网口。

## 为什么用网线

因为它不折腾就能把事办好。其他方案也认真比较过：

| 线缆 | 优点 | 缺点 |
|---|---|---|
| **网线（RJ45）** | 8 根芯线，带卡扣，便宜，好焊。右手侧只需一颗译码器 | 接口大，而且看着像以太网，其实不是 |
| **耳机线（TRRS）** | 小巧，在分体键盘上很常见 | 只有 4 根芯线，右手侧需要更多电路。插入时触点会互相短接：通电插拔可能[损坏元件](https://docs.splitkb.com/hc/en-us/articles/360013290200) |
| **USB-C** | 小巧、好看，人人都有线 | 右手侧同样需要更多电路，引脚间距只有 0.5 mm，还容易让人把错的那一半插到充电器上 |

如果电路板只由工厂贴装，USB-C 会是不错的选择。在家手工焊接，网线胜出。为保险起见，插拔网线前请先断开 USB。

## Lunet、Corne 还是 Cheapino

| | Corne v4.1 | Cheapino v2 | Lunet |
|---|---|---|---|
| 按键 | 42 至 46 | 36 | 45 |
| 中指列高出小指列 | 7.2 mm | 16.4 mm | 15 mm |
| 主控 | 2 | 1 | 1 |
| 线缆 | TRRS | RJ45 | RJ45，带保险丝和 ESD 保护 |
| 矮轴版本 | 有 | 无 | 无 |
| 已有人组装使用 | 多年 | 是 | 尚无 |

如果你想要久经验证、矮轴或几乎不用焊接的键盘，请选 Corne。Lunet 没有无线版本。[完整对比](docs/comparison.zh-CN.md)列有数据来源，[设计决策](docs/design-decisions.md)（英文）说明了每个元件的理由。

## 仓库内容

| | |
|---|---|
| [`hardware`](hardware) | KiCad 10 工程、Gerber、工厂贴片文件，以及可复用的[封装库](hardware/lib/lunet.pretty) |
| [`firmware`](firmware) | QMK 键盘及其测试，可模拟左右两半、网线和 30 多种装配故障 |
| [`case`](case) | 参数化模型与 STL 文件 |
| [`tools`](tools) | 由 [`design.py`](tools/design.py) 生成 PCB、外壳和本页图片的脚本 |

各版本的变更见[更新日志](CHANGELOG.md)（英文）。想参与的话，请阅读[贡献指南](CONTRIBUTING.md)（英文）。

## 致谢

由 Gabriel Pereira 设计。轮廓和内侧按键来自 foostan 的 [Corne](https://github.com/foostan/crkbd)。单主控、网线互联以及正反面共用的接口开孔来自 tompi 的 [Cheapino](https://github.com/tompi/cheapino)。渲染图中的轴体模型来自 [kiswitch](https://github.com/kiswitch/kiswitch)，CC BY-SA 4.0。

硬件：[CERN-OHL-P v2](LICENSE)。固件：[GPL-2.0-or-later](firmware/LICENSE)。
