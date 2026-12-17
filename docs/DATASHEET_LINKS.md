# Official Datasheets & Technical References

Direct links to official manufacturer datasheets for the key components used in the **Little Daisies Custom ESP32 Robotics HAT (`esp_custom`)**:

### 1. Microcontroller & USB Interface
* **ESP32-WROOM-32E (Espressif Systems):**
  - [Official ESP32-WROOM-32E Datasheet (PDF)](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf)
* **CH340G (WCH USB-to-UART Bridge):**
  - [CH340G Datasheet (PDF)](https://cdn.sparkfun.com/datasheets/Dev/Arduino/Other/CH340DS1.PDF)
* **USBLC6-2SC6 (STMicroelectronics USB ESD Protection):**
  - [Official ST USBLC6-2SC6 Datasheet (PDF)](https://www.st.com/resource/en/datasheet/usblc6-2.pdf)

### 2. High-Voltage Dual LDO & Supervisor (`U8`)
* **MAX6793TPSD2+T (Analog Devices / Maxim Integrated):**
  - 5V–72V input, dual 150mA LDO (`OUT1` = fixed +3.3V sensor rail, `OUT2` = fixed +5V aux rail), active-low push-pull `~RESET`, watchdog, and power-fail comparator (`PFI`/`~PFO`), 20-pin TQFN 5×5mm.
  - [Official Analog Devices MAX6791–MAX6796 Datasheet (PDF)](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX6791-MAX6796.pdf)

### 3. 9-DOF Absolute Orientation IMU (`U9`)
* **BNO055 (Bosch Sensortec):**
  - Intelligent 9-axis sensor (3-axis accelerometer + 3-axis gyroscope + 3-axis magnetometer + 32-bit Cortex-M0+ sensor fusion), I2C address `0x28` (`COM3 = GND`, `PS0 = PS1 = GND`), LGA-28.
  - [Official Bosch BNO055 Datasheet (PDF)](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bno055-ds000.pdf)

### 4. Triple-Channel High-Side Power Monitor (`U10`)
* **INA3221 (Texas Instruments):**
  - 3-channel high-side shunt & bus voltage monitor (0V–26V), I2C address `0x40` (`A0 = GND`), VQFN-16 (`RGV0016A`), monitoring `+12V` pack input (CH1), `+5V` buck rail (CH2), and `+3V3` logic rail (CH3) across `10mΩ` 1206 shunts (`R24`–`R26`).
  - [Official TI INA3221 Datasheet (PDF)](https://www.ti.com/lit/ds/symlink/ina3221.pdf)

### 5. Power Regulation (`U2`, `U4`)
* **LM2596S-5 (Texas Instruments 5V 3A Step-Down Buck Converter):**
  - [Official TI LM2596 Datasheet (PDF)](https://www.ti.com/lit/ds/symlink/lm2596.pdf)
* **AMS1117-3.3 (3.3V 800mA LDO Linear Regulator):**
  - [AMS1117 Datasheet (PDF)](https://www.advanced-monolithic.com/pdf/ds1117.pdf)

### 6. Dual DC Motor Driver (`U6`)
* **TB6612FNG (Toshiba Dual H-Bridge Driver, SSOP-24):**
  - [Official Toshiba TB6612FNG Datasheet (PDF)](https://toshiba.semicon-storage.com/info/TB6612FNG_datasheet_en_20141001.pdf)
