<!-- image -->

Refer to www.st.com for details about STLINK-V3E.

## Drivers and firmware upgrade

The STLINK-V3E requires drivers to be installed on Windows ® . It embeds firmware that needs to be updated occasionally to benefit from new functionalities and bug corrections. Refer to the technical note Overview of STLINK derivatives (TN1235) for details.

## 6.4 Power supply

The STM32H745I-DISCO and STM32H750B-DK Discovery kits are designed to be powered from a 5 V DC power source. Either of the following five 5 V DC power inputs can be used, upon appropriate board configuration:

- Micro-B USB receptacle CN14 of STLINK-V3E without enumeration: up to 500 mA can be supplied to the board (JP8 jumper setting on CHGR position on the silkscreen).
- 7 to 12 V DC power from CN3 pin 8: named VIN on the silkscreen, extension connectors for ARDUINO ® Uno shields or daughterboard (JP8 jumper setting on E5V on the silkscreen).
- 48 V DC power from RJ45 connector CN1 (Ethernet): In this case, the on-board module PoE (Power over Ethernet) generates the 5 V supply voltage with up to
- 600 mA. This module is a powered device complying with IEEE 802.3af, class 1/2 standard. The external power supply must be fully IEEE 802.3af compliant (JP8 jumper setting on POE5V on the silkscreen).
- Micro-AB USB receptacle CN13 of the USB OTG\_FS interface: marked USB OTG FS on the board (JP8 jumper setting on USBFS on the silkscreen), and supplying up to 500 mA to the board.
- Micro-B USB receptacle CN15 of the USB power: marked USB PWR on the board (JP8 jumper setting on USBPWR on the silkscreen), and supplying up to 500 mA to the board.
- Micro-B USB receptacle CN14 of STLINK-V3E with enumeration: with enumeration feature (see Supplying the board through the STLINK-V3E USB port), up to 500 mA can be supplied to the board (JP8 jumper setting on STLK on the silkscreen).

The LD4 green LED turns ON when the voltage on the power line marked as +5 V is present. All the supply voltage lines required for the operation of the STM32H745I-DISCO/STM32H750B-DK components are derived from this +5 V line.

A power supply unit or auxiliary equipment complying with the EN 62368 1:2014/A11:2017 standard or the standard replacing it must power the product. It must also be a safety extra-low voltage (SELV) with limited power capability.

## Supplying the board through the STLINK-V3E USB port

To power the STM32H745I-DISCO and STM32H750B-DK in this way, the USB host (a PC) gets connected to the Micro-B USB receptacle of the board via a USB cable. The connection event starts the USB enumeration procedure. In its initial phase, the host USB port current supply capability is limited to 100 mA. This is sufficient since only the STLINK-V3E part of the STM32H745I-DISCO/STM32H750B-DK draws power at that time: the power switch (U24) is set to the OFF position, which isolates the rest of the board from the power source. In the next phase of the enumeration procedure, the host PC informs the STLINK-V3E that it can supply current up to 300 mA. If the answer is positive, the STLINK-V3E sets the U24 switch to the ON position to supply power to the rest of the board. Alternatively, pin 8 of CN3 (VIN) or CN15 can power the board instead.

If a short circuit occurs on the board, the power switch (U24) protects the USB port of the host PC against a current demand exceeding 500 mA. In such an event, the LD4 LED lights up.

The STM32H745I-DISCO and STM32H750B-DK boards can also be supplied from a USB power source that does not support enumeration, such as a USB charger. In this particular case, jumper JP6 must be activated with a jumper cap as shown in Table 4. Power-supply-related jumper and solder bridge settings. STLINK-V3E bypasses the power switch (U24) regardless of the enumeration procedure result and passes the power unconditionally to the board.

The LD4 green LED turns ON whenever the whole board is powered.

## Using STLINK-V3E along with powering through external power

Occasionally, the board might require a supply current over 300 mA. It consequently cannot be supplied from the host PC connected to the STLINK-V3E USB port for debugging or programming the STM32H745XIH6 or STM32H750XBH6 microcontroller. In such a case, the board can be supplied through CN3 pin 8 (marked VIN on the board) or by CN15.

<!-- image -->

## Caution:

To do this, it is important to power the board before connecting it with the host PC, which requires the following sequence to be respected:

1. Set jumper JP8 in the E5V or CHGR position.
2. Connect the external power source to CN3 pin 8 or CN15.
3. Check that the green LED LD4 is turned ON.
4. Connect the host PC to the USB connector (CN14).

If the board requests more than 300 mA and the host PC is connected via USB before the board is powered from CN3 pin 8 or CN15, the following events may occur (listed in reverse severity order):

1. The host PC can supply 300 mA (the enumeration succeeds) but does not feature overcurrent protection on its USB port. It is damaged due to overcurrent.
2. The host PC can supply 300 mA (the enumeration succeeds) and it has built-in overcurrent protection on its USB port, limiting or shutting down the power out of its USB port when the excessive current demand from STM32H745I-DISCO/STM32H750B-DK is detected. This causes the card to malfunction.
3. The host PC is not capable of supplying 300 mA (the enumeration fails). The STLINK-V3E does not supply the rest of the STM32H745I-DISCO/STM32H750B-DK from its USB port VBUS line.

## SMPS/LDO power supply

There are three solutions to provide power to the microcontroller VCORE logic supply: SMPS, LDO, and SMPS and LDO. Power consumption in Run mode is significantly improved by generating VCORE from the internal DCDC converter (SMPS) and the default connection must be set to SMPS. Some modifications are required to supply the microcontroller from the LDO. Below is the board configuration for each case:

- LDO mode (default on the STM32H750XB): mount SB6, SB17, and SB45; remove SB5, SB18, SB26, SB27, SB44, SB46, and L4.
- SMPS mode (default on the STM32H745XI): mount SB5, SB18, SB44, SB46, and L4; remove SB6, SB17, SB27, SB26, and SB45.
- SMPS plus LDO mode: mount SB6, SB17, SB44, SB46, and L4; remove SB26, SB5, SB18, SB27, and SB45.

Caution: A deadlock occurs if the STM32H745I-DISCO SMPS/LDO firmware PWR configuration does not match the board hardware configuration: after the reset, the ST-LINK cannot connect to the target anymore.

The PWR configuration of the firmware must be defined as follows in the SystemClock\_Config function in the main.c file:

- If the hardware configuration is Direct SMPS (default configuration): HAL\_PWREx\_ConfigSupply(PWR\_DIRECT\_SMPS\_SUPPLY);
- If the hardware configuration is LDO: HAL\_PWREx\_ConfigSupply(PWR\_LDO\_SUPPLY);

If a deadlock occurs because of a mismatch between hardware and firmware PWR settings (SMPS/LDO), the user can recover the STM32H745I-DISCO board by applying the following procedure:

1. Power off the board.
2. Remove the 10 kΩ resistor from R143 and mount it on R144.

This changes the BOOT0 pin to 1 instead of 0, thus changing the device boot address to boot address 1 and making the bootloader start in the system memory. This avoids starting firmware in the user flash memory with a wrong SMPS/LDO configuration versus the hardware board configuration.

3. Power on the board and connect using STM32CubeProgrammer (STM32CubeProg).
4. Erase the user flash memory.
5. Power off the board, remove the 10 kΩ resistor from R144, and mount it back on R143.
6. The board is recovered and can be used normally with matching PWR firmware.

<!-- image -->

Table 4 describes the settings of all the jumpers related to the powering of the STM32H745I-DISCO/ STM32H750B-DK and the extension board. VDD\_MCU corresponds to the STM32H745XIH6/STM32H750XBH6 digital supply voltage line. It can be connected to a fixed 3.3 V supply.

<!-- image -->

Table 4. Power-supply-related jumper and solder bridge settings

| Jumper/older bridge       | Setting                   | Configuration                                                                                                                                                                               |
|---------------------------|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| JP8 Power source selector | CHGR ESV POE5V USBFS STLK | The STM32H745I-DISCO/STM32H750B-DK is supplied through the CN14 Micro-B USB receptacle.                                                                                                     |
| JP8 Power source selector | CHGR ESV POE5V USBFS STLK | The STM32H745I-DISCO/STM32H750B-DK is supplied through pin 8 of CN3 (marked VIN).                                                                                                           |
| JP8 Power source selector | CHGR ESV POE5V USBFS STLK | The STM32H745I-DISCO/STM32H750B-DK is supplied through the RJ45 connector CN1.                                                                                                              |
| JP8 Power source selector | CHGR ESV POE5V USBFS STLK | The STM32H745I-DISCO/STM32H750B-DK is supplied through the CN13 Micro-AB USB receptacle.                                                                                                    |
| JP8 Power source selector | CHGR ESV POE5V USBFS STLK | Default setting The STM32H745I-DISCO/STM32H750B-DK is supplied through the CN14 Micro-B USB receptacle. It depends on the host PC USB port powering capability declared in the enumeration. |
| SB23 VBAT connection      | SB23 ON                   | Default setting VBAT is connected to +3V3.                                                                                                                                                  |
| SB23 VBAT connection      | SB23 OFF                  | VBAT is not connected to +3V3.                                                                                                                                                              |
| SB15 VDD_USB connection   | SB15 ON                   | Default setting. VDD_USB (VDDUSB terminal of STM32H745XIH6/STM32H750XBH6) is connected to VDD_MCU.                                                                                          |
| SB15 VDD_USB connection   | SB15 OFF                  | VDD_USB is not connected to VDD_MCU.                                                                                                                                                        |
| JP1 VDD_MCU connection    |                           | Default setting VDD_MCU (VDD terminals of STM32H745XIH6/STM32H750XBH6) is connected to fixed +3.3 V.                                                                                        |
| JP1 VDD_MCU connection    |                           | VDD_MCU (VDD terminals of STM32H745XIH6/STM32H750XBH6) is not connected to fixed +3.3 V                                                                                                     |

Note:

STM32H750B-DK only supports the LDO mode.

## 6.5 Clock sources

Three clock sources are available on the STM32H745I-DISCO and STM32H750B-DK boards:

- X1: 25 MHz oscillator for STM32H745XIH6/STM32H750XBH6 microcontroller and Ethernet PHY.
- X2: 32.768 kHz crystal for STM32H745XIH6/STM32H750XBH6 embedded RTC.
- X3: 25 MHz oscillator for STLK.

<!-- image -->

## 6.6 Reset sources

The reset signal of the STM32H745I-DISCO and STM32H750B-DK Discovery kits is active at a low level. The reset sources include:

- B2 reset button
- ARDUINO ® Uno shield board from CN3
- Embedded STLINK-V3E
- TAG connector
- STDC14 receiver
- eMMC
- Ethernet

## 6.7 Audio

An audio codec with four DACs and two ADCs is connected to the STM32H745XIH6 and STM32H750XBH6 SAI interface. It communicates with the STM32H745XIH6 and STM32H750XBH6 microcontrollers via an I 2 C bus shared with the touch panel of the RGB LCD, ARDUINO ® , and STMod+ connectors.

- The analog input line is connected to the audio codec ADC through the blue audio jack (CN8).
- The analog output line is connected to the audio codec DAC via the green audio jack (CN9).
- Two external speakers can be connected to the audio codec via CN18 for the left speaker and CN17 for the right speaker.
- The STM32H745I-DISCO and STM32H750B-DK feature one digital ST MEMS microphone. It is connected to the digital microphone input of the STM32H745XIH6/STM32H750XBH6 and managed by the PDM functionality.

## 6.8 USB OTG FS

The STM32H745I-DISCO and STM32H750B-DK boards support USB OTG full-speed communications via the CN13 USB Micro-AB connector.

The USB connectors can power the Discovery kit with a 5 V DC supply voltage, at a current up to 500 mA.

A USB power switch is also connected to VBUS and provides power to CN13. The green LED LD1 is lit when either one of the following events occurs:

- The power switch is ON and the STM32H745I-DISCO/STM32H750B-DK operates as a USB Host.
- VBUS is powered by another USB Host when the STM32H745I-DISCO/STM32H750B-DK operates as a USB Device.

The red LED LD5 is lit when an overcurrent occurs.

Note: The STM32H745I-DISCO and STM32H750B-DK boards must be powered by an external power supply when using the OTG function.

## 6.9 eMMC

The STM32H745I-DISCO and STM32H750B-DK embed a 4-Gbyte eMMC chip. It is connected to the STM32H745XIH6 and STM32H750XBH6 SDMMC1 port.

## 6.10 Ethernet

The STM32H745I-DISCO and STM32H750B-DK boards support 10/100 Mbit/s Ethernet communications by a PHY, which supports IEEE 802.3az Energy Efficient Ethernet (EEE) and integrated RJ45 connector CN1. The Ethernet PHY is connected to the STM32H745XIH6/STM32H750XBH6 microcontroller through an MII interface.

The PHY 25 MHz clock is generated from the X1 oscillator, while the STM32H745XIH6/STM32H750XBH6 50 MHz clock is generated by the PHY MII\_REF\_CLK.

<!-- image -->

## Half-duplex operation

With default settings, Ethernet half-duplex operation does not work due to I/O multiplexing between Ethernet MII\_CRS and MII\_COL, and Q-SPI flash memory QSPI\_BK2\_IO0 and QSPI\_BK2\_IO1. Table 5 shows the possible settings of all solder bridges or resistors associated with Ethernet on the boards.

Table 5. Ethernet-related solder bridge and resistor settings

| Solder bridges / Resistors   | Setting                        | Configuration                                                                                                          |
|------------------------------|--------------------------------|------------------------------------------------------------------------------------------------------------------------|
| SB3, SB4, R38, R40           | SB3 and SB4 OFF R38 and R40 ON | Default setting. PH2 and PH3 are connected to the Q-SPI flash memory. Ethernet half-duplex operation is not supported. |
| SB3, SB4, R38, R40           | SB3 and SB4 ON R38 and R40 OFF | PH2 and PH3 are connected to the Ethernet PHY. Ethernet half-duplex operation is supported.                            |

## 6.11 Power over Ethernet

The STM32H745I-DISCO and STM32H750B-DK Discovery boards embed a power module that uses Ethernet. This module is an IEEE802.3af compliant class 1 / 2 PoE converter, based on a simple diode rectified flyback topology built around a PoE-PD interface and PWM controller. This "powered device" module accepts a 48 V input voltage and can deliver 5 V with 600 mA.

## 6.12 SDRAM

A 128-Mbit SDRAM is connected to the STM32H745XIH6/STM32H750XBH6 FMC interface. Limitation: Only half of the memory density is available by hardware design.

## 6.13 Quad-SPI NOR flash memory

By default, two 512-Mbit Quad-SPI NOR flash memories are connected to the STM32H745XIH6/ STM32H750XBH6 Quad-SPI interface. A single 1-Gbit Quad-SPI NOR flash memory can also be plugged into the board. The settings for each configuration are detailed in Table 6.

Table 6. Quad-SPI flash memory configuration settings

| Configurations                 | Flash memory devices                                                          | Solder bridges and resistors                                 |
|--------------------------------|-------------------------------------------------------------------------------|--------------------------------------------------------------|
| Two Quad-SPI flash memories    | U1: 512-Mbit Quad-SPI NOR flash memory U2: 512-Mbit Quad-SPI NOR flash memory | · R53/R62/R54/R56/R60/SB8/SB48 OFF · R14/R3/R2/R9/SB2/C15 ON |
| One twin Quad-SPI flash memory | U1: 1-Gbit Quad-SPI NOR flash memory U2: -                                    | · R53/R62/R54/R56/R60/SB8/SB48 ON · R14/R3/R2/R9/SB2/C15 OFF |

## 6.14 Virtual COM port

Quad-SPI NOR flash memory

The USART3 serial interface is directly available as a Virtual COM port of the PC, connected to the STLINK-V3E USB connector (CN14). The Virtual COM port settings are the following:

- 115200 bauds
- 8-bit data
- no parity
- 1 stop bit
- no flow control

<!-- image -->

## 6.15 RGB LCD

The onboard color display is a 4.3-inch 480×272 TFT LCD with a capacitive touch panel. It is connected to the STM32H745XIH6/STM32H750XBH6 LCD interface.

## 6.16 Buttons and LEDs

The black button (B2), located on the board top side, is the reset of the STM32H745XIH6 and STM32H750XBH6 microcontrollers. Refer to Figure 4. STM32H745I-DISCO and STM32H750B-DK Discovery main board top layout. The blue button (B1), located on the top side, is available for use as a digital input or as a wake-up alternate function.

Table 7 summarizes the assignment of the control ports to the LED indicators.

Table 7. Assignment of control ports to LEDs

| Reference   | Color     | Name              | Comment                                 |
|-------------|-----------|-------------------|-----------------------------------------|
| B1          | Blue      | USER              | Wake-up alternate function              |
| B2          | Black     | RESET             | -                                       |
| LD1         | Green     | VBUS USB FS       | PA9                                     |
| LD2         | Green/Red | STLK COM          | Green when communication is in progress |
| LD3         | Red       | STLK Over Current | -                                       |
| LD4         | Green     | PWR               | -                                       |
| LD5         | Green     | OTG Over Current  | PH11                                    |
| LD6         | Red       | USER1             | PI13                                    |
| LD7         | Green     | USER2             | PJ2                                     |
| LD8         | Green     | ARDUINO           | PD3                                     |

<!-- image -->

## 7 Connectors

## 7.1 ARDUINO ® Uno V3 connectors

CN2, CN3, CN6, and CN7 are female connectors compatible with the ARDUINO ® standard. Most shields designed for ARDUINO ® can fit into the STM32H745I-DISCO and STM32H750B-DK Discovery kits. The STM32H745I-DISCO/STM32H750B-DK ARDUINO ® connectors support ARDUINO ® Uno V3.

Caution: The STM32 microcontroller I/Os are 3.3 V compatible instead of 5 V for ARDUINO ® Uno.

Table 8. ARDUINO ® connectors (CN2, CN3, CN6, and CN7)

| Left connectors - Connector   | Left connectors - Pin number   | Left connectors - Pin name   | Left connectors - MCU pin   | Left connectors - Function        | Right connectors - Function   | Right connectors - MCU pin   | Right connectors - Pin name   |   Right connectors - Pin number | Right connectors - Connector   |
|-------------------------------|--------------------------------|------------------------------|-----------------------------|-----------------------------------|-------------------------------|------------------------------|-------------------------------|---------------------------------|--------------------------------|
| CN3 Power                     |                                |                              |                             |                                   | I2C4_SCL                      | PD12                         | D15                           |                              10 | CN2 Digital                    |
| CN3 Power                     |                                |                              |                             |                                   | I2C4_SDA                      | PD13                         | D14                           |                               9 | CN2 Digital                    |
| CN3 Power                     |                                |                              |                             |                                   | AVDD                          | -                            | AREF                          |                               8 | CN2 Digital                    |
| CN3 Power                     |                                |                              |                             |                                   | Ground                        | -                            | GND                           |                               7 | CN2 Digital                    |
|                               | 1                              | NC                           | -                           | -                                 | SPI2_SCK                      | PD3                          | D13                           |                               6 | CN2 Digital                    |
|                               | 2                              | IOREF                        | -                           | 3.3 V Ref                         | SPI2_MISO                     | PI2                          | D12                           |                               5 | CN2 Digital                    |
|                               | 3                              | RESET                        | NRST                        | RESET                             | TIM12_CH2, SPI2_MOSI          | PB15                         | D11                           |                               4 | CN2 Digital                    |
|                               | 4                              | 3V3                          | -                           | 3.3 V input/ output               | TIM3_CH1, SPI2_NSS            | PB4                          | D10                           |                               3 | CN2 Digital                    |
|                               | 5                              | 5V                           | -                           | 5 V output                        | TIM8_CH3N                     | PH15                         | D9                            |                               2 | CN2 Digital                    |
|                               | 6                              | GND                          | -                           | Ground                            | -                             | PE3                          | D8                            |                               1 | CN2 Digital                    |
|                               | 7                              | GND                          | -                           | Ground                            |                               |                              |                               |                                 |                                |
|                               | 8                              | VIN                          | -                           | Power input                       | -                             | PI8                          | D7                            |                               8 |                                |
|                               |                                |                              |                             |                                   | TIM15_CH2                     | PE6                          | D6                            |                               7 |                                |
| CN7 Analog                    | 1                              | A0                           | PC0                         | ADC123_IN10                       | TIM1_CH1                      | PA8                          | D5                            |                               6 |                                |
| CN7 Analog                    | 2                              | A1                           | PF8                         | ADC3_IN7                          | -                             | PK1                          | D4                            |                               5 |                                |
| CN7 Analog                    | 3 (1)                          | A2                           | PA0_C                       | ADC12_IN0                         | TIM3_CH1                      | PA6                          | D3                            |                               4 |                                |
| CN7 Analog                    | 4 (1)                          | A3                           | PA1_C                       | ADC12_IN1                         | -                             | PG3                          | D2                            |                               3 | CN6                            |
| CN7 Analog                    | 5 (1)                          | A4                           | PC2_C or PD13               | ADC3_IN0 (PC2) or I2C4_SDA (PD13) | USART3_TX                     | PB10                         | D1                            |                               2 | Digital                        |
| CN7 Analog                    | 6 (1)                          | A5                           | PC3_C or PD12               | ADC3_IN1 (PC3) or I2C4_SCL (PD12) | USART3_RX                     | PB11                         | D0                            |                               1 |                                |

1. Supports analog input only. The current capability is limited to 1 mA when used as digital output or input.

<!-- image -->

## 7.2 USB OTG FS Micro-AB connector (CN13)

Figure 7. USB OTG Micro-AB connector (CN13) front view

<!-- image -->

Table 9. USB OTG FS Micro-AB connector (CN13)

|   Pin number | Description   | Pin number   | Description   |
|--------------|---------------|--------------|---------------|
|            1 | VBUS          | 4            | ID            |
|            2 | D-            | 5            | GND           |
|            3 | D+            | -            | -             |

## 7.3 Ethernet RJ45 connector (CN1)

Figure 8. Ethernet RJ45 connector (CN1) front view

<!-- image -->

Table 10. Ethernet RJ45 connector (CN1)

|   Pin number | Description   |   Pin number | Description   |
|--------------|---------------|--------------|---------------|
|            1 | Tx+           |            7 | Nc7           |
|            2 | Tx-           |            8 | Nc8           |
|            3 | Rx+           |            9 | K, yellow LED |
|            4 | Nc4           |           10 | A, yellow LED |
|            5 | Nc5           |           11 | K, green LED  |
|            6 | Rx-           |           12 | A, green LED  |

<!-- image -->

## 7.4 RGB LCD connector

Figure 9. RGB LCD connector (footprint)

## 4,3 INCH WQVGA 480x272 DOTS

<!-- image -->

Viewing direction 12:00 O'clock

## Table 11. RGB LCD connector

|   Pin number | Description   | Pin connection   |   Pin number | Description   | Pin connection   |
|--------------|---------------|------------------|--------------|---------------|------------------|
|            1 | LCD_BL_K      | -                |            2 | LCD_BL_A      | -                |
|            3 | GND           | -                |            4 | VDD           | -                |
|            5 | LCD_R0        | PI15             |            6 | LCD_R1        | PJ0              |
|            7 | LCD_R2        | PJ1              |            8 | LCD_R3        | PH9              |
|            9 | LCD_R4        | PJ3              |           10 | LCD_R5        | PJ4              |
|           11 | LCD_R6        | PJ5              |           12 | LCD_R7        | PJ6              |
|           13 | LCD_G0        | PJ7              |           14 | LCD_G1        | PJ8              |
|           15 | LCD_G2        | PJ9              |           16 | LCD_G3        | PJ10             |
|           17 | LCD_G4        | PJ11             |           18 | LCD_G5        | PI0              |
|           19 | LCD_G6        | PI1              |           20 | LCD_G7        | PK2              |
|           21 | LCD_B0        | PJ12             |           22 | LCD_B1        | PJ13             |
|           23 | LCD_B2        | PJ14             |           24 | LCD_B3        | PJ15             |
|           25 | LCD_B4        | PK3              |           26 | LCD_B5        | PK4              |
|           27 | LCD_B6        | PK5              |           28 | LCD_B7        | PK6              |
|           29 | GND           | -                |           30 | LCD_CLK       | PI14             |
|           31 | LCD_DISP      | PD7              |           32 | LCD_HSYNC     | PI12             |
|           33 | LCD_VSYNC     | PI9              |           34 | LCD_DE        | PK7              |
|           35 | GND           | -                |           36 | GND           | -                |
|           37 | LCD_RST       | -                |           38 | LCD_INT       | PG2              |
|           39 | LCD_SCL       | PD12             |           40 | LCD_SDA       | PD13             |

<!-- image -->

## 7.5 STMod+ connector (P1)

An STMod+ connector is available on the STM32H745I-DISCO and STM32H750B-DK Discovery kits. It provides flexibility in small form factor applications. In addition, the STMod+ connector expands the SPI interface and frees I/Os that can be used by other peripheral expansions.

The STMod+ connector (P1) can be used to connect the MB1280 STMod+ fan-out expansion board. For more detailed information, refer to the STMicroelectronics MB1280 STMod+ fan-out expansion board user manual (UM2695).

Table 12. STMod+ connector (P1)

|   Pin number | Description         |   Pin number | Description   |
|--------------|---------------------|--------------|---------------|
|            1 | SS/CTS (PA15/PA0)   |           11 | INT (PH12)    |
|            2 | MOSI/TXD (PB15/PD5) |           12 | RESET (PH10)  |
|            3 | MISO/RXD (PI2/PD6)  |           13 | ADC (PA4)     |
|            4 | SCK/RTS (PD3/PD4)   |           14 | PWM (PA3)     |
|            5 | GND                 |           15 | 5V            |
|            6 | 5V                  |           16 | GND           |
|            7 | I2C_SCL (PD12)      |           17 | GPIO (PH1)    |
|            8 | MOSIs (PI3)         |           18 | GPIO (PI11)   |
|            9 | MISOs (PB14)        |           19 | GPIO(PH4)     |
|           10 | I2C_SDA (PD13)      |           20 | GPIO(PH8)     |

## 7.6 STLINK-V3E USB Micro-B connector (CN14)

The USB connector (CN14) is used to connect the embedded STLINK-V3E to the host PC to program and debug the STM32H745XIH6/STM32H750XBH6 microcontroller.

Figure 10. USB Micro-B connector (CN14) front view

<!-- image -->

Table 13. USB Micro-B connector (CN14)

|   Pin number | Description   | Pin number   | Description   |
|--------------|---------------|--------------|---------------|
|            1 | VBUS (power)  | 4            | GND           |
|            2 | DM            | 5, 6         | Shield        |
|            3 | DP            | -            | -             |

## 7.7 Audio stereo speaker header connectors (CN17 and CN18)

The stereo audio outputs (CN17 and CN18) can support the left and right stereo speakers, respectively.

## 7.8 Audio green jack line output connector (CN9)

A 3.5 mm stereo audio green jack output (CN9) can support headphones.