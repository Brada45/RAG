<!-- image -->

## 7.9 Audio blue jack line input connector (CN8)

A 3.5 mm stereo audio green jack input (CN8) can support the audio line input.

## 7.10 TAG connector (CN16)

The TAG connector (CN16) is used to connect the STM32H745XIH6/STM32H750XBH6 microcontroller for the board programming and debugging.

Figure 11. TAG debugging connector (CN16) top view

<!-- image -->

Table 14. TAG connector (CN16)

|   Pin number | Description   |   Pin number | Description   |
|--------------|---------------|--------------|---------------|
|            1 | VDD           |           10 | RESET#        |
|            2 | SWDIO(PA13)   |            9 | NA            |
|            3 | GND           |            8 | TDI(PA15)     |
|            4 | SWCLK(PA14)   |            7 | NA            |
|            5 | GND           |            6 | SWO(PB3)      |

## 7.11 STDC14 connector (CN4)

The STDC14 connector (CN4) can be used to program/debug the microcontroller in an external application board using a cable connected to it.

Table 15. STDC14 connector (CN4)

|   Pin number | Description   |   Pin number | Description   |
|--------------|---------------|--------------|---------------|
|            1 | NC            |            8 | T_SWO         |
|            2 | NC            |            9 | NC            |
|            3 | 3V3           |           10 | T_JTDI        |
|            4 | T_SWDIO       |           11 | GNDDETECT     |
|            5 | GND           |           12 | T_NRST        |
|            6 | T_SWCLK       |           13 | T_VCP_RX      |
|            7 | GND           |           14 | T_VCP_TX      |

<!-- image -->

## 7.12 USB power connector (CN15)

Figure 12. USB Micro-B connector (CN15) front view

<!-- image -->

Table 16. USB Micro-B connector (CN15)

|   Pin number | Description   | Pin number   | Description   |
|--------------|---------------|--------------|---------------|
|            1 | VBUS          | 4            | NC            |
|            2 | NC            | 5            | GND           |
|            3 | NC            | -            | -             |

<!-- image -->

## STM32H745I-DISCO and STM32H750B-DK I/O assignment

Table 17. STM32H745I-DISCO and STM32H750B-DK I/O assignment

| Pin name   | Pin number   | Signal or label          |
|------------|--------------|--------------------------|
| PA0        | N5           | STMOD#1-CTS              |
| PA1        | N4           | MII_RX_CLK               |
| PA2        | N3           | MII_MDIO                 |
| PA3        | U2           | STMOD#14-PWM             |
| PA4        | U3           | STMOD#13-ADC             |
| PA5        | T3           | OTG_FS2_PSO              |
| PA6        | R3           | ARD_D3                   |
| PA7        | R5           | MII_RX_DV                |
| PA8        | E5           | ARD_D5                   |
| PA9        | D15          | VBUS_FS2                 |
| PA10       | D14          | USB_OTG_FS2_ID           |
| PA11       | E17          | USB_OTG_FS2_N            |
| PA12       | E16          | USB_OTG_FS2_P            |
| PA13       | C15          | SWDIO                    |
| PA14       | B14          | SWCLK                    |
| PA15       | A14          | STMOD#1_SPI_CS or T_JTDI |
| PB0        | U5           | MII_RXD2                 |
| PB1        | T5           | MII_RXD3                 |
| PB2        | R6           | MII_TX_ER                |
| PB3        | C6           | SWO                      |
| PB4        | B7           | ARD_D10                  |
| PB5        | A5           | FDCAN2_RX                |
| PB6        | B5           | ARD_D1                   |
| PB7        | C5           | ARD_D0                   |
| PB8        | D5           | SDIO1_D4                 |
| PB9        | D4           | SDIO1_D5                 |
| PB10       | P11          | VCP_TX (USART3)          |
| PB11       | P12          | VCP_RX (USART3)          |
| PB12       | T14          | LCD_RST                  |
| PB13       | U14          | FDCAN2_TX                |
| PB14       | U15          | STMOD#9-MISOs            |
| PB15       | T15          | ARD_D11                  |
| PC0        | L2           | ARD_A0                   |
| PC1        | M2           | MII_MDC                  |
| PC2        | M3           | MII_TXD2                 |
| PC3        | M4           | MII_TX_CLK               |
| PC4        | T4           | MII_RXD0                 |
| PC5        | U4           | MII_RXD1                 |

<!-- image -->

| Pin name   | Pin number   | Signal or label        |
|------------|--------------|------------------------|
| PC6        | F14          | SDIO1_D6               |
| PC7        | F13          | SDIO1_D7               |
| PC8        | E13          | SDIO1_D0               |
| PC9        | E14          | SDIO1_D1               |
| PC10       | A13          | SDIO1_D2               |
| PC11       | B13          | QSPI_BK2_NCS / SDIO_D3 |
| PC12       | C12          | SDIO1_CK               |
| PC13       | E3           | WAKEUP                 |
| PC14       | C2           | OSC32_IN               |
| PC15       | C1           | OSC32_OUT              |
| PD0        | D13          | SDRAM_D2               |
| PD1        | E12          | SDRAM_D3               |
| PD2        | D12          | SDIO1_CMD              |
| PD3        | B12          | ARD_D13                |
| PD4        | A12          | STMOD#4-RTS            |
| PD5        | A11          | STMOD#2-TX             |
| PD6        | B11          | STMOD#3-RX             |
| PD7        | C11          | LCD_DISP               |
| PD8        | U16          | SDRAM_D13              |
| PD9        | T17          | SDRAM_D14              |
| PD10       | T16          | SDRAM_D15              |
| PD11       | R15          | QSPI_BK1_IO0           |
| PD12       | R16          | IIC4_SCL               |
| PD13       | R17          | IIC4_SDA               |
| PD14       | P16          | SDRAM_D0               |
| PD15       | P15          | SDRAM_D1               |
| PE0        | C4           | SDRAM_NBL0             |
| PE1        | B4           | SDRAM_NBL1             |
| PE2        | C3           | MII_TXD3               |
| PE3        | D3           | ARD_D8                 |
| PE4        | D2           | SAI4_D2                |
| PE5        | D1           | SAI4_CK2               |
| PE6        | E5           | ARD_D6                 |
| PE7        | U9           | SDRAM_D4               |
| PE8        | T9           | SDRAM_D5               |
| PE9        | P9           | SDRAM_D6               |
| PE10       | N9           | SDRAM_D7               |
| PE11       | P10          | SDRAM_D8               |
| PE12       | R10          | SDRAM_D9               |
| PE13       | T10          | SDRAM_D10              |
| PE14       | U10          | SDRAM_D11              |

<!-- image -->

## UM2488

## STM32H745I-DISCO and STM32H750B-DK I/O assignment

| Pin name   | Pin number   | Signal or label             |
|------------|--------------|-----------------------------|
| PE15       | R11          | SDRAM_D12                   |
| PF0        | G4           | SDRAM_A0                    |
| PF1        | G3           | SDRAM_A1                    |
| PF2        | G1           | SDRAM_A2                    |
| PF3        | H4           | SDRAM_A3                    |
| PF4        | J5           | SDRAM_A4                    |
| PF5        | J4           | SDRAM_A5                    |
| PF6        | K2           | QSPI_BK1_IO3                |
| PF7        | K3           | QSPI_BK1_IO2                |
| PF8        | K4           | ARD_A1                      |
| PF9        | L4           | QSPI_BK1_IO1                |
| PF10       | L3           | QSPI_CLK                    |
| PF11       | T7           | SDRAM_SDNRAS                |
| PF12       | R7           | SDRAM_A6                    |
| PF13       | P7           | SDRAM_A7                    |
| PF14       | P8           | SDRAM_A8                    |
| PF15       | R9           | SDRAM_A9                    |
| PG0        | T8           | SDRAM_A10                   |
| PG1        | U8           | SDRAM_A11                   |
| PG2        | H16          | LCD_INT                     |
| PG3        | H15          | ARD_D2                      |
| PG4        | H14          | SDRAM_BA0                   |
| PG5        | G14          | SDRAM_BA1                   |
| PG6        | G15          | QSPI_BK1_NCS                |
| PG7        | F16          | Audio_Int                   |
| PG8        | F15          | SDRAM_SDCLK                 |
| PG9        | A10          | QSPI_BK2_IO2                |
| PG10       | A9           | SAI2_SDB                    |
| PG11       | B9           | MII_TX_EN                   |
| PG12       | C9           | MII_TXD1                    |
| PG13       | D9           | MII_TXD0                    |
| PG14       | D8           | QSPI_BK2_IO3                |
| PG15       | D6           | SDRAM_SDNCAS                |
| PH0        | J2           | OSC_25M                     |
| PH1        | J1           | STMOD#17                    |
| PH2        | N2           | QSPI_BK2_IO0 or MII_CRS (1) |
| PH3        | P2           | QSPI_BK2_IO1 or MII_COL (1) |
| PH4        | P3           | STMOD#19                    |
| PH5        | P4           | SDRAM_SDNWE                 |
| PH6        | T11          | SDRAM_SDNE1                 |
| PH7        | U13          | SDRAM_SDCKE1                |

<!-- image -->

## UM2488

## STM32H745I-DISCO and STM32H750B-DK I/O assignment

| Pin name   | Pin number   | Signal or label     |
|------------|--------------|---------------------|
| PH8        | T13          | STMOD#20            |
| PH9        | R13          | LCD_R3              |
| PH10       | P13          | STMOD#12-RST        |
| PH11       | P14          | OTG_FS2_Overcurrent |
| PH12       | R14          | STMOD#11-INT        |
| PH13       | D16          | FDCAN1_TX           |
| PH14       | B17          | FDCAN1_RX           |
| PH15       | PF6          | ARD_D9              |
| PI0        | A16          | LCD_G5              |
| PI1        | A15          | LCD_G6              |
| PI2        | B15          | ARD_D12             |
| PI3        | C14          | STMOD#8-MOSIs       |
| PI4        | A4           | SAI2_MCLKA          |
| PI5        | A3           | SAI2_SCKA           |
| PI6        | A2           | SAI2_SDA            |
| PI7        | B3           | SAI2_FSA            |
| PI8        | E4           | ARD_D7              |
| PI9        | E2           | LCD_VSYNC           |
| PI10       | F3           | MII_RX_ER           |
| PI11       | F4           | STMOD#18            |
| PI12       | H1           | LCD_HSYNC           |
| PI13       | H2           | LED2                |
| PI14       | H3           | LCD_CLK             |
| PI15       | P5           | LCD_R0              |
| PJ0        | N6           | LCD_R1              |
| PJ1        | P6           | LCD_R2              |
| PJ2        | T6           | LED1                |
| PJ3        | U6           | LCD_R4              |
| PJ4        | U7           | LCD_R5              |
| PJ5        | R12          | LCD_R6              |
| PJ6        | N15          | LCD_R7              |
| PJ7        | N14          | LCD_G0              |
| PJ8        | N13          | LCD_G1              |
| PJ9        | M14          | LCD_G2              |
| PJ10       | L14          | LCD_G3              |
| PJ11       | K14          | LCD_G4              |
| PJ12       | D11          | LCD_B0              |
| PJ13       | E10          | LCD_B1              |
| PJ14       | D10          | LCD_B2              |
| PJ15       | B10          | LCD_B3 LCD_BL       |
| PK0        | J14          |                     |

<!-- image -->

## UM2488

## STM32H745I-DISCO and STM32H750B-DK I/O assignment

| Pin name   | Pin number   | Signal or label   |
|------------|--------------|-------------------|
| PK1        | J15          | ARD_D4            |
| PK2        | H17          | LCD_G7            |
| PK3        | C8           | LCD_B4            |
| PK4        | B8           | LCD_B5            |
| PK5        | A8           | LCD_B6            |
| PK6        | C7           | LCD_B7            |
| PK7        | D7           | LCD_DE            |
| -          | L16          | DSI_CK_P          |
| -          | L17          | DSI_CK_N          |
| -          | M16          | DSI_D0_P          |
| -          | M17          | DSI_D0_N          |
| -          | K16          | DSI_D1_P          |
| -          | K17          | DSI_D1_N          |
| -          | T1           | ARD_A2            |
| -          | T2           | ARD_A3            |
| -          | R1           | ARD_A4            |
| -          | R2           | ARD_A5            |
| -          | E9           | VDD               |
| -          | E11          | VDD               |
| -          | F5           | VDD               |
| -          | G5           | VDD               |
| -          | G13          | VDD               |
| -          | H5           | VDD               |
| -          | H13          | VDD               |
| -          | J13          | VDD               |
| -          | K13          | VDD               |
| -          | L13          | VDD               |
| -          | M13          | VDD               |
| -          | N12          | VDD               |
| -          | N11          | VDD               |
| -          | N10          | VDD               |
| -          | N7           | VDD               |
| -          | L5           | VDD               |
| -          | K5           | VDD               |
| -          | E6           | VDD               |
| P11        | F1           | VDDIO_SD1         |
| P12        | E1           | VLX               |
| P13        | F2           | VSSIO_SD          |
| P14        | U11          | VCAP1             |
| P15        | D17          | VCAP2             |
| R1         | A7           | VCAP3             |

<!-- image -->

## UM2488

## STM32H745I-DISCO and STM32H750B-DK I/O assignment

| Pin name   | Pin number   | Signal or label   |
|------------|--------------|-------------------|
| R2         | N8           | VDDIO1            |
| R3         | M5           | VDDIO2            |
| R4         | U12          | VDDIO33_LDO1      |
| R5         | C17          | VDDIO33_LDO2      |
| R6         | A6           | VDDIO33_LDO3      |
| R7         | G17          | VDD50_USB         |
| R8         | F17          | VDD_USB33         |
| -          | L1           | VDDA              |
| -          | M1           | VREF+             |
| -          | B1           | VBAT              |
| -          | A1           | VSS               |
| -          | C10          | VSS               |
| -          | C13          | VSS               |
| -          | C16          | VSS               |
| -          | G16          | VSS               |
| -          | J3           | VSS               |
| -          | N16          | VSS               |
| -          | U17          | VSS               |
| -          | T12          | VSS               |
| -          | R8           | VSS               |
| -          | L9           | VSS               |
| -          | L11          | VSS               |
| -          | K10          | VSS               |
| -          | K11          | VSS               |
| -          | A17          | VSS               |
| -          | L10          | VSS               |
| -          | B6           | VSS               |
| -          | B2           | VSS               |
| -          | R2           | VSS               |
| -          | G7           | VSS               |
| -          | G8           | VSS               |
| -          | G9           | VSS               |
| -          | G10          | VSS               |
| -          | G11          | VSS               |
| -          | H7           | VSS               |
| -          | H8           | VSS               |
| -          | H9           | VSS               |
| -          | H10          | VSS               |
| -          | H11          | VSS               |
| -          | J7           | VSS               |
| -          | J8           | VSS               |

<!-- image -->

## UM2488

## STM32H745I-DISCO and STM32H750B-DK I/O assignment

| Pin name   | Pin number   | Signal or label   |
|------------|--------------|-------------------|
| -          | J9           | VSS               |
| -          | J10          | VSS               |
| -          | J11          | VSS               |
| -          | K7           | VSS               |
| -          | K8           | VSS               |
| -          | K9           | VSS               |
| -          | L7           | VSS               |
| -          | L8           | VSS               |
| -          | U1           | VSS               |
| -          | P1           | VSSA              |
| -          | N1           | VREF-             |
| -          | P17          | VDD33_DSI         |
| -          | N17          | VDD12_DSI_CAP     |
| -          | J16          | VSSDSI1           |
| -          | J17          | VSSDSI2           |
| -          | K15          | VSSDSI3           |
| -          | L15          | VSSDSI4           |
| -          | M15          | VSSDSI5           |

1. For 10 Mbit/s half-duplex MII communication, SB3 and SB4 must be ON.

<!-- image -->

## 9 STM32H745I-DISCO and STM32H750B-DK product information

## 9.1 Product marking

The product and each board composing the product are identified with one or several stickers. The stickers, located on the top or bottom side of each PCB, provide product information:

- Main board featuring the target device: product order code, product identification, serial number, and board reference with revision.

Single-sticker example:

Product order code Product identification syywwxxxxx MBxxxx-Variant-yzz

Dual-sticker example:

Product order code Product identification DT73589V1

<!-- image -->

and MBxxxx-Variant-yzz syywwxxxxx

<!-- image -->

- Other boards if any: board reference with revision and serial number.

Examples:

syywwxxxxx MBxxxx-Variant-yzz DT76507V1

or MBxxxx-Variant-yzz syywwxxxxx

<!-- image -->

On the main board sticker, the first line provides the product order code, and the second line the product identification.

On all board stickers, the line formatted as "MBxxxx-Variant-yzz" shows the board reference "MBxxxx", the mounting variant "Variant" when several exist (optional), the PCB revision "y", and the assembly revision "zz", for example B01. The other line shows the board serial number used for traceability.

Products and parts labeled as "ES" or "E" are not yet qualified or feature devices that are not yet qualified. STMicroelectronics disclaims any responsibility for consequences arising from their use. Under no circumstances will STMicroelectronics be liable for the customer's use of these engineering samples. Before deciding to use these engineering samples for qualification activities, contact STMicroelectronics' quality department.

"ES" or "E" marking examples of location:

- On the targeted STM32 that is soldered on the board (for an illustration of STM32 marking, refer to the STM32 datasheet Package information paragraph at the www.st.com website).
- Next to the ordering part number of the evaluation tool that is stuck, or silk-screen printed on the board.

Some boards feature a specific STM32 device version, which allows the operation of any bundled commercial stack/library available. This STM32 device shows a "U" marking option at the end of the standard part number and is not available for sales.

To use the same commercial stack in their applications, the developers might need to purchase a part number specific to this stack/library. The price of those part numbers includes the stack/library royalties.

<!-- image -->

or DT76508V1

<!-- image -->

or

<!-- image -->