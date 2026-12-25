# Comparação e origens

[English](comparison.md) · **Português** · [简体中文](comparison.zh-CN.md)

O Lunet nasceu da comparação de 14 teclados split, com medidas tiradas dos arquivos publicados de cada um ou, quando não havia, do [Split Keyboard Compare](https://github.com/jhelvy/splitKbCompare). Cada decisão tem origem:

| Decisão | Referência |
|---|---|
| Contorno em degraus, cantos vivos e teclas internas extras | [Corne](https://github.com/foostan/crkbd) |
| Um controlador, RJ45 e placa reversível | [Cheapino](https://github.com/tompi/cheapino) |
| Stagger acentuado e placa justa às teclas | [Temper](https://github.com/raeedcho/temper), Cheapino |
| Encoder com botão | [Sofle](https://github.com/josefadamcik/SofleKeyboard) |
| Gabarito em papel para testar antes de montar | [Kyria](https://github.com/splitkb/kyria) |

| | Corne v4.1 (Cherry) | Cheapino v2 | **Lunet** |
|---|---|---|---|
| Teclas | 42, até 46 | 36 | **45** |
| Encoder | opcional, até 4 | 1 | **1** |
| Display | OLED opcional em cada metade | nenhum na placa | **nenhum** |
| Stagger, do mindinho à coluna interna (mm) | 7,2 / 2,4 / 0 / 2,4 / 4,8 | 16,4 / 6,4 / 0 / 6,4 / 8,9 | **15 / 6 / 0 / 6 / 9** |
| Controladores | 2 RP2040, na placa | 1 RP2040-Zero | **1 RP2040-Zero** |
| Ligação | TRRS | RJ45 | **RJ45** |
| Placa | uma por lado | reversível | **reversível** |
| Leitura da metade direita | controlador próprio | matriz duplex | **decodificador 74HC138, um diodo por tecla** |
| Solda | projetado para montagem de fábrica (arquivos JLCPCB publicados); à mão só os encoders e o display opcionais | à mão: diodos (SMD ou de furo), módulo, encoder, RJ45, jumpers e switches ou soquetes | **você escolhe: todas as peças SMD, incluindo os diodos de tecla, na fábrica (arquivos JLCPCB publicados) ou à mão; módulo, encoder, RJ45, jumpers e soquetes ou switches à mão** |
| Proteção das linhas do cabo | nenhuma (o ESD fica no USB) | nenhuma na placa | **fusível rearmável e supressores ESD** |
| Achar erro de montagem | o guia de montagem não trata | apertar cada tecla no Vial | **autodiagnóstico diz a peça a conferir** |
| Remapear sem compilar | VIA e Vial | Vial | **VIA ou Vial** |

Os dados dos outros vêm do [repositório](https://github.com/foostan/crkbd), do [guia do v4](https://github.com/foostan/crkbd/blob/main/docs/corne-cherry/v4/buildguide_en.md) e da [página de firmware](https://github.com/foostan/crkbd/blob/main/docs/firmware/rev4/firmware_en.md) do Corne, e do [repositório](https://github.com/tompi/cheapino) e do [guia do v2](https://tompi.github.io/cheapino/doc/buildguide_v2.html) do Cheapino, lidos em dezembro de 2026. Display, proteção e stagger foram lidos nos arquivos de placa do KiCad de cada um.

Escolha outro teclado se você quer um teclado que não exige solda, quer um projeto já provado em uso (o Lunet ainda não tem protótipo), quer perfil baixo (o Corne tem uma [versão Choc](https://github.com/foostan/crkbd/blob/main/docs/corne-chocolate/v4/buildguide_en.md)) ou precisa de teclado sem fio (o Lunet é só com fio).

**Por que um 74HC138?** Um cabo de rede tem 8 fios, e a metade direita precisa de 7 colunas de teclas, 3 linhas e o encoder. No Lunet, 3 fios escolhem a coluna, 3 trazem as linhas e 2 alimentam o decodificador. O encoder ocupa a oitava coluna, sem fio adicional.

A tecla acima do encoder também não gastou fio: ela liga uma linha inteira ao GND, e o firmware reconhece o padrão. O preço é pequeno: enquanto ela está apertada, as teclas da fileira de baixo da direita, o polegar interno (AltGr) e o botão do encoder ficam como estavam.

## O que os testes cobrem

- ERC, DRC e a paridade entre esquemático e placa passam sem violações e sem redes desconectadas.
- O teste lê o netlist do KiCad, simula as duas metades, o cabo e o decodificador e executa o `matrix.c` real: 195.488 situações, com todas as combinações de 1 a 4 contatos e a tecla Print Screen junto de cada outra, sem tecla fantasma.
- O autodiagnóstico é conferido contra mais de 30 defeitos de montagem simulados: cada um precisa apontar a peça certa.
- `tools/check_fit.py` procura, em cada metade, pads nus sob corpos metálicos, solda sob os switches e postes do case encostando em solda, o que o DRC não enxerga numa placa compartilhada.
- O GitHub roda as verificações da placa a cada mudança no hardware, e compila e testa o firmware a cada mudança no firmware.
