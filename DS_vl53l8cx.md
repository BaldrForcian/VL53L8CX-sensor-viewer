**VL53L8CX** 

Datasheet 



# Low-power high-performance 8x8 multizone Time-of-Flight (ToF) sensor 



<!-- Start of picture text -->
i >><br>o yo 6 ReQS%e<br>o, °%<br><!-- End of picture text -->

## **Features** 

- New generation, multizone Time-of-Flight (ToF) sensor with low-power and enhanced distance ranging performance 

   - Multizone distance measurement capability with either 4x4 or 8x8 separate zones 

   - Autonomous low-power mode with interrupt programmable threshold to wake up the host 

   - Ranging up to 400 cm, with enhanced performance under ambient light 

   - – Multitarget detection and distance measurement in each zone 

**Product status link** VL53L8CX 

   - Histogram processing and algorithmic compensation to minimize or remove the impact of cover glass crosstalk 

   - Motion indicator for each zone to show if targets have moved and how they have moved 

   - Frame rate capability of 60 Hz 

- Fully integrated miniature module with wide field of view (FoV) 

   - New generation, high-power emitter: 940 nm invisible light VCSEL (vertical-cavity surface-emitting laser) and integrated analog driver 

   - 65° diagonal square FoV using DOEs (diffractive optical elements) on both transmitter and receiver 

   - Receiving array of SPADS (single photon avalanche diodes) 

   - Low-power microcontroller running firmware 

   - Size: 6.4 x 3.0 x 1.75 mm 

- Easy integration 

   - Single reflowable component 

   - Requires 1.8 V core supply and 3.3 V AVDD supply 

   - Optional 1.2 V or 1.8 V IOVDD interface voltage levels 

   - I²C (up to 1 MHz) or SPI (up to 3 MHz) interface 

   - Compatible with a wide range of cover glass materials 

   - Can be hidden behind a dark cover glass 

**DS14161** - **Rev 12** - **July 2025** For further information, contact your local STMicroelectronics sales office. 

www.st.com 

**VL53L8CX** 

## **Application** 

- Robotic applications in difficult environments including SLAM, wall tracking, small object detection, cliff prediction, and floor type recognition 

- System activation under ambient light for smart buildings and smart lighting. For example: user detection to wake up devices 

- Content management for tanks, loads in trucks, and waste bins 

- Liquid level monitoring 

- Gesture recognition 

- Keystone correction for video projectors 

- Devices requiring better ambient light immunity 

- Augmented reality/Virtual reality enhancement. Dual camera stereoscopy and 3D depth assistance thanks to multizone distance measurements 

- IoT and battery powered devices for user and object detection 

- LAF (laser assisted autofocus), which enhances the camera AF system speed and robustness, especially in difficult low light or low contrast scenes. 

## **Description** 

The VL53L8CX is an 8x8 multizone, ToF ranging sensor, which enhances performance under ambient light with a reduced power consumption. Based on STMicroelectronics' FlightSense technology, the sensor is designed to provide accurate ranging up to 400 cm with a 65° diagonal FoV. 

The VL53L8CX integrates a powerful new generation VCSEL, and two advanced metasurface lenses. The hardware is housed in an innovative "all in one" module. This enables a wider variety of high-performance usecases, such as low-power system activation, gesture recognition, SLAM for robotics, liquid level monitoring, and many more. 

Thanks to STMicroelectronics' patented algorithms, the VL53L8CX can detect and track multiple targets within the FoV, with a 64-zone depth measurement. The STMicroelectronics' histograms ensure a cover glass crosstalk immunity above 60 cm. 

Like all ToF sensors based on STMicroelectronics' FlightSense technology, the VL53L8CX measures an absolute distance regardless of the target color and reflectance. 

The VL53L8CX supports SPI and I²C interfaces for high frequency frame rates and short-boot times. 

The VCSEL of the VL53L8CX emits fully invisible 940 nm IR light. Such VCSEL has a Class 1 certification that is safe for the eyes. Scene browsing and multizone detection are possible with the VL53L8CX. This is due to a software customizable detection array. It detects human presence quickly and at low-power. Such detection is known as a minidepth map. 

**DS14161** - **Rev 12** 

**page 2/45** 

**VL53L8CX Acronyms and abbreviations** 

# **1 Acronyms and abbreviations** 

|**Acronym/abbreviation**|**Definition**|
|---|---|
|AF|autofocus|
|API|application programming interface|
|AR/VR|augmented reality/virtual reality|
|DOE|diffractive optical element|
|ESD|electrostatic discharge|
|FoV|field of view|
|FoI|field of illumination|
|GPIO|general-purpose input/output|
|HP|high power|
|I<sup>2</sup>C|inter-integrated circuit (serial bus)|
|LAF|laser autofocus|
|LGA|land grid array|
|LP|low power|
|MCLK|main serial clock|
|MISO|main input secondary output|
|MOSI|main output secondary input|
|NCS|chip select|
|NVM|non-volatile memory|
|PCB|printed circuit board|
|PDAF|phase detection autofocus|
|PLL|phase-locked loop|
|PVT|process, voltage, and temperature|
|POR|power on reset|
|RAM|random-access memory|
|SPAD|single photon avalanche diode|
|SW|software|
|ToF|Time-of-Flight|
|UI|user interface|
|UM|user manual|
|VCSEL|vertical-cavity surface-emitting laser|



**DS14161** - **Rev 12** 

**page 3/45** 

**VL53L8CX Product overview** 

# **2 Product overview** 

## **2.1 Technical specifications** 

**Table 1. Technical specifications** 

|**Feature**|**Detail**|
|---|---|
|Package|Optical LGA16|
|Size|6.4 x 3.0 x 1.75 mm|
|Ranging|2 to 400 cm per zone|
||AVDD: 3.3 V|
|Operating voltage|CORE_1V8: 1.8 V<br>IOVDD: 1.2/1.8 V|
|Operating temperature|-30 to 85°C|
|Sample rate|Up to 60 Hz|
|Infrared emitter|940 nm|
|I²C and SPI interface|I²C: 1 MHz serial bus, address: 0x52<br>SPI: 3 MHz|
|Operating ranging mode|Continuous or autonomous (see UM3109 for more<br>information)|



## **2.2** 

## **Field of view** 

The Rx (or collector) exclusion zone includes all module assembly tolerances. It is used to define the cover glass dimensions. The cover glass opening must be equal to or wider than the exclusion zone. 

The detection volume represents the applicative or system FoV in which a target is detected, and a distance measured. The Rx lens or the Rx aperture determines the detection volume. It is narrower than the exclusion zone. 

**Figure 1. System FoV and exclusion zone description (not to scale)** 



<!-- Start of picture text -->
Collector<br>exclusion zone —<br>| 6s:<br>57.6°<br>System FoV<br><!-- End of picture text -->

**Table 2. FoV angles** 

||**Horizontal**|**Vertical**|**Diagonal**|
|---|---|---|---|
|Detection volume|45°|45°|65°|
|Collector exclusion zone|57.6°|57.6°|85.9°|



_Note:_ 

_The detection volume depends on the following: environment and sensor configuration, target distance, reflectance, ambient light level, sensor resolution, sharpener, ranging mode, and integration time._ 

**DS14161** - **Rev 12** 

**page 4/45** 

**VL53L8CX Product overview** 

_Note: The detection volume of Table 2. FoV angles has been measured with a white 88% reflectance perpendicular target. This measurement was taken:_ 

- _In full FoV_ 

- _Located at 1 m from the sensor_ 

- _Without ambient light (dark conditions)_ 

- _With an 8x8 resolution_ 

- _With a 14% sharpener (default value)_ 

- _In continuous mode_ 

- _At 15 Hz_ 

## **2.3 Field of illumination** 

The VCSEL field of illumination (FoI) is shown in the figure below. The relative emitted signal power depends on the FoI angle. It corresponds to: 

- 43.4° x 43.4°, considering a beam with a 75% signal from the maximum. 

- 57.9° x 57.9°, considering a beam with a 10% signal from the maximum. 

**Figure 2. VL53L8CX FoI** 



<!-- Start of picture text -->
100%<br> epmisetece?: 75%<br>. Sees ye 50%<br>Boe. Senay 25%<br>0%<br>Relative<br>emitted power<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 5/45** 

**VL53L8CX Product overview** 

## **2.4 System block diagram** 

**Figure 3. VL53L8CX block diagram** 



<!-- Start of picture text -->
ToF module<br>ToF silicon<br>Single Photon<br>Avalanche Diode (SPAD)<br>SCL GND<br>Detection array<br>SDA ROM AVDD<br>Non Volatile<br>Memory<br>RAM<br>INT IOVDD<br>Microcontroller<br>Advanced<br>Ranging Core<br>VCSEL Driver<br>IR+ IR-<br>940nm<br><!-- End of picture text -->

## **2.5 Device pinout** 

Figure 4. VL53L8CX pinout (bottom view) shows the pinout of the VL53L8CX. 

**Figure 4. VL53L8CX pinout (bottom view)** 



The VL53L8CX pin description for the I²C and SPI configuration is given in Table 3. VL53L8CX pin description for I²C and SPI configuration. For the pins that support both I²C and SPI protocol, the I²C description is listed first and the SPI second. 

**DS14161** - **Rev 12** 

**page 6/45** 

**VL53L8CX Product overview** 

**Table 3. VL53L8CX pin description for I²C and SPI configuration** 

|**Pin number**|**Signal name**|**Signal type**|**Signal description**|
|---|---|---|---|
|A1|GPIO1|Digital input/output<br>(I/O)|General purpose I/O, defaults to open drain<br>output (tristate), 47 kΩ pullup resistor to IOVDD<br>required, used as INT output|
|A2|LPn|Digital input|Enables communication. Drive this pin to logic 0<br>to disable the I²C communication. Drive this pin<br>to logic 1 to enable the I²C communication. This<br>pin is typically used when you need to change<br>the I²C address in multidevice systems. If this pin<br>is not being used, or if it is interfacing via the SPI,<br>connect to IOVDD with a 47 kΩ pullup resistor.|
|A3|IOVDD|Power|1.2 V or 1.8 V I/O supply|
|A4|SDA / MOSI|Digital input/output<br>(I/O)|**I²C**: Data (bidirectional), 2.2 kΩ pullup resistor<br>required to IOVDD<br>**SPI**: Main output secondary input|
|A5|SCL/MCLK|Digital input|**I²C**: Clock (input), 2.2 kΩ pullup resistor required<br>to IOVDD<br>**SPI**: Main clock|
|A6|RSVD1|Reserved|Connect to ground|
|A7|RSVD2|Reserved|Connect to ground|
|B1|GPIO2|Digital input/output<br>(I/O)|General purpose I/O, defaults to open drain<br>output (tristate), 47 kΩ pullup resistor required to<br>IOVDD, used as SYNC input|
|B4|THERMALPAD|Ground|Connect to a ground plane to allow good thermal<br>conduction|
|B7|CORE_1V8|Power|1.8 V analog core supply|
|C1|SPI_I2C_N|Digital input|**I²C**: Low value selects I²C mode - Connect to<br>GND with 47 kΩ pulldown resistor.<br>Also used as I²C interface reset pin, active high.<br>Toggle this pin from 0 to 1, then back to 0 to<br>reset the I²C target.<br>**SPI**: Connect to IOVDD with 47 kΩ pullup<br>resistor|
|C2|NCS|Digital input|**I²C**: Not used - Connect to GND with 47 kΩ<br>pulldown resistor<br>**SPI**: Active low chip select. 47 kΩ pullup resistor<br>required to IOVDD|
|C3|GND|Ground|Ground|
|C4|AVDD|Power|3.3 V analog and VCSEL supply|
|C5|MISO|Digital output|**I²C**: Do not connect<br>**SPI**: Main input secondary output. Push-pull<br>driven to IOVDD level|
|C6|RSVD3|Reserved|Connect to ground|
|C7|Ground|Ground|Ground|



_Note: The THERMALPAD pin has to be connected to ground (for more information refer to the AN5897)._ 

_Note: All digital signals must be driven to the IOVDD level. Note: Toggling the SPI_I2C_N pin resets the sensor I²C communication only. It does not reset the sensor itself. To reset the sensor, refer to the sensor reset management procedure (UM3109)._ 

**DS14161** - **Rev 12** 

**page 7/45** 

**VL53L8CX Product overview** 

## **2.6 Application schematics** 

Figure 5. Typical application schematic for I²C shows the application schematic of the VL53L8CX in I²C protocol configuration. 



<!-- Start of picture text -->
Figure 5. Typical application schematic for I²C<br><!-- End of picture text -->



<!-- Start of picture text -->
IOVDD IOVDD<br>AVYDD 11 00nF} 100nF IOvDD<br>2.2k $2.2k S47k $47k 347k<br>AoE<br>= 248<br>7 8 Int koAl<br>8 gweteee|<br>maz f<br>Scumene TsAS_b | J] Host MCU<br>Q _ SDANOSI aS|= Ad A |<br>pal rsvo2 3 Nes ke 2<br>C6 RsvD3 og BG<br>BES Tk $47<br>is)<br>is) ToF sensor<br><!-- End of picture text -->

_Note: Capacitors on the external supplies (AVDD, CORE_1V8, and IOVDD) should be placed as close as possible to the module pins._ 

_Note: IOVDD must be set to ensure the host and the VL53L8CX operate at the same voltage levels for direct interfacing._ 

Figure 6. Typical application schematic for SPI shows the application schematic of the VL53L8CX in SPI protocol configuration. 

**DS14161** - **Rev 12** 

**page 8/45** 

**VL53L8CX Product overview** 

**Figure 6. Typical application schematic for SPI** 



<!-- Start of picture text -->
IOVDD IOVDD<br>|L 00nF 100nF lovpp<br>AVYDD<br>47k 347k 347k 347k 347k<br>oe 8<br>a 2 i 3 INT 5al<br>8 onelebL_} ff<br>SPLI2C_NaPa ffJ<br>some AS | | «zHost MCU<br>[ar6AL |RSDV1 aeMISO>assos |<br>}c6 |esvo3|Peperd etoF nes b-£2 —<br>gH9<br>OFS ATK<br>ToF sensor<br><!-- End of picture text -->

_Note: Capacitors on the external supplies (AVDD, CORE_1V8, and IOVDD) should be placed as close as possible to the module pins._ 

_Note: IOVDD must be set to ensure the host and the VL53L8CX operate at the same voltage levels for direct interfacing._ 

**DS14161** - **Rev 12** 

**page 9/45** 

**VL53L8CX Functional description** 

# **3 Functional description** 

## **3.1 Software interface** 

This section describes the software interface of the device. The host customer application controls the VL53L8CX using an application programming interface (API). The API implementation is delivered to the customer as a driver (C code and reference Linux® driver). The driver provides the customer application with a set of high level functions that allow control of the VL53L8CX firmware. This includes control of items such as device initialization, ranging start/stop, and mode select. 

**Figure 7. VL53L8CX system functional description** 



<!-- Start of picture text -->
HOST<br>eR”/<br>l2C/SPI<br><!-- End of picture text -->

## **3.2 Power state machine** 



<!-- Start of picture text -->
Figure 8. Power state machine<br><!-- End of picture text -->



<!-- Start of picture text -->
POWER<br>OFF<br>IOVDD, core_1V8<br>|B coe<br>I2C/SPI<br>command START<br>LP IDLE HP IDLE —_ RANGING<br>—_— —<br>STOP<br><!-- End of picture text -->

**Table 4. Power state description** 

|**Device state**<br>~~es~~|**Description**<br>~~ee——CSSCSCséC~~|
|---|---|
||LP (low-power) idle state with data retention<br>|
|LP idle|RAM and register content retained<br>Allow fast resume to HP (high-power)<br>I²C communication disabled if using LPn|
||HP idle state|
|HP idle|Device needs to be in HP idle state to start ranging<br>Power up state|
|Ranging|Full operation<br>VCSEL is active (pulsing)|



**DS14161** - **Rev 12** 

**page 10/45** 

**VL53L8CX Functional description** 

## **3.3 Power up sequence** 

The VL53L8CX requires three power supplies: 

- CORE_1V8: Analog core supply fixed at 1.8 V. 

- AVDD: Analog and VCSEL supply fixed at 3.3 V. 

- IOVDD: Voltage supply to the IO, which may be either 1.2 V or 1.8 V depending on the system it is integrated with. If IOVDD is 1.8 V, then the same supply may be used for both IOVDD and CORE_1V8. 

The device requires three supplies to be fully operational (AVDD, IOVDD, CORE_1V8). The device stays in reset until all three supplies are applied. Power supplies may be applied in any sequence, or all at the same time. To ensure proper operation of the module, the following minimum slew rates on the supplies (see Figure 9. Power up slew) must be met. This ensures correct operation of the power on the reset circuitry. The circuitry triggers at 0.9 V. However, the supplies should reach their operation levels in accordance with the slew rates listed in Table 5. Supply slew minimum limits. 

#### **Figure 9. Power up slew** 



<!-- Start of picture text -->
CORE_1V8 slew with stable AVD<br>AVDD Min slew rate = 0.001Vps*Hs Min operating = 1.6V i| /|<br>AVDD & CORE_1V8 i i<br>regardless of which is i | Min stew = 1.6 -0.9V/ 63ps<br>supplied frst | | s001v/us<br>CORE_1V8 Min slew rate = 0.012Vys* Min PORrising threshold = 0.9V | |<br>Min reset time = 63ys<br><!-- End of picture text -->

_Note: The minimum reset time is the minimum time required for the device RAM to load and boot up after CORE_1V8 reaches the power-on reset rising threshold. The supply must have reached the minimum operating level (1.6 V) within this time._ 

_Note: The AVDD rise time is determined by the internal analog levels, which must be stable for correct operation._ 

_Note: CORE_1V8 and IOVDD are assumed to be the same supply (1V8) in Figure 9. Power up slew. If using 1V2, then IOVDD should be applied at the same time as the other supplies._ 

**Table 5. Supply slew minimum limits** 

|**Supply status**|**AVDD slew**|**CORE_1V8 slew**|**IOVDD slew**|
|---|---|---|---|
|Start together|0.001 V/µs|0.012 V/µs|0.012 V/µs|
|AVDD stable followed by<br>CORE_1V8 and IOVDD|—|0.012 V/µs|0.012 V/µs|
|CORE_1V8 stable followed<br>by AVDD and IOVDD|0.001 V/µs|—|0.012 V/µs|
|IOVDD stable followed by<br>AVDD and CORE_1V8|0.001 V/µs|0.012 V/µs|—|



**DS14161** - **Rev 12** 

**page 11/45** 

**VL53L8CX I²C control interface** 

# **4 I²C control interface** 

This section specifies the control interface. The I²C interface uses two signals: serial data line (SDA) and serial clock line (SCL). Each device connected to the bus uses a unique address and a simple controller/target relationship exists. 

Both SDA and SCL lines are connected to a positive supply voltage using pull-up resistors located on the host. Lines are only actively driven low. A high condition occurs when lines are floating and the pull-up resistors pull lines up. When no data is transmitted both lines are high. 

The controller device performs the clock signal (SCL) generation and initiates data transfer. The I²C bus on the VL53L8CX has a maximum speed of 1 Mbit/s/s and uses a device 8-bit address of 0x52. 

**Figure 10. Data transfer protocol** 



<!-- Start of picture text -->
Start condition Acknowledge<br>&<br>TL IOOOOOO®! ale<br>scl MSB LSB Al |<br>s tg -tghtg'5\"6'7 "8 JA P|<br>Address or data byte Z.<br>Stop condition<br><!-- End of picture text -->

Information is packed in 8-bit packets (bytes) always followed by an acknowledge bit, Ac for VL53L8CX acknowledge and Am for controller acknowledge (host bus controller). The internal data is produced by sampling SDA at a rising edge of SCL. The external data must be stable during the high period of SCL. The exceptions to this are start (S) or stop (P) conditions when SDA falls or rises respectively, while SCL is high. 

A message contains a series of bytes preceded by a start condition and followed by either a stop or repeated start (another start condition but without a preceding stop condition) followed by another message. The first byte contains the device address (0x52) and also specifies the data direction. If the least significant bit is low (that is, 0x52) the message is a controller-write-to-the-target. If the lsb is set (that is, 0x53) then the message is a controller-read-from-the-target. 

**Figure 11. VL53L8CX I²C device address: 0x52** 



<!-- Start of picture text -->
MSBit LSBit<br>Pode feds fede]:fam]<br><!-- End of picture text -->

All serial interface communications with the Time-of-Flight sensor must begin with a start condition. The VL53L8CX module acknowledges the receipt of a valid address by driving the SDA wire low. The state of the read/write bit (lsb of the address byte) is stored and the next byte of data, sampled from the SDA, can be interpreted. During a write sequence, the second byte received provides a 16-bit index, which points to one of the internal 8-bit registers. 

**Figure 12. VL53L8CX data format (write)** 



<!-- Start of picture text -->
valid address<br>Start ToF sensor acknowledges Acknowledges from ToF<br>is [roonessrar fo] worse of neora fel owara elm<br>0x52 (write) J<br>Stop<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 12/45** 

**VL53L8CX I²C control interface** 

As data are received by the target, they are written bit by bit to a serial/parallel register. After each data byte has been received by the target, an acknowledge is generated, the data are then stored in the internal register addressed by the current index. 

During a read message, the contents of the register addressed by the current index is read out in the byte following the device address byte. The contents of this register are parallel loaded into the serial/parallel register and clocked out of the device by the falling edge of SCL. 

**Figure 13. VL53L8CX data format (read)** 



<!-- Start of picture text -->
0x52 (write<br>ADDRESS[7:0] INDEX[15:8] INDEX[7:0] las] |<br>s | ADDRESS{[7:0]0x53 (read) DATA|7:0] lam P |<br><!-- End of picture text -->

At the end of each byte, in both read and write message sequences, an acknowledge is issued by the receiving device (that is, the VL53L8CX for a write and the host for a read). 

A message can only be terminated by the bus controller, either by issuing a stop condition or by a negative acknowledge (that is, not pulling the SDA line low) after reading a complete byte during a read operation. The interface also supports autoincrement indexing. After the first data byte has been transferred, the index is automatically incremented by 1. The controller can therefore send data bytes continuously to the target until the target fails to provide an acknowledge or the controller terminates the write communication with a stop condition. If the autoincrement feature is used, the controller does **not** have to send address indexes to accompany the data bytes. 

**Figure 14. VL53L8CX data format (sequential write)** 



<!-- Start of picture text -->
[s]_aooressiz[as] inoexrisey [as|_noexiro1 [as<br>[__oxraror Jas] oataror fas] oararvoy as]<br><!-- End of picture text -->



<!-- Start of picture text -->
Figure 15. VL53L8CX data format (sequential read)<br>Ox €<br>S[asetsara<br>el moana el voor le<br>fs] aooressi7oy0x53 (read) as] oararro) fam) oaray7.o) am<br>[asa]<br>ora Fal oar Fo<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 13/45** 

**VL53L8CX I²C control interface** 

## **4.1 I²C interface - timing characteristics** 

Timing characteristics are shown in Table 6. I<sup>2</sup> C interface - timing characteristics for fast mode plus (1 MHz) and Table 7. I<sup>2</sup> C interface - timing characteristics for fast mode (400 kHz). Refer to Figure 16. I<sup>2</sup> C timing characteristics for an explanation of the parameters used. 

Timings are given for all process, voltage, and temperature (PVT) conditions. 

**Table 6. I**<sup>**2**</sup> **C interface - timing characteristics for fast mode plus (1 MHz)** 

|**Symbol**|**Parameter**|**Minimum**|**Typical**|**Maximum**|**Unit**|
|---|---|---|---|---|---|
|FI2C|Operating frequency|0|—|1000|kHz|
|tLOW|Clock pulse width low|0.5|—|—|µs|
|tHIGH|Clock pulse width high|0.26|—|—|µs|
|tSP|Pulse width of spikes, which are<br>suppressed by the input filter|—|—|50|ns|
|tBUF|Bus free time between<br>transmissions|0.5|—|—|µs|
|tHD.STA|Start hold time|0.26|—|—|µs|
|tSU.STA|Start setup time|0.26|—|—|µs|
|tHD.DAT|Data in hold time|0|—|0.9|µs|
|tSU.DAT|Data in setup time|50|—|—|ns|
|tR|SCL/SDA rise time|—|—|120|ns|
|tF|SCL/SDA fall time|—|—|120|ns|
|tSU.STO|Stop setup time|0.26|—|—|µs|
|Ci/o|Input/output capacitance (SDA)|—|—|10|pF|
|Cin|Input capacitance (SCL)|—|—|4|pF|
|C|Load capacitance (1V8)|—|140|550|pF|
|L|Load capacitance (1V2)|—|140|150|pF|



**DS14161** - **Rev 12** 

**page 14/45** 

**VL53L8CX I²C control interface** 

**Table 7. I**<sup>**2**</sup> **C interface - timing characteristics for fast mode (400 kHz)** 

|**Symbol**|**Parameter**|**Minimum**|**Typical**|**Maximum**|**Unit**|
|---|---|---|---|---|---|
|FI2C|Operating frequency|0|—|400|kHz|
|tLOW|Clock pulse width low|1.3|—|—|µs|
|tHIGH|Clock pulse width high|0.6|—|—|µs|
|tSP|Pulse width of spikes, which are<br>suppressed by the input filter|—|—|50|ns|
|tBUF|Bus free time between<br>transmissions|1.3|—|—|µs|
|tHD.STA|Start hold time|0.26|—|—|µs|
|tSU.STA|Start setup time|0.26|—|—|µs|
|tHD.DAT|Data in hold time|0|—|0.9|µs|
|tSU.DAT|Data in setup time|50|—|—|ns|
|tR|SCL/SDA rise time|—|—|300|ns|
|tF|SCL/SDA fall time|—|—|300|ns|
|tSU.STO|Stop setup time|0.6|—|—|µs|
|Ci/o|Input/output capacitance (SDA)|—|—|10|pF|
|Cin|Input capacitance (SCL)|—|—|4|pF|
|C|Load capacitance (1V8)|—|125|400|pF|
|L|Load capacitance (1V2)|—|125|400|pF|



**Figure 16. I**<sup>**2**</sup> **C timing characteristics** 



<!-- Start of picture text -->
stop start start stop<br>of | es | | Vin<br>|___} ____}}______________}| te ———————<br>|p fe<br>7 ~ Lome | et te |<br>SCL 1H — | i -——F| —<br>tHD.STA tHD.paT tHicH —tsu.DaT tsU.STA tsu.sTo<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 15/45** 

**VL53L8CX SPI timing specification** 

# **5 SPI timing specification** 

This section specifies the SPI control interface used to control data transfer. 

The communication interface is based on a 4-wire, serial, synchronous interface between the host (controller) and the VL53L8CX (target device). Refer to the schematics in Section 2.6: Application schematics. The 4-wire interface comprises the following four signals: 

- NCS: Chip select (active low) 

- MCLK: Main serial clock 

- MOSI: Main output secondary input, data output from controller 

- MISO: Main input secondary output, data output from target 

All signals are CMOS inputs/outputs. Their levels are in line with the IOVDD supply. The SPI modes supported are clock polarity = 1 and clock phase = 1. These modes correspond to data captured on a clock’s rising edge and data propagated on a falling edge. The controller selects the target device with the NCS. The NCS enables target transmission. It is an active low signal. After the device is selected with the falling edge of the NCS, an 8-bit command can be received. If the VL53L8CX has not been activated using the NCS chip select line, the MCLK input clock and MOSI signals are disregarded. 

The falling edge (high to low transition) of the NCS signal is required to initiate an action. The transmission ends with the rising edge (low-to-high transition). This causes the end of data transfer, and resets the internal counter and command registers. All this reinitializes the serial communication. 

While the register address is applied on the MOSI pin, the same information is mirrored on the MISO pin. 

The NCS can be reset to a noncommunication state (high) at any time, including during a transaction. Should this happen, the device resets its internal state machine. Consequently, any ongoing communications are aborted. No internal changes to the registers occur, and the interface is ready to receive a new transaction again. However, the SPI target can tolerate the MCLK being interrupted. It can resume at any point in time, without specific duration limit. 

During each SPI clock cycle, a full duplex data transmission occurs. The MOSI input is the data signal, provided by the host to the device. It carries both the address and data information in write mode. Only address information is in read mode. The controller sends a bit on the MOSI line and the target reads it. Concurrently, the target sends a bit on the MISO line and the controller reads it. This sequence is maintained even when only one-directional data transfer is intended. 

The MISO output is the data signal, provided by the device to the host. It carries the data in read mode only, and the mode register content during the address setup. Any internal register that can be written to, can also be read from. There are also read-only registers that contain device status information. For example, design revision details. A read instruction from an unused register location returns the value 0x00. A read instruction from the manufacturer’s specific registers may return any value. A write instruction to a reserved or unused register location is illegal. The effect of such a write is ignored. Transmission may continue for any number of clock cycles. When complete, the controller stops toggling the clock signal, and typically deselects the target. 

**DS14161** - **Rev 12** 

**page 16/45** 

**VL53L8CX SPI timing specification** 

**Table 8. SPI interface timing specification** 

|**Parameter**|**Symbol**|**Min.**|**Max.**|**Unit**|**Notes**|
|---|---|---|---|---|---|
|Operating frequency|F<sup>spi</sup>|—|3|MHz|MCLK|
|Time from NCS active and MCLK<br>falling edge|T<sup>ncs_to_clk</sup>|0|—|ns||
|Rise/Fall time on MISO|T<sup>riseFallMiso</sup>|—|3|ns|With 20 pF load<br>max|
|Duty cycle|Duty|40|60|%||
|Time from MOSI stable to MCLK<br>rising edge|T<sup>mosi_to_clk</sup>|16|—|ns||
|Time MOSI must remain stable<br>after MCLK rising edge|T<sup>clk_to_ncs</sup>|16|—|ns||
|Time from last MCLK rising edge<br>to NCS going inactive|T<sup>clktodat</sup>|0|—|ns||
|Propagation delay from falling<br>MCLK edge to MISO data valid|<sup>__</sup>|—|20|ns|With 20 pF load<br>max|



## **5.1** 

## **SPI write messages** 

The write timing sequence is shown in Figure 17. SPI writing timing sequence. Once the NCS selects the device, the controller sends a write command to the VL53L8CX. The controller then provides a clock to output the status. The writing sequence starts with the MOSI initial value equal to 1. The address is sent first, and the data is sent afterwards. The most significant bit is sent first (big endian format). The address length is 15 bits. Data length is 8 bits. 

**Figure 17. SPI writing timing sequence** 



<!-- Start of picture text -->
Nes ii i<br>MCLK {7 i<br>Most yiy Kaw as mo o7 X08 05 (ba X oa o2 X01 Bo<br><!-- End of picture text -->

If the host continues to transmit data beyond the first 8 data bits, then the target goes into autoincrement write mode. The autoincrement write timing sequence is shown in Figure 18. SPI autoincrement write sequence. The MOSI initial value is 1. The address is incremented automatically and internally by the target. Subsequent data bits correspond to incrementing addresses. 

**Figure 18. SPI autoincrement write sequence** 



<!-- Start of picture text -->
Tem onee<br>ma<br>Nes j<br>MCLK LA | j<br> MLACosuUGUGUGouGGUOlaUGUGU UG<br>address address + 1 address+ n<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 17/45** 

**VL53L8CX SPI timing specification** 

## **5.2 SPI read messages** 

The controller sends the read command to the VL53L8CX. The controller then provides a clock to output the status. 

In read mode, the target writes the data to the controller. Transmission is ended by the controller. The reading sequence starts with the first value of the MOSI equal to 0. The most significant bit is sent first (big endian format). Once the last bit of the address has been received, the device fetches the data internally. The device then presents the data onto the MOSI pin by the next falling MCLK edge (half the MCLK period). This enables the host to sample the data on the following rising edge. Once 8 bits of data have been received, the host sets the NCS high. This terminates the process. More details of the SPI read timing are shown in Figure 19. SPI read timing. 

**Figure 19. SPI read timing** 



<!-- Start of picture text -->
ncS /—<br>yp<br>MCLK [—<br>most 0 (Ata A138, (a0 i lt Di a |i<br>MISO a ) D6) DS) D4) D3) D2) D1 ) DO<br>DATA MUST BE AVAILABLE ON<br>NEXT CLOCK AFTER<br>ADDRESSING<br><!-- End of picture text -->

If the host continues to toggle the MCLK after the last data bit has been read, the target goes into autoincrement read mode. In this mode, the address is automatically incremented by the target, and the read data are transmitted sequentially to the controller on the MISO line. More details of the SPI autoincrement read mode are shown in Figure 20. SPI autoincrement read sequence. 

**Figure 20. SPI autoincrement read sequence** 



<!-- Start of picture text -->
ncs ~<br>MLK AT IVAN ANA AAAA RAR AAA AY<br>Miso | 07 | 06 }ps | 4 \ os | D2 { 1 {po) 07 | v6 | 0s | va ) p3 | 02 1! bo}—<br>ADDRESS ADDRESS + 1<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 18/45** 

**VL53L8CX Thermal characteristics** 

# **6 Thermal characteristics** 

## **6.1 Absolute maximum rating (TSTG)** 

**Warning:** _Stresses above those listed in the following table may cause permanent damage to the device. These are stress ratings only. Functional operation of the device is not implied at these or any other conditions above those indicated in the operational sections of the specification. Exposure to absolute maximum rating conditions for extended periods may affect device reliability._ 

The storage temperature (TSTG) is the ambient temperature at which the device can be stored with no voltage applied. 

**Table 9. Absolute maximum rating conditions** 

|**Parameter**|**Min.**|**Max.**|**Unit**|
|---|---|---|---|
|Storage temperature (TSTG)|-40|125|°C|



## **6.2 Ambient operating temperature** 

The ambient operating temperature is the temperature at which the device may be powered and can operate without any damage. 

**Table 10. Recommended operating temperature** 

|**Parameter**|**Min.**|**Max.**|**Unit**|
|---|---|---|---|
|Ambient operating temperature|-30|85|°C|



**DS14161** - **Rev 12** 

**page 19/45** 

**VL53L8CX Electrical characteristics** 

# **7 Electrical characteristics** 

## **7.1 Absolute maximum ratings** 

**Table 11. Absolute maximum ratings** 

|**Parameter**|**Min.**|**Typ.**|**Max.**|**Unit**|
|---|---|---|---|---|
|AVDD|-0.5|—|3.47||
|CORE_1V8|-0.5|—|1.98|V|
|IOVDD|-0.5|—|1.98||



_Note: Stresses above those listed above may cause permanent damage to the device. This is a stress rating only. Functional operation of the device at these or any other conditions above those indicated in the operational sections of the specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability._ 

## **7.2 Recommended operating conditions** 

**Table 12. Recommended operating conditions** 

|**Parameter**|**Min.**|**Typ.**|**Max.**|**Unit**|
|---|---|---|---|---|
|AVDD supply|3.13|3.3|3.47||
|CORE_1V8 supply|1.62|1.8|1.98|V|
|IOVDD supply with 1.2 V configuration|1.08|1.2|1.32||
|IOVDD supply with 1.8 V configuration|1.62|1.8|1.98||



_Note: All three supplies are independent._ 

_Note: When IOVDD is 1.8 V, it is recommended to use the same supply as CORE_1V8._ 

## **7.3** 

## **Electrostatic discharge (ESD)** 

The VL53L8CX is compliant with the ESD values presented in Table 13. ESD performance. 

**Table 13. ESD performance** 

|**Parameter**|**Specification**|**Conditions**|
|---|---|---|
|Human body model|JEDEC JS-001-2014|± 2 kV, 1500 Ω, 100 pF|
|Charged body model|JEDEC JS-001-2014|± 500 V|



**DS14161** - **Rev 12** 

**page 20/45** 

**VL53L8CX Electrical characteristics** 

## **7.4 Current consumption** 

The current consumption values are given in Table 14. Current consumption. 

- Typical values quoted are for nominal voltage, process, and temperature (23°C). 

- Maximum values are quoted for the worst case conditions (process, voltage, and temperature), unless stated otherwise (85°C) 

**Table 14. Current consumption** 

||||**Average curre**<br>|**nt consumptio**<br>|**n**<br>|||
|---|---|---|---|---|---|---|---|
|**Device state**|**AV**|**DD**|**COR**|**E_1V8**|**IOV**|**DD**|**Unit**|
||**Typ.**|**Max.**|**Typ.**|**Max.**|**Typ.**|**Max.**||
|LP idle|55|390|0.01|0.5|0.5|2|µA|
|HP idle|1|1.6|3|17|0.0003|0.002||
|Active<br>ranging|43|50|50|80|0.003|0.006|mA|



_Note: Active ranging is when the device is actively ranging. The current consumption is not affected by a 4x4 or 8x8 zone configuration._ 

- _CORE_1V8 peak current is the average value +10 mA._ 

- _AVDD peak current is the average current +10 mA._ 

- _IOVDD peak current is the average value +10 mA._ 

**Table 15. Example of typical power consumption in continuous mode** 

|**Parameter**|**AVDD 3.3 V**<br>**IOVDD/CORE_1V8 1.8V**|**Unit**|
|---|---|---|
|Continuous mode (4x4 or 8x8 mode)|215|mW|



**Table 16. Example of typical power consumption in autonomous mode** 

|**Parameter**|**AVDD 3.3 V**<br>**IOVDD/CORE_1V8 1.8V**|**Unit**|
|---|---|---|
|4x4 mode 1 Hz frame rate with 5 ms integration time|1.6||
|4x4 mode 5 Hz frame rate with 5 ms integration time<br>8x8 mode 1 Hz frame rate with 5 ms integration time|12.5<br>6.7|mW|
|8x8 mode 5 Hz frame rate with 5 ms integration time|32.3||



**DS14161** - **Rev 12** 

**page 21/45** 

**VL53L8CX Electrical characteristics** 

## **7.5 Digital input and output** 

Table 17. I²C, SPI, INT, and SYNC summarize the digital I/O electrical characteristics. 

**Table 17. I²C, SPI, INT, and SYNC** 

|**Symbol**|**Parameter**|**IOVDD configuration**|**Min.**|**Max.**|**Unit**|
|---|---|---|---|---|---|
|V<sup>IL</sup>|Low-level input voltage|1.2/1.8V|-0.3|0.3*IOVDD||
|V<sup>IH</sup>|High-level input voltage|V1.2/1.8V|0.7*IOVDD|IOVDD + 0.3|V|
|V<sup>OL</sup>|Low-level output voltage (IOUT = 4 mA)|1.2/1.8V|—|0.2*IOVDD||
|V<sup>OH</sup>|High-level output voltage (IOUT = 4 mA)|1.2/1.8V|0.8*IOVDD|—||



_Note: The IOUT is not applicable for open drain pins._ 

**DS14161** - **Rev 12** 

**page 22/45** 

**VL53L8CX Ranging performances** 

# **8 Ranging performances** 

## **8.1 Zone mapping** 

### **8.1.1 Zone mapping 4x4** 

Figure 21. Zone mapping in 4x4 mode shows the zone definition in 4x4 mode. There are 16 zones in total. They increment along a row first before starting a new row. The physical view is from the device top into the lens. The number of zones, as indicated in Figure 21. Zone mapping in 4x4 mode, corresponds to the zone IDs returned by the sensor. 

**Figure 21. Zone mapping in 4x4 mode** 



<!-- Start of picture text -->
Cc<br>(a 12. 15<br>INNER<br>o 3<br>(@ (s<br>C= Corner zones<br>INNER = all zones not<br>identified as the corner<br><!-- End of picture text -->

### **8.1.2 Zone mapping 8x8** 

Figure 22. Zone mapping in 8x8 mode shows the zone definition in 8x8 mode. There are 64 zones in total. They increment along a row first before starting a new row. The physical view is from the device top into the lens. The number of zones, as indicated in Figure 22. Zone mapping in 8x8 mode, correspond to the zone IDs returned by the sensor to the host. 

**Figure 22. Zone mapping in 8x8 mode** 



<!-- Start of picture text -->
c Cc 56 63<br>ie} 7<br>Cc Cc<br>C = Corner zones<br>INNER= all zones not<br>identified as the corner<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 23/45** 

**VL53L8CX Ranging performances** 

### **8.1.3 Effective zone orientation** 

The VL53L8CX module includes a lens over the Rx aperture, which flips (horizontally and vertically) the captured image of the target. Consequently, the zone identified as zone 0, in the bottom left of the SPAD array (see Figure 23. Effective orientation), is illuminated by a target. This target is located at the top right-hand side of the scene. 

#### **Figure 23. Effective orientation** 



<!-- Start of picture text -->
‘SPAD array zone ID<br>Because ofthe Rx lone, Zone ID O thats atthe<br>bottom left of the SPAD array is illuminated by the<br>Target at the top-right side<br>Rx IX 1213/14 15<br>4.5\6 17<br>=) 8 9 10 11<br>IN A1 0 1 2 3<br>Resolution=16 (4x4)<br><!-- End of picture text -->

## **8.2 Continuous ranging mode** 

### **8.2.1 Measurement conditions** 

The following criteria and test conditions apply to all the characterization results detailed in this section unless specified otherwise: 

- The specified target fills 100% of the FoV of the device (in all zones). 

- Targets used are Munsell N4.75 (17%), Munsell N8.25 (54%), and Munsell N9.5 (88%). 

- AVDD is 3.3 V, IOVDD is 1.8 V, and CORE_1V8 is 1.8 V. 

- Nominal ambient temperature is 23°C. 

- Maximum range capability is based on a 90% detection rate.<sup>(1)</sup> 

- Range accuracy figures are based on 2.7 sigma. This means that 99.3% of measurements are within the specified accuracy. 

- Tests are performed in the dark and at 2 W/m<sup>2</sup> target illumination (940 nm). A 2 W/m<sup>2</sup> target irradiance at 940 nm is equivalent to 5 kLux daylight. 

- All tests are performed without cover glasses with a crosstalk margin set to 0 kcps. 

- The sensor relies on default calibration data. 

- The device is controlled through the API using the default driver settings. 

_1. Detection rate is a statistical value indicating the worst case percentage of measurements that return a valid ranging. For example, taking 1000 measurements with a 90% detection rate, gives 900 valid distances. The 100 other distances may be outside the specification, or flagged with an invalid target status._ 

**DS14161** - **Rev 12** 

**page 24/45** 

**VL53L8CX Ranging performances** 

### **8.2.2 Maximum ranging distance 4x4** 

Table 18. Maximum ranging capabilities when ranging continuously at 30 Hz shows the maximum ranging capability of the VL53L8CX under different conditions. Refer to Section 8.2.1: Measurement conditions for the general test conditions. 

**Table 18. Maximum ranging capabilities when ranging continuously at 30 Hz** 

|**Target reflectance level. Full**<br>**FoV (reflectance %)**|**Zone**|**Dark**|**Ambient light (5 kLux)**|
|---|---|---|---|
|White taret (88%)|Inner|Typical 4000 mm<br>Minimum 4000 mm|Typical 2850 mm<br>Minimum 2850 mm|
|g|Corner|Typical 4000 mm<br>Minimum 4000 mm|Typical 2850 mm<br>Minimum 2700 mm|
|Liht ra taret (54%)|Inner|Typical 4000 mm<br>Minimum 4000 mm|Typical 2600 mm<br>Minimum 2550 mm|
|g gy g|Corner|Typical 4000 mm<br>Minimum 4000 mm|Typical 2500 mm<br>Minimum 2400 mm|
||Inner|Typical 4000 mm<br>Minimum 4000 mm|Typical 1650 mm<br>Minimum 1600 mm|
|Gray target (17%)|Corner|Typical 3950 mm<br>Minimum 3900 mm|Typical 1550 mm<br>Minimum 1500 mm|



### **8.2.3** 

### **Maximum ranging distance 8x8** 

Table 19. Maximum ranging capabilities when ranging continuously at 15 Hz shows the maximum ranging capability of the VL53L8CX under different conditions. Refer to Section 8.2.1: Measurement conditions for the general test conditions. 

**Table 19. Maximum ranging capabilities when ranging continuously at 15 Hz** 

|**Target reflectance level. Full**<br>**FoV (reflectance %)**|**Zone**|**Dark**|**Ambient light (5 kLux)**|
|---|---|---|---|
|White taret (88%)|Inner|Typical 4000 mm<br>Minimum 4000 mm|Typical 1550 mm<br>Minimum 1100 mm|
|g|Corner|Typical 3950 mm<br>Minimum 2900 mm|Typical 1400 mm<br>Minimum 1100 mm|
|Liht  tt 54%|Inner|Typical 3300 mm<br>Minimum 2350 mm|Typical 1400 mm<br>Minimum 1000 mm|
|g gray arge ()|Corner|Typical 3100 mm<br>Minimum 2100 mm|Typical 1250 mm<br>Minimum 950 mm|
|Gra taret (17%)|Inner|Typical 2450 mm<br>Minimum 1500 mm|Typical 1150 mm<br>Minimum 900 mm|
|y g|Corner|Typical 1950 mm<br>Minimum 1300 mm|Typical 950 mm<br>Minimum 700 mm|



**DS14161** - **Rev 12** 

**page 25/45** 

**VL53L8CX Ranging performances** 

### **8.2.4 Range accuracy in continuous mode** 

Figure 24. Range accuracy vs distance illustrates how range accuracy is defined over distance. 

**Figure 24. Range accuracy vs distance** 



<!-- Start of picture text -->
ry oo<br>1S) vo<br>cy<br>£a<br>ne] Yo<br>2 iL,<br>Ba} tmm 44<br>o G<br>®o Za<br>Si 200mm<br>Actual distance (mm)<br><!-- End of picture text -->

**Table 20. Range accuracy in continuous mode** 

|**Mode**<br>|**Distance**<br>|**Target reflectance**<br>|**Dark (0 kLux)**<br>|**Ambient light (5 kLux)**<br>|
|---|---|---|---|---|
|||White target (88%)<br>|±10 mm<br>|±12 mm<br>|
||20-200 mm|Light gray target (54%)|±9 mm|±11 mm|
|4x4 at 30 Hz||Gray target (17%)|±8 mm|±10 mm|
|||White target (88%)|±3%|±4%|
||200-4000 mm|Light gray target (54%)|±4%|±6%|
|||Gray target (17%)|±4%|±7%|
|||White target (88%)|±11 mm|±10 mm|
||20-200 mm|Light gray target (54%)|±12 mm|±13 mm|
|88 t 15 H||Gray target (17%)|±12 mm|±14 mm|
|x a  z||White target (88%)|±5%|±5%|
||200-4000 mm|Light gray target (54%)|±5%|±6%|
|||Gray target (17%)|±5%|±8%|



_The accuracy of the corner zone data compared to the center 4 zones may degrade by up to 4%._ 

_Note: The accuracy of the corner zone data compared to the center 4 zones may degrade by up to 4%. Note: The accuracy in Table 20. Range accuracy in continuous mode assumes a correctly mounted module. Final assemblies should include additional tolerance for PCB assembly tilt, and mounting of the PCB in a product housing. Typically an additional 1~2%._ 

**DS14161** - **Rev 12** 

**page 26/45** 

**VL53L8CX Ranging performances** 

## **8.3 Autonomous ranging mode** 

### **8.3.1 Measurement conditions** 

The following criteria and test conditions apply to all the characterization results detailed in this section unless specified otherwise: 

- The specified target fills 100% of the FoV of the device (in all zones). 

- Targets used are Munsell N4.75 (17%), Munsell N8.25 (54%), and Munsell N9.5 (88%). 

- AVDD is 3.3 V, IOVDD is 1.8 V, and CORE_1V8 is 1.8 V. 

- Nominal ambient temperature is 23°C. 

- Maximum range capability is based on a 90% detection rate.<sup>(1)</sup> 

- Range accuracy figures are based on 2.7 sigma. This means that 99.3% of measurements are within the specified accuracy. 

- Tests are performed in the dark and at 2 W/m<sup>2</sup> target illumination (940 nm). A 2 W/m<sup>2</sup> target irradiance at 940 nm is equivalent to 5 kLux daylight. 

- All tests are performed without cover glasses with a crosstalk margin set to 0 kcps. 

- The sensor relies on default calibration data. 

- The device is controlled through the API using the default driver settings. 

_1. Detection rate is a statistical value indicating the worst case percentage of measurements that return a valid ranging. For example, taking 1000 measurements with a 90% detection rate, gives 900 valid distances. The 100 other distances may be outside the specification, or flagged with an invalid target status._ 

### **8.3.2 Maximum ranging distance 4x4** 

Table 21. Maximum ranging capabilities when ranging with autonomous mode at 1 Hz – 4x4 – integration time 5 ms shows the maximum ranging capability of the VL53L8CX under different conditions. Refer to Section 8.2.1: Measurement conditions for the general test conditions. 

**Table 21. Maximum ranging capabilities when ranging with autonomous mode at 1 Hz – 4x4 – integration time 5 ms** 

|**Target reflectance level. Full**<br>**FoV (reflectance %)**|**Zone**|**Dark**|**Ambient light (5 klx)**|
|---|---|---|---|
|White taret (88%)|Inner|Typical 4000 mm<br>Minimum 4000 mm|Typical 1550 mm<br>Minimum 1100 mm|
|g|Corner|Typical 4000 mm<br>Minimum 4000 mm|Typical 1400 mm<br>Minimum 1100 mm|
|Liht ra taret (54%)|Inner|Typical 4000 mm<br>Minimum 4000 mm|Typical 1450 mm<br>Minimum 1100 mm|
|g gy g|Corner|Typical 3700 mm<br>Minimum 3500 mm|Typical 1300 mm<br>Minimum 1100 mm|
|Gra taret (17%)|Inner|Typical 3000 mm<br>Minimum 3000 mm|Typical 1350 mm<br>Minimum 1100 mm|
|y g|Corner|Typical 2550 mm<br>Minimum 2400 mm|Typical 1200 mm<br>Minimum 1000 mm|



**DS14161** - **Rev 12** 

**page 27/45** 

**VL53L8CX Ranging performances** 

### **8.3.3 Maximum ranging distance 8x8** 

Table 22. Maximum ranging capabilities when ranging with autonomous mode at 1 Hz – 8x8 – integration time 5 ms shows the maximum ranging capability of the VL53L8CX under different conditions. Refer to Section 8.2.1: Measurement conditions for the general test conditions. 

**Table 22. Maximum ranging capabilities when ranging with autonomous mode at 1 Hz – 8x8 – integration time 5 ms** 

|**Target reflectance level. Full**<br>**FoV (reflectance %)**|**Zone**|**Dark**|**Ambient light (5 klx)**|
|---|---|---|---|
|Whit tt 88%|Inner|Typical 3600 mm<br>Minimum 2400 mm|Typical 1250 mm<br>Minimum 1000 mm|
|e arge ()|Corner|Typical 2850 mm<br>Minimum 1700 mm|Typical 1150 mm<br>Minimum 800 mm|
|Liht  tt 54%|Inner|Typical 2600 mm<br>Minimum 1900 mm|Typical 1100 mm<br>Minimum 900 mm|
|g gray arge ()|Corner|Typical 2200 mm<br>Minimum 1350 mm|Typical 1000 mm<br>Minimum 750 mm|
|G tt 17%|Inner|Typical 1400 mm<br>Minimum 1200 mm|Typical 850 mm<br>Minimum 800 mm|
|ray arge ()|Corner|Typical 1350 mm<br>Minimum 900 mm|Typical 700 mm<br>Minimum 700 mm|



**DS14161** - **Rev 12** 

**page 28/45** 

**VL53L8CX Ranging performances** 

### **8.3.4 Range accuracy in autonomous mode** 

Figure 25. Range accuracy vs distance illustrates how range accuracy is defined over distance. 

**Figure 25. Range accuracy vs distance** 



<!-- Start of picture text -->
ry oo<br>1S) vo<br>cy<br>£a<br>ne] Yo<br>2 iL,<br>Ba} tmm 44<br>o G<br>®o Za<br>Si 200mm<br>Actual distance (mm)<br><!-- End of picture text -->

**Table 23. Range accuracy in autonomous mode** 

|**Mode**<br>|**Distance**<br>|**Target reflectance**<br>|**Dark (0 kLux)**<br>|**Ambient light (5 kLux)**<br>|
|---|---|---|---|---|
|||White target (88%)<br>|±11 mm<br>|±12 mm<br>|
||20-200 mm|Light gray target (54%)|±10 mm|±12 mm|
|4x4 at 1 Hz and 5 ms||Gray target (17%)|±10 mm|±14 mm|
|integration time||White target (88%)|±3%|±5%|
||200-4000 mm|Light gray target (54%)|±4%|±6%|
|||Gray target (17%)|±4%|±8%|
|||White target (88%)|±10 mm|±10 mm|
||20-200 mm|Light gray target (54%)|±10 mm|±12 mm|
|8x8 at 1 Hz and 5 ms||Gray target (17%)|±11 mm|±14 mm|
|integration time||White target (88%)|±5%|±6%|
||200-4000 mm|Light gray target (54%)|±6%|±8%|
|||Gray target (17%)|±6%|±11%|



_Note: Note:_ 

_The accuracy of the corner zone data compared to the center 4 zones may degrade by up to 4%._ 

_The accuracy in Table 23. Range accuracy in autonomous mode assumes a correctly mounted module. Final assemblies should include additional tolerance for a PCB assembly tilt, and mounting of the PCB in a product housing. Typically an additional 1~2%._ 

**DS14161** - **Rev 12** 

**page 29/45** 

**VL53L8CX Ranging performances** 

## **8.4 Range offset drift over temperature** 

Self-heating or a change in ambient temperature increases silicon temperature. This results in a range offset drift. This may be minimized by performing a periodic autocalibration, resulting in a typical drift of 0.1 mm/°C. The autocalibration is done automatically when a new ranging session is started. A stop/start of the device is required if the device is already streaming. 

**DS14161** - **Rev 12** 

**page 30/45** 

**VL53L8CX Outline drawings** 

# **9 Outline drawings** 

The figures below give details of the VL53L8CX module. All values are given in millimeters. _Note: The module drawings below are based on DM00891572 rev 2.0._ 

**Figure 26. Outline drawing (1/4)** 



<!-- Start of picture text -->
[| Bs aes<br>8 | sheai be<br>eek ae<br>2 Bg<br>‘ A LSE<br>| I E<br>ons<br>am! tda0<br><!-- End of picture text -->

_Note: SM stands for solder mask._ 

_Note: A thermal pad is required on the application board for thermal dissipation. For more information, refer to AN5897._ 

_Note: For more information, refer to the pin description in Section 2.5: Device pinout._ 

**DS14161** - **Rev 12** 

**page 31/45** 

**VL53L8CX Outline drawings** 

**Figure 27. Outline drawing (2/4)** 



<!-- Start of picture text -->
6.200 3) o<br>‘SUBSTRATE X sg} 8<br>14x 0.500 +0.030 2.316 40.030 gs)a) s3re<br>js<br>ee oo<br>2.115 40.030 P|<br>1.400 +0.030 a z Ro<br>1.050 #0.030 3 5<br>Zz ;3<br>2x 0.535 #0.030 5a<br>0<br>(-0.200<br>-0.515 £0.0300.423 —<br>(0.615<br>lw<br>sy 8 8 Ble ale<br>gg2°gsg8 82 8s be 8 8 sieE \sig(ls<br>tateae 9° 853 g a Ble |S/5<br>3 a3 g bd ele Jp<br>sz < c<br>32 0.165 20.087 <<br>PAD TO SUBSTRATE<br>0.700 +0.075<br>PAD TO CAP OUTLINE<br><!-- End of picture text -->

_Note: For more information, refer to the pin description in Section 2.5: Device pinout._ 

**Figure 28. Outline drawing (3/4) - option with liner** 



**Caution:** _For sensors with the liner option, the liner must be removed during assembly of the customer device, just before mounting the cover glass. The liner is compliant with reflow at 260°C (as per JEDEC-STD-020E)._ 

**DS14161** - **Rev 12** 

**page 32/45** 

**VL53L8CX Outline drawings** 

**Figure 29. Outline drawing (4/4) - Exclusion cones** 



<!-- Start of picture text -->
|<br>ae _ ; wee—e ae<br><!-- End of picture text -->

**DS14161** - **Rev 12** 

**page 33/45** 

**VL53L8CX Laser safety considerations** 

# **10 Laser safety considerations** 

The VL53L8CX contains a laser emitter and corresponding drive circuitry. The laser output is designed to meet Class 1 laser safety limits under all reasonably foreseeable conditions including single faults. This is in compliance with IEC 60825-1:2014. 

Do not increase the laser output power by any means. Do not use any optics to focus the laser beam. 

**Caution:** _Use of controls or adjustments, or performance of procedures other than those specified herein may result in hazardous radiation exposure._ 

#### **Figure 30. Class 1 laser label** 



The VL53L8CX complies with: 

- IEC 60825-1:2014 

- 21 CFR 1040.10 and 1040.11 except for conformance with IEC 60825-1:2014 as described in Laser Notice No.56, dated May 8, 2019 

- EN 60825-1:2014 including EN 60825-1:2014/A11:2021, 

- EN 50689:2021 except for the requirement of clause 5 from EN50689 regarding child appealing products. If designing a child appealing product, contact ST Technical Application Support. 

**DS14161** - **Rev 12** 

**page 34/45** 

**VL53L8CX Packing and labeling** 

# **11 Packing and labeling** 

## **11.1 Product marking** 

There are two types of product marking: 

- The first is on the backside of the module as shown in Figure 27. Outline drawing (2/4). 

- The second is on the corner of the module cap as shown in Figure 31 below. 

#### **Product marking on the backside of the module** 

This is a two-zone product marking. The first marking is the silicon product code. The second is the internal tracking code. 

#### **Product marking on the corner of the module cap** 

This is a 2D marking. Note that the code aligns with pin C7 of the module and is not an indicator of pin 1. 

**Figure 31. 2D marking product code on module cap** 



## **11.2 Inner box labeling** 

The labeling follows STMicroelectronics' standard packing acceptance specification. The following information is on the inner box label: 

- Assembly site 

- Sales type 

- Quantity 

- Trace code 

- Marking 

- Bulk ID number 

## **11.3** 

## **Packing** 

At the customer/subcontractor level, it is recommended to mount the device in a clean environment. To help avoid any foreign material contamination at final assembly level, the modules are shipped in a tape and reel format. 

**DS14161** - **Rev 12** 

**page 35/45** 

**VL53L8CX Packing and labeling** 

## **11.4 Tape outline drawing** 

**Figure 32. VL53L8CX tape and reel packaging drawing** 



<!-- Start of picture text -->
0.3040.05(7 #1.540.1/0{00) 38 2.002oe<br>prob 6 - Pr -G--+ GHg<br>¢| 2 & 7<br>he = LU |<br>af3 I aa<br>A ©<br>1.95(Ko) B Songer 1.50mi (01)<br>Section B-B Se<br>ET rnstocion *So 3 USERDIRECTIONFEED<br>Section A—A<br><!-- End of picture text -->

**Caution:** _For sensors with the liner option, the liner must be removed during assembly of the customer device, just before mounting the cover glass. The liner is compliant with reflow at 260°C (as per JEDEC-STD-020E)._ 

**DS14161** - **Rev 12** 

**page 36/45** 

**VL53L8CX Handling, moisture, and reflow precautions** 

# **12 Handling, moisture, and reflow precautions** 

## **12.1 Recommended solder pad dimensions** 

**Figure 33. Recommended solder pattern** 



<!-- Start of picture text -->
SOLDER PATTERN<br>(VIEW THROUGH TOP OF MODULE)<br>2.316 20.030<br>14x 0.500 £0.030 1.158 THERMAL PAD<br>Ooaeaoodgea<br>Sl g 2x 0.535 20.030<br>3 3 eer<br>5<br>|© DUUUUU<br>§<br>a 1.342 0.750NON  £0.030CUMULATIVE PITCH 0.5000.435<br>0.600<br><!-- End of picture text -->

## **12.2 Shock precautions** 

Sensor modules house numerous internal components that are susceptible to shock damage. If a unit is subject to excessive shock, is dropped on the floor, or a tray/reel of units is dropped on the floor, it must be rejected, even if no apparent damage is visible. 

## **12.3** 

## **Part handling** 

Handling must be done with nonmarring ESD safe carbon, plastic, or teflon tweezers. Ranging modules are susceptible to damage or contamination. The customer is advised to use a clean assembly process until a protective cover glass is mounted. 

## **12.4** 

## **Compression force** 

A maximum compressive load of 25 N should be applied on the module. 

## **12.5** 

## **Moisture sensitivity level** 

Moisture sensitivity is level 3 (MSL) as described in IPC/JEDEC JSTD-020-C. 

For devices that are classified to the levels defined in JEDEC JSTD-020-C, JEDEC JSTD-033-C provides: 

- Manufacturers and users with standardized methods for handling, packing, and shipping. 

- Standardized methods for using moisture/reflow and process sensitive devices. 

**DS14161** - **Rev 12** 

**page 37/45** 

**VL53L8CX Handling, moisture, and reflow precautions** 

## **12.6 Pb-free solder reflow process** 

Table 24. Recommended solder profile and Figure 34. Solder profile show the recommended and maximum values for the solder profile. 

Customers have to tune the reflow profile depending on the PCB, solder paste, and material used. We expect customers to follow the “recommended” reflow profile, which is specifically tuned for the VL53L8CX package. For any reason, if a customer must perform a reflow profile, which is different from the “recommended” one (especially where the peak temperature is > 240°C), the new profile must be qualified by the customer at their own risk. The profile has to be within the “maximum” profile limit described in Table 24. Recommended solder profile. 

**Table 24. Recommended solder profile** 

|**Parameters**|**Recommended**|**Maximum**|**Units**|
|---|---|---|---|
|Minimum temperature (TSmin)|130|150|°C|
|Maximum temperature (TSmax)|200|200|°C|
|Time ts(TSmin to TSmax)|90-110|60-120|s|
|Temperature (TL)|217|217|°C|
|Time (tL)|55-65|55-65|s|
|Ramp up|2|3|°C/s|
|Temperature (Tp-10)|—|235|°C|
|Time (tp-10)|—|10|s|
|Ramp up|—|3|°C/s|
|Peak temperature (Tp)|240|260|°C|
|Time to peak|300|300|s|
|Ramp down (peak to TL)|-4|-6|°C/s|



**Figure 34. Solder profile** 



<!-- Start of picture text -->
Tp |<br>Tato | a eee i ‘<br>| toro<br>Tea<br>Teme WE<br>ts<br>timeto peak<br><!-- End of picture text -->

_Note: The component should be limited to a maximum of three passes through this solder profile._ 

_Note: As the VL53L8CX package is not sealed, only a dry reflow process should be used (such as convection reflow). Vapor phase reflow is not suitable for this type of optical component._ 

_Note: The VL53L8CX is an optical component and as such, it should be treated carefully. This typically includes using a ‘no-wash’ assembly process._ 

**DS14161** - **Rev 12** 

**page 38/45** 

**VL53L8CX Package information** 

# **13 Package information** 

To meet environmental requirements, ST offers these devices in different grades of ECOPACK packages, depending on their level of environmental compliance. ECOPACK specifications, grade definitions, and product status are available at: www.st.com. ECOPACK is an ST trademark. 

**DS14161** - **Rev 12** 

**page 39/45** 

**VL53L8CX Ordering information** 

# **14 Ordering information** 

The VL53L8CX is currently available in the format below. More detailed information is available on request. 

**Table 25. Order codes** 

|**Order codes**|**Package**|**Packing**|**Minimum order quantity**|
|---|---|---|---|
|VL53L8CXV0GC/1|Optical LGA16 with liner|Tape and reel|3600 pcs|
|VL53L8CXV9GC/1|Optical LGA16 without liner|Tape and reel|3600 pcs|



**DS14161** - **Rev 12** 

**page 40/45** 

**VL53L8CX** 

## **Revision history** 

**Table 26. Document revision history** 

|**Date**|**Version**|**Changes**|
|---|---|---|
|22-Dec-2022|1|Initial release|
|16-Mar-2023|2|UpdatedSection 10: Laser safety considerations<br>UpdatedSection 11.1: Product marking|
|27-Apr-2023|3|Modified SPI maximum value to 3 MHz in_Features_,Table 1. Technical<br>specificationsandTable 8. SPI interface timing specification.<br>UpdatedFigure 6. Typical application schematic for SPI|
|05-Jun-2023|4|Modified terms master/slave to controller/target, MOSI: main output secondary<br>input, and MISO: main input secondary output.<br>Added a + before average value of 10 mASection 7.4: Current consumption.|
|21-Jun-2023|5|Table 25. Order codes: the optical package LGA16 is available with the liner<br>(not without it).|
|27-Jul-2023|6|UpdatedFigure 6. Typical application schematic for SPI.|
|08-Aug-2023|7|Updated signal descriptions for C1 and C2 pins inTable 3. VL53L8CX pin<br>description for I²C and SPI configuration.|
|09-Apr-2024|8|Updated the signal description for A2 pin inTable 3. VL53L8CX pin<br>description for I²C and SPI configuration.<br>Modified the toggling pin name in the last note ofSection 2.5: Device pinout.<br>UpdatedSection 3.3: Power up sequence.<br>Added the minimum operating frequency toTable 8. SPI interface timing<br>specification.<br>Added a note at the end ofSection 7.5: Digital input and output.<br>UpdatedSection 9: Outline drawings.<br>UpdatedSection 11.1: Product marking.<br>UpdatedSection 11.3: Packing.<br>Added optical LGA16 without liner toSection 14: Ordering information.|
|||Section 2.2: Field of view: Modified exclusion zone from 57.9° to 57.6° in<br>image and table.<br>AddedSection 6: Thermal characteristics, including AMR with maximum at<br>125°C.<br>Section 7.2: Recommended operating conditions: Removed ambient<br>temperature data.|
|03-Sep-2024|9|RenamedSection 11: Packing and labeling<br>Moved note fromSection 11.3: PackingtoSection 9: Outline drawings.<br>Removed "Storage temperature and conditions".<br>RenamedSection 12: Handling, moisture, and reflow precautions<br>Section 12.5: Moisture sensitivity level: Updated with information regarding<br>JEDEC JSTD-033-C.|
|05-Sep-2024|10|Modified VL53L8CP to VL53L8CX in_Description_.|
|||Table 3. VL53L8CX pin description for I²C and SPI configuration: Modified<br>signal name and description of pin A1 and B1.|
|03-Oct-2024|11|Table 8. SPI interface timing specification: Removed minimum value for<br>_Operating frequency._<br>UpdatedFigure 27. Outline drawing (2/4).|
|22-Jul-2025|12|Updated_Cover image_.|



**DS14161** - **Rev 12** 

**page 41/45** 

**VL53L8CX** 

**Date** <u>ky</u> ~~<mark>a</mark>~~ 

**Date Version Changes** ~~<u><mark>es</mark></u>~~ Added "Pin1" location to Figure 32. VL53L8CX tape and reel packaging 22-Jul-2025 12 continued drawing. 

**DS14161** - **Rev 12** 

**page 42/45** 

**VL53L8CX Contents** 

# **Contents** 

|**1**|**Acr**|**onyms and abbreviations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .3**|
|---|---|---|
|**2**|**Pro**|**duct overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4**|
||**2.1**|Technical specifications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4|
||**2.2**|Field of view. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4|
||**2.3**|Field of illumination . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5|
||**2.4**|System block diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6|
||**2.5**|Device pinout. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6|
||**2.6**|Application schematics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8|
|**3**|**Fun**|**ctional description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .10**|
||**3.1**|Software interface . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .10|
||**3.2**|Power state machine . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .10|
||**3.3**|Power up sequence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11|
|**4**|**I²C c**|**ontrol interface. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .12**|
||**4.1**|I²C interface - timing characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .14|
|**5**|**SPI**|**timing specification. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .16**|
||**5.1**|SPI write messages . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .17|
||**5.2**|SPI read messages. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .18|
|**6**|**The**|**rmal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .19**|
||**6.1**|Absolute maximum rating (TSTG) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .19|
||**6.2**|Ambient operating temperature. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .19|
|**7**|**Elec**|**trical characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .20**|
||**7.1**|Absolute maximum ratings. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .20|
||**7.2**|Recommended operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .20|
||**7.3**|Electrostatic discharge (ESD) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .20|
||**7.4**|Current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .21|
||**7.5**|Digital input and output. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .22|
|**8**|**Ran**|**ging performances . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .23**|
||**8.1**|Zone mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .23|
|||**8.1.1**<br>Zone mapping 4x4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23|
|||**8.1.2**<br>Zone mapping 8x8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23|
|||**8.1.3**<br>Effective zone orientation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24|
||**8.2**|Continuous ranging mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .24|
|||**8.2.1**<br>Measurement conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24|
|||**8.2.2**<br>Maximum ranging distance 4x4. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25|



**DS14161** - **Rev 12** 

**page 43/45** 

||||**VL53L8CX**<br>**Contents**|
|---|---|---|---|
|||**8.2.3**<br>Maximum ranging distance 8x8. . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . . 25|
|||**8.2.4**<br>Range accuracy in continuous mode . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . . 26|
||**8.3**|Autonomous ranging mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .27|
|||**8.3.1**<br>Measurement conditions . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . . 27|
|||**8.3.2**<br>Maximum ranging distance 4x4. . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . . 27|
|||**8.3.3**<br>Maximum ranging distance 8x8. . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . . 28|
|||**8.3.4**<br>Range accuracy in autonomous mode . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . . 29|
||**8.4**|Range offset drift over temperature . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .30|
|**9**|**Outli**|**ne drawings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .**|**. . . . . . . . . . . . . . . . . . . . . . . .31**|
|**10**|**Lase**|**r safety considerations. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .**|**. . . . . . . . . . . . . . . . . . . . . . . .34**|
|**11**|**Pack**|**ing and labeling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .**|**. . . . . . . . . . . . . . . . . . . . . . . .35**|
||**11.1**|Product marking . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .35|
||**11.2**|Inner box labeling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .35|
||**11.3**|Packing. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .35|
||**11.4**|Tape outline drawing. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .36|
|**12**|**Hand**|**ling, moisture, and reflow precautions . . . . . . . . . . . . . . .**|**. . . . . . . . . . . . . . . . . . . . . . . .37**|
||**12.1**|Recommended solder pad dimensions . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .37|
||**12.2**|Shock precautions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .37|
||**12.3**|Part handling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .37|
||**12.4**|Compression force . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .37|
||**12.5**|Moisture sensitivity level. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .37|
||**12.6**|Pb-free solder reflow process . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . . . . . . . . . . .38|
|**13**|**Pack**|**age information. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .**|**. . . . . . . . . . . . . . . . . . . . . . . .39**|
|**14**|**Orde**|**ring information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .**|**. . . . . . . . . . . . . . . . . . . . . . . .40**|
|**Rev**|**ision**|**history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .**|**. . . . . . . . . . . . . . . . . . . . . . . .41**|



**DS14161** - **Rev 12** 

**page 44/45** 

**VL53L8CX** 

##### **IMPORTANT NOTICE – READ CAREFULLY** 

STMicroelectronics NV and its subsidiaries (“ST”) reserve the right to make changes, corrections, enhancements, modifications, and improvements to ST products and/or to this document at any time without notice. 

In the event of any conflict between the provisions of this document and the provisions of any contractual arrangement in force between the purchasers and ST, the provisions of such contractual arrangement shall prevail. 

The purchasers should obtain the latest relevant information on ST products before placing orders. ST products are sold pursuant to ST’s terms and conditions of sale in place at the time of order acknowledgment. 

The purchasers are solely responsible for the choice, selection, and use of ST products and ST assumes no liability for application assistance or the design of the purchasers’ products. 

No license, express or implied, to any intellectual property right is granted by ST herein. 

Resale of ST products with provisions different from the information set forth herein shall void any warranty granted by ST for such product. 

If the purchasers identify an ST product that meets their functional and performance requirements but that is not designated for the purchasers' market segment, the purchasers shall contact ST for more information. 

ST and the ST logo are trademarks of ST. For additional information about ST trademarks, refer to www.st.com/trademarks. All other product or service names are the property of their respective owners. 

Information in this document supersedes and replaces information previously supplied in any prior versions of this document. 

© 2025 STMicroelectronics – All rights reserved 

**DS14161** - **Rev 12** 

**page 45/45** 

