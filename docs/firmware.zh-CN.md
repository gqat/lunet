# 固件手册

[English](firmware.md) · [Português](firmware.pt-BR.md) · **简体中文**

## 烧录与改键

请从[最新版本](https://github.com/gqat/lunet/releases/latest)下载 `.uf2` 固件文件。烧录时按住 **BOOT** 键的同时插入 USB，再将文件复制到 `RPI-RP2` 磁盘即可。

| 版本 | 适用 |
|---|---|
| `default` | 电脑使用美式布局，可在 [VIA](https://usevia.app) 中编辑 |
| `vial` | 同上，可在 [Vial](https://get.vial.today) 中编辑，无需额外文件 |
| `abnt2` | 电脑使用葡萄牙语（巴西 ABNT2）布局：NUM 层符号与 `/` 输出正确，`"`、`'` 和 `;` 位于 NUM 层外侧列。可在 VIA 中编辑 |

从键盘进入刷机模式：按住 **Win + Q** 2 秒。短按无效。

如需免编译修改任意键位或旋钮功能，请使用 `vial` 版本配合 Vial；另外两个版本请打开 [VIA](https://usevia.app)，并在 *Design* 选项卡中加载 [`lunet-via.json`](../firmware/lunet-via.json)。

## 在 Vial 中改键

键盘组装之前，就可以先规划键位：

![在 Vial 中打开的 Lunet：上方是按键，下方是功能](img/vial.png)

1. 安装 [Vial](https://get.vial.today)，下载 [`vial.json`](../firmware/qmk/lunet/keymaps/vial/vial.json) 和 [`lunet.vil`](../firmware/lunet.vil)。
2. 在 **File → Load dummy JSON...** 中打开 `vial.json`，键盘图就会出现，名称是通用的 *[Dummy Keyboard]*。
3. 在 **File → Load saved layout...** 中打开 `lunet.vil`，显示出厂键位。
4. 点一个按键，再在下方选择新功能。上方的数字是各层。
5. 满意了？**File → Save current layout...** 会把一切存成文件，以后可以载入真正的键盘。

插上刷了 `vial` 固件的 Lunet 后，第 2、3、5 步都不需要：它会自动出现，每次修改立即生效。

## 按键与层

![键位图](img/keymap.svg)

```text
Tab    Q  W  E  R  T  Play  |  PrtSc  Y  U  I  O  P  [
Ctrl   A  S  D  F  G  Esc   |  knob   H  J  K  L  ;  '
Shift  Z  X  C  V  B        |         N  M  ,  .  /  Shift
          Del  Space  Win   |  Alt  Enter  Backspace
```

外侧列左手为 Tab、Ctrl、Shift，右手为 `[`、`'`、Shift。电脑设为 ABNT2 时，`[`、`'`、`;` 变为 `´`、`~`、`ç`，重音符号全部在基础层。

**主键行修饰键（home row mods）。** 轻按 `A S D F` 或 `J K L ;` 输入字母，按住则是修饰键：

| 按键 | `A` / `;` | `S` / `L` | `D` / `K` | `F` / `J` |
|---|---|---|---|---|
| 按住 | Win | Alt | Ctrl | Shift |

按住 200 ms，或按住后敲另一只手上的键。要配合同一只手上的键，请先等满 200 ms。快速打字过程中，Win、Alt、Ctrl 会输出成字母：最后一个字母之后停约 120 ms 再按住。Shift 不需要停顿。

**层。** 按住拇指键：

| 按住 | 层 | 内容 |
|---|---|---|
| Space | NAV | 方向键、Home/End、翻页、媒体、鼠标、复制、粘贴与重做 |
| Enter | NUM | 数字在右，符号在左 |
| Win | FUN | F1 至 F12、按键测试、旋钮类型和刷机模式 |

![NAV、NUM 与 FUN 层](img/layers.svg)

## 旋钮编码器

| 层 | 旋转 | 按下 |
|---|---|---|
| Base | 音量 | 静音 |
| NAV | 页面滚动 | 鼠标中键 |
| NUM | 切换标签页 | 静音 |
| FUN | 屏幕亮度 | 静音 |

EC11 有两种类型。如果音量每两格才变化一次，请在 VIA 的 *Encoder* 菜单中选择 *30 (15 pulses)*，或按住 **Win** 再按 **T**，或在 `config.h` 中将 `LUNET_ENCODER_30` 设为 `1`。

## 测试按键

打开文本编辑器，按住 **Win** 再按 **B**。每个按键按一次（包括 Print Screen），并向两个方向转动旋钮。然后按住任意键 2 秒：键盘会打出缺失的触点和需要检查的元件，例如 `SW5 L - CHECK D5`。这是有力的线索，但并非定论：该通路上任何一处虚焊都会产生相同现象。

## Print Screen

旋钮上方的按键没有专用芯线：它把整整一行接到 GND，由固件识别这个特征。按住它时，右手最下面一行、内侧拇指键和旋钮按键保持原来的状态。

## 自行编译

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```
