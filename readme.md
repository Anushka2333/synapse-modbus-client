Synapse Protocol Challenge – Modbus RTU Edge Client



Overview



This project implements a Python-based Modbus RTU client that simulates an industrial edge device polling telemetry data from an inverter or BESS controller.



The script connects to a Modbus slave device, reads holding registers, converts raw values into engineering units using scaling factors, and outputs structured JSON suitable for cloud ingestion.



The implementation also includes fault tolerance to ensure the script does not crash during communication failures.





Features



\- Modbus RTU communication using the pymodbus library

\- Reads holding registers from a slave device

\- Converts raw register values using scaling factors

\- Outputs clean JSON formatted telemetry

\- Fault tolerance with retry mechanism

\- Mock telemetry generation when hardware is not available





Registers Read



&nbsp;Register  Parameter              Scale 



&nbsp;40001     System Voltage         ×0.1 V 

&nbsp;40002     System Current         ×0.1 A (Signed) 

&nbsp;40003     Active Power           ×0.1 kW 

&nbsp;40004     Daily Energy Yield     ×0.1 kWh 







Changes / Enhancements Implemented



1\. Data Scaling



Raw Modbus register values are converted into real engineering units using scaling factors before being output.



Example:



Raw Voltage Register = 4125  

Actual Voltage = 412.5 V



2\. Structured JSON Output



Instead of printing raw integers, the script outputs structured JSON data which can be easily sent to a cloud platform.



Example output:



{

&nbsp;"timestamp": "2026-03-11T13:00:15",

&nbsp;"system\_voltage\_V": 401.5,

&nbsp;"system\_current\_A": -3.2,

&nbsp;"active\_power\_kW": 5.4,

&nbsp;"daily\_energy\_kWh": 22.6

}





3\. Fault Tolerance



Industrial communication can fail due to cable disconnection or timeout errors.  

The script includes exception handling and retry logic to ensure the program does not crash.



Handled scenarios include:



\- Serial port not available

\- Communication timeout

\- Modbus read errors



The script logs the error and retries automatically.





4\. Mock Data Generation



Since hardware may not always be available, the script automatically generates simulated telemetry data when the Modbus device cannot be detected.



This allows testing of:



\- JSON formatting

\- Data processing

\- Retry logic



without requiring a physical inverter or BESS controller.







Requirements



Python 3.x



Install dependencies:



pip install pymodbus pyserial





Running the Script



Navigate to the project directory and run:



python main.py



The script continuously polls data and prints JSON formatted telemetry output.





Project Structure



synapse-modbus-client



main.py  

README.md







Architecture Overview



Industrial Inverter / BESS Controller  

&nbsp;       │  

&nbsp;    Modbus RTU  

&nbsp;       │  

&nbsp;  Python Edge Script  

&nbsp;       │  

&nbsp;     JSON Output  

&nbsp;       │  

&nbsp;    Cloud Platform

