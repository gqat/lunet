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

<p align="center"><img src="img/vial.png" alt="键盘在 Vial 中的显示效果（根据固件内的定义绘制）" width="90%"><br><sub>键盘在 Vial 中的显示效果（根据固件内的定义绘制）</sub></p>

## 按键与层

![键位图](img/keymap.svg)

```text
Tab    Q  W  E  R  T  Play  |  Y  U  I  O  P  [
Ctrl   A  S  D  F  G  Esc   |  H  J  K  L  ;  '
Shift  Z  X  C  V  B        |  N  M  ,  .  /  Shift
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
| Space | NAV | 方向键、Home/End、翻页、媒体、鼠标、复制与粘贴 |
| Enter | NUM | 数字在右，符号在左 |
| Win | FUN | F1 至 F12、显示屏、自检、旋钮类型和刷机模式 |

![NAV、NUM 与 FUN 层](img/layers.svg)

## 旋钮编码器

| 层 | 旋转 | 按下 |
|---|---|---|
| Base | 音量 | 静音 |
| NAV | 页面滚动 | 鼠标中键 |
| NUM | 切换标签页 | 静音 |
| FUN | 屏幕亮度 | 静音 |

EC11 有两种类型。如果音量每两格才变化一次，请在 VIA 的 *Encoder* 菜单中选择 *30 (15 pulses)*，或按住 **Win** 再按 **T**，或在 `config.h` 中将 `LUNET_ENCODER_30` 设为 `1`。

## 显示屏

<p align="center"><img src="img/display.gif" alt="显示屏动画：睡觉的小猫、Caps Lock、NAV 层与 F5" width="100%"></p>

打字时，小猫会在显示屏上睡觉。以下操作会叫醒它：

- **开启 Caps Lock**：小猫喵喵叫，Caps Lock 箭头跳动；
- **按住层切换键**（Space、Enter 或 Win）：每一层都有自己的动画；
- **按下 F1 至 F12**：屏幕上弹出所按的键。

更改待机画面：按住 **Win** 再按 **G**，可选小猫、月亮或关闭显示屏。也可在 VIA 的 *Display* 菜单中调节亮度。设置会保存在键盘中。5 分钟无操作后显示屏自动关闭（`config.h` 中的 `LUNET_DISPLAY_TIMEOUT`）。

图案以纯文本形式保存在 [`art.h`](../firmware/qmk/lunet/art.h) 中，一个字符对应一个像素，可以换成你自己的宠物。

## 自检

<p align="center"><img src="img/selftest.svg" alt="显示屏自检：测试中的触点示意图，以及需要检查的元件" width="100%"></p>

键盘首次带显示屏通电时，会显示所有触点的示意图。每个按键按一次并转动旋钮，对应触点会被填满。停下后，显示屏会指出故障和需要检查的元件，例如 `SW5 L / CHECK D5`、`RIGHT ROW2 / JP2` 或 `SHORT LEFT / SW2 SW3`。这是有力的线索，但并非定论：该通路上任何一处虚焊都会产生相同现象。

全部正常时自检会自动结束。提前退出：按住任意键 2 秒。再次运行：按住 **Win** 再按 **B**。没有显示屏时，请先打开文本编辑器，键盘会把结果打出来。

## 自行编译

```bash
cp -r firmware/qmk/lunet ~/qmk_firmware/keyboards/
qmk compile -kb lunet -km default
```
