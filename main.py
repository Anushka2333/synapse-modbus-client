import json
import time
import logging
import random
import datetime
from pymodbus.client import ModbusSerialClient

# Configure logging
logging.basicConfig(level=logging.INFO)

PORT = "COM3"      # Change if needed (example: COM4 or /dev/ttyUSB0)
SLAVE_ID = 1


def create_client():
    """
    Creates Modbus RTU client
    """
    client = ModbusSerialClient(
        port=PORT,
        baudrate=9600,
        parity='N',
        stopbits=1,
        bytesize=8,
        timeout=2
    )
    return client


def read_data(client):
    """
    Reads holding registers from Modbus device
    """

    try:

        response = client.read_holding_registers(address=0, count=4, slave=SLAVE_ID)

        if response.isError():
            logging.error("Modbus error occurred")
            return None

        voltage_raw = response.registers[0]
        current_raw = response.registers[1]
        power_raw = response.registers[2]
        energy_raw = response.registers[3]

        # Convert signed current
        if current_raw > 32767:
            current_raw -= 65536

        data = {
            "timestamp": datetime.datetime.now(datetime.UTC).isoformat(),
            "system_voltage_V": voltage_raw * 0.1,
            "system_current_A": current_raw * 0.1,
            "active_power_kW": power_raw * 0.1,
            "daily_energy_kWh": energy_raw * 0.1
        }

        return data

    except Exception as e:
        logging.error(f"Error reading registers: {e}")
        return None


def generate_mock_data():
    """
    Generates simulated inverter data if hardware is not available
    """

    data = {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "system_voltage_V": round(random.uniform(380, 420), 1),
        "system_current_A": round(random.uniform(-20, 20), 1),
        "active_power_kW": round(random.uniform(0, 10), 1),
        "daily_energy_kWh": round(random.uniform(10, 50), 1)
    }

    return data


def main():

    while True:

        try:

            client = create_client()

            if not client.connect():
                logging.warning("Modbus device not found. Using mock data.")

                mock_data = generate_mock_data()

                print(json.dumps(mock_data, indent=4))

                time.sleep(5)
                continue

            data = read_data(client)

            if data:
                print(json.dumps(data, indent=4))

            client.close()

        except Exception as e:

            logging.error(f"Unexpected error: {e}")

        time.sleep(5)


if __name__ == "__main__":
    main()