# 对比与设计来源

[English](comparison.md) · [Português](comparison.pt-BR.md) · **简体中文**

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
| 显示屏 | 左右各可选装 OLED | 板上没有 | **无** |
| 列错位，从小指列至内侧列（mm） | 7.2 / 2.4 / 0 / 2.4 / 4.8 | 16.4 / 6.4 / 0 / 6.4 / 8.9 | **15 / 6 / 0 / 6 / 9** |
| 主控 | 2 颗 RP2040，在板上 | 1 块 RP2040-Zero | **1 块 RP2040-Zero** |
| 互联接口 | TRRS | RJ45 | **RJ45** |
| PCB | 左右分板 | 正反通用 | **正反通用** |
| 右手扫描方案 | 独立主控 | 双工矩阵 | **74HC138 译码器，每个按键一颗二极管** |
| 焊接 | 按工厂贴装设计（仓库提供 JLCPCB 文件）；手工只需焊可选的旋钮和显示屏 | 手工：二极管（贴片或直插）、主控模块、旋钮、RJ45、跳线，以及轴体或轴座 | **任选：全部贴片元件（含按键二极管）可由工厂贴装（提供 JLCPCB 文件）或手工焊接；主控模块、旋钮、RJ45、跳线，以及轴座或轴体需手工焊接** |
| 互联线缆保护 | 无（ESD 器件在 USB 上） | 板上没有 | **自恢复保险丝与 ESD 阵列** |
| 查找装配故障 | 组装指南未涉及 | 在 Vial 中逐键测试 | **自检指出需要检查的元件** |
| 免编译改键 | VIA 与 Vial | Vial | **VIA 或 Vial** |

其他项目的数据来自 Corne 的[仓库](https://github.com/foostan/crkbd)、[v4 组装指南](https://github.com/foostan/crkbd/blob/main/docs/corne-cherry/v4/buildguide_en.md)和[固件页面](https://github.com/foostan/crkbd/blob/main/docs/firmware/rev4/firmware_en.md)，以及 Cheapino 的[仓库](https://github.com/tompi/cheapino)和 [v2 组装指南](https://tompi.github.io/cheapino/doc/buildguide_v2.html)（2026 年 12 月查阅）。显示屏、保护器件和列错位取自各项目的 KiCad PCB 文件。

以下情况请选别的键盘：想要完全不需要焊接的键盘；想要经过实际使用验证的设计（Lunet 还没有原型）；想要矮轴（Corne 有 [Choc 版本](https://github.com/foostan/crkbd/blob/main/docs/corne-chocolate/v4/buildguide_en.md)）；或需要无线（Lunet 仅支持有线）。

**为什么使用 74HC138？** 一根网线有 8 根芯线，而右手侧需要 7 列按键、3 行以及旋钮编码器。Lunet 用 3 根线选择列、3 根线回传行信号、2 根线给译码器供电；旋钮编码器直接占用第 8 列，无需额外芯线。

旋钮上方的按键也没有占用芯线：它把整整一行接到 GND，由固件识别这个特征。代价很小：按住它时，右手最下面一行、内侧拇指键和旋钮按键保持原来的状态。

## 测试覆盖范围

- ERC、DRC 以及原理图与 PCB 一致性检查均无报错、无悬空未连网络。
- 测试程序直接解析 KiCad 网表，对左右两半、互联线缆和译码器进行仿真，并运行实际的 `matrix.c`：共 195,488 种情况，覆盖 1 至 4 个触点的全部组合，以及 Print Screen 与其他每个按键的组合，无鬼键。
- 自检功能通过 30 多种模拟装配故障验证，每一种都必须指出正确的元件。
- `tools/check_fit.py` 检查每一半是否有裸露焊盘位于金属壳体（RJ45、编码器）下方，焊点位于轴体下方，或外壳螺柱碰到焊点；共用 PCB 时 DRC 无法发现这些问题。
- 每次修改硬件，GitHub 都会运行 PCB 检查；每次修改固件，都会重新编译并测试。
