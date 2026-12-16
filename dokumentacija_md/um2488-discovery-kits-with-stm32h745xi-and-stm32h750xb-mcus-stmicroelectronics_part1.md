<!-- image -->

<!-- image -->

User manual

## Introduction

The STM32H745I-DISCO and STM32H750B-DK Discovery kits are complete demonstration and development platforms for STMicroelectronics Arm ® Cortex ® -M7 and Cortex ® -M4 core-based STM32H745XI (STM32H745XIH6 order code), and Cortex ® -M7 core-based STM32H750XB (STM32H750XBH6 order code) microcontrollers. Both devices feature four I 2 Cs, six SPIs with three multiplexed simplex I 2 Ss, two SD/SDIO/SDMMC interfaces, four USARTs, four UARTs, one LPUART, two CAN controllers, three 16-bit ADCs, two 12-bit DACs, four SAIs, 8- to 14-bit digital camera interface, 1 Mbyte (STM32H745XIH6) or 128 Kbytes (STM32H750XBH6) of internal SRAM and 2 Mbytes of flash memory, a USB OTG HS and a USB OTG FS, an Ethernet MAC interface, an FMC interface, a Quad-SPI interface, and SWD debugging support. The STM32H745I-DISCO and STM32H750B-DK Discovery kits enable users to get started quickly and develop applications.

In addition, the STM32H745I-DISCO and STM32H750B-DK, shown in Figure 1 and Figure 2, can be used as a reference design for user application prototyping before porting to the final product.

The full range of hardware features available on the board helps users enhance their application development through an evaluation of almost all peripherals (such as USB OTG FS, Ethernet 10/100 Mbit/s, eMMC, USART, SAI audio DAC stereo with audio jack input and output, MEMS digital microphone, SDRAM, Quad-SPI flash memory, and RGB interface LCD with capacitive multi-touch panel). ARDUINO ® Uno V3 connectors provide easy connection to extension shields or daughterboards for specific applications.

STLINK-V3E is integrated into the board, as an embedded in-circuit debugger and programmer for the STM32 MCU and the USB Virtual COM port bridge.

The STM32H745I-DISCO and STM32H750B-DK boards come with the STM32CubeH7 MCU Package, which provides an STM32 comprehensive software HAL library as well as various software examples.

Figure 1. STM32H745I-DISCO and STM32H750B-DK main boards (top view)

<!-- image -->

Figure 2. STM32H745I-DISCO and STM32H750B-DK main boards (bottom view)

<!-- image -->

Pictures are not contractual. PCB colors may differ.

## Discovery kits with STM32H745XI and STM32H750XB MCUs

<!-- image -->

## 1

## Features

Note:

- Arm ® Cortex ® core-based microcontroller with 2 Mbytes (STM32H745XIH6) or 128 Kbytes (STM32H750XBH6) of flash memory and 1 Mbyte of RAM, in a TFBGA240+25 package
- 4.3" RGB interface LCD with touch panel connector
- Ethernet compliant with IEEE-802.3-2002, and PoE
- USB OTG FS
- SAI audio codec
- One MEMS digital microphone
- 2× 512-Mbit Quad-SPI NOR flash memory
- 128-Mbit SDRAM
- 4-Gbyte on-board eMMC
- 1 user and reset push-button
- STMod+ fan-out expansion board
- 2× CAN FDs
- Board connectors:
- USB FS Micro-AB connectors
- ST-LINK Micro-B USB connector
- USB power Micro-B connector
- Ethernet RJ45
- Stereo headset jack including analog microphone input
- Audio header for external speakers
- Tag-Connect ™ (TAG) 10-pin footprint
- Arm ® Cortex ® 10-pin 1.27 mm pitch debug connector over STDC14 footprint
- ARDUINO ® Uno V3 expansion connectors
- STMod+
- Flexible power-supply options:
- STLINK-V3E USB connector, USB FS connector
- 5 V delivered by RJ45 (Power over Ethernet)
- 5 V delivered by ARDUINO ® or external connector
- USB charger
- USB power
- On-board STLINK-V3E debugger/programmer with USB re-enumeration capability: mass storage, Virtual COM port, and debug port
- Comprehensive free software libraries and examples available with the STM32CubeH7 MCU Package
- Support of a wide choice of Integrated Development Environments (IDEs) including IAR Embedded Workbench ® , MDK-ARM, and STM32CubeIDE

Arm is a registered trademark of Arm Limited (or its subsidiaries) in the US and/or elsewhere.

arm

<!-- image -->

## 2 Ordering information

To order the STM32H745I-DISCO and STM32H750B-DK Discovery kits, refer to Table 1. Additional information is available from the datasheet and reference manual of the target STM32.

Table 1. List of available products

| Order code       | Board reference   | Target STM32   |
|------------------|-------------------|----------------|
| STM32H745I-DISCO | · MB1280 (1)      | STM32H745XIH6  |
| STM32H750B-DK    | · MB1381 (2)      | STM32H750XBH6  |

1. STMod+ fan-out expansion board.

2. Main board.

## 2.1 Codification

The meaning of the codification is explained in Table 2.

Table 2. Codification explanation

| STM32XXYYZ-DISCO STM32XXYYZ-DK   | Description                                                  | Example: STM32H745I-DISCO                   |
|----------------------------------|--------------------------------------------------------------|---------------------------------------------|
| STM32XX                          | MCU series in STM32 32-bit Arm Cortex MCUs                   | STM32H7 series                              |
| YY                               | MCU product line in the series                               | STM32H745/755 includes the STM32H745xx MCUs |
| Z                                | STM32 flash memory size: · B for 128 Kbytes · I for 2 Mbytes | 2 Mbytes                                    |
| DISCO/DK                         | Toolkit type: · Discovery kit                                | Discovery kit                               |

<!-- image -->

## 3 Development environment

## 3.1 System requirements

- Multi-OS support: Windows ® 10 or 11, Linux ® 64-bit, or macOS ®
- USB Type-A or USB Type-C ® to Micro-B cable

Note:

macOS ® is a trademark of Apple Inc., registered in the U.S. and other countries and regions.

Linux ® is a registered trademark of Linus Torvalds.

Windows is a trademark of the Microsoft group of companies.

## 3.2 Development toolchains

- IAR Systems ® - IAR Embedded Workbench ®(1)
- Keil ® - MDK-ARM (1)
- STMicroelectronics - STM32CubeIDE
1. On Windows ® only.

## 3.3 Demonstration software

The demonstration software, included in the STM32Cube MCU Package corresponding to the on-board microcontroller, is preloaded in the STM32 flash memory for easy demonstration of the device peripherals in standalone mode. The latest versions of the demonstration source code and associated documentation can be downloaded from www.st.com.

## 3.4 EDA resources

All board design resources, including schematics, EDA databases, manufacturing files, and the bill of materials, are available from the STM32H745I-DISCO and STM32H750B-DK product pages at www.st.com.

<!-- image -->

## 4 Conventions

Table 3 provides the conventions used for the ON and OFF settings in the present document.

Table 3. ON/OFF convention

| Convention            | Definition                             |
|-----------------------|----------------------------------------|
| Jumper JPx ON         | Jumper fitted                          |
| Jumper JPx OFF        | Jumper not fitted                      |
| Jumper JPx [1-2]      | Jumper fitted between pin 1 and pin 2  |
| Solder bridge SBx ON  | SBx connections closed by 0 Ω resistor |
| Solder bridge SBx OFF | SBx connections left open              |
| Resistor Rx ON        | Resistor soldered                      |
| Resistor Rx OFF       | Resistor not soldered                  |
| Capacitor Cx ON       | Capacitor soldered                     |
| Capacitor Cx OFF      | Capacitor not soldered                 |

<!-- image -->

## 5 Safety recommendations

## 5.1 Targeted audience

This product targets users with at least basic electronics or embedded software development knowledge such as engineers, technicians, or students. This board is not a toy and is not suited for use by children.

## 5.2 Handling the board

This product contains a bare printed circuit board and like all products of this type, the user must be careful about the following points:

- The connection pins on the board might be sharp. Be careful when handling the board to avoid hurting yourself
- This board contains static-sensitive devices. To avoid damaging it, handle the board in an ESD-proof environment.
- While powered, do not touch the electric connections on the board with your fingers or anything conductive. The board operates at a voltage level that is not dangerous, but components might be damaged when shorted.
- Do not put any liquid on the board and avoid operating the board close to water or at a high humidity level.
- Do not operate the board if dirty or dusty.

## 5.3 Delivery recommendations

Before the first use, check the board for any damage that might have occurred during shipment, and check that all socketed components are firmly fixed in their sockets and none is loose in the plastic bag.

<!-- image -->

## 6 Hardware layout and configuration

The STM32H745I-DISCO and STM32H750B-DK Discovery kits are designed around the STM32H745XIH6 and STM32H750XBH6 microcontrollers, respectively. Both microcontrollers are packaged in TFBGA240+25. The hardware block diagram (see Figure 3) illustrates the connection between the microcontroller and the peripherals (SDRAM, eMMC, Quad-SPI flash memory, CAN FD (FDCAN), LCD RGB connector, USB OTG connectors, UART, Ethernet, audio, TAG connector, STDC connector, ARDUINO ® Uno shields, and embedded ST-LINK). Figure 4 and Figure 5 help to locate these features on the STM32H745I-DISCO and STM32H750B-DK boards.

Figure 3. Hardware block diagram

<!-- image -->

<!-- image -->

## 6.1 STM32H745I-DISCO and STM32H750B-DK layout

Figure 4. STM32H745I-DISCO and STM32H750B-DK Discovery main board top layout

<!-- image -->

Figure 5. STM32H745I-DISCO and STM32H750B-DK Discovery main board bottom layout

<!-- image -->

ARDUINO ® connectors

(CN2, CN6)

<!-- image -->

DT71754V1

<!-- image -->

## 6.2 STM32H745I-DISCO and STM32H750B-DK mechanical drawing

Figure 6 shows the mechanical dimensions of the STM32H745I-DISCO and STM32H750B-DK main boards.

Figure 6. STM32H745I-DISCO and STM32H750B-DK Discovery main board mechanical drawing (bottom view)

<!-- image -->

## 6.3 Embedded STLINK-V3E

The STLINK-V3E programming and debugging tool is integrated into the STM32H745I-DISCO and STM32H750B-DK Discovery kits. It supports:

- USB software re-enumeration
- Virtual COM port interface on USB
- Mass storage interface on USB
- USB power management request for more than 100 mA power on USB

The USB connector (CN14) can be used to power the STM32H745I-DISCO and STM32H750B-DK regardless of the STLINK-V3E facility used for debugging or programming the STM32H745XIH6 and STM32H750XBH6. This also holds when the STLINK-V3E standalone tool is connected to the CN4 or CN16 connector and used for debugging or programming the STM32H745XIH6 and STM32H750XBH6. Section 6.4: Power supply provides more details about STM32H745I-DISCO and STM32H750B-DK powering.

4.06mm