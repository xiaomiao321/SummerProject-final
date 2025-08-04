# modbus_comm.py - Modbus 通信模块（带信号输出）

from pymodbus.client.serial import ModbusSerialClient
from pymodbus.exceptions import ModbusException
import time
import logging
from datetime import datetime
from PyQt5.QtCore import QThread, pyqtSignal

# ==================== 自定义气体映射 ====================
custom_gas_map = {
    1: "O2",
    2: "CO2",
    3: "CH4",
    4: "H2",
    5: "C2H4",
    6: "CH3OH"  # 注意：这里改为 CH3OH 以匹配 GUI
}

def get_gas_name(gas_id):
    return custom_gas_map.get(gas_id, "未知气体")


# ==================== 解析函数 ====================
def parse_unit_and_decimal(value):
    unit_code = (value >> 12) & 0b1111
    decimal_code = (value >> 8) & 0b1111

    unit_map = {
        0b0000: 'ppm',
        0b0010: '%LEL',
        0b0100: '%VOL',
        0b0110: 'mg/m³',
        0b1000: 'ppb'
    }
    decimal_map = {
        0b0000: 0,
        0b0100: 1,
        0b1000: 2,
        0b1100: 3
    }

    unit = unit_map.get(unit_code, '未知单位')
    decimals = decimal_map.get(decimal_code, 0)
    return {'unit': unit, 'decimals': decimals}


def parse_status(state):
    status_map = {
        0x00: "预热",
        0x01: "正常",
        0x02: "数据错误",
        0x03: "传感器故障",
        0x04: "预警",
        0x05: "低报",
        0x06: "高报",
        0x07: "访问故障",
        0x08: "超量程",
        0x09: "需要标定",
        0x0A: "超时",
        0x0B: "STEL报警",
        0x0C: "TWA报警",
        0x0D: "保留",
        0x0E: "保留",
        0x0F: "通信故障"
    }
    return status_map.get(state, "未知状态")


# ==================== 日志配置 ====================
LOG_FILE = "modbus_polling.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# ==================== Modbus 通信线程 ====================
class ModbusPoller(QThread):
    # 定义信号：发送解析后的数据
    data_received = pyqtSignal(str, float, float, float)  # gas_name, concentration, temperature, humidity
    status_updated = pyqtSignal(str)  # 状态栏消息
    error_occurred = pyqtSignal(str)  # 错误消息

    def __init__(self, port='COM6', parent=None):
        super().__init__(parent)
        self.port = port
        self.running = True

    def stop(self):
        self.running = False

    def run(self):
        client = ModbusSerialClient(port=self.port, baudrate=9600, timeout=1, parity='N', stopbits=1, bytesize=8)
        addresses = range(1, 7)
        read_count = 3
        interval = 0.5

        self.status_updated.emit(f"Modbus 轮询启动，目标设备: 1-6")

        while self.running:
            try:
                if not client.connect():
                    msg = f"无法连接到串口 {self.port}"
                    logger.error(msg)
                    self.error_occurred.emit(msg)
                    time.sleep(5)
                    continue

                logger.info("开始新一轮轮询")
                self.status_updated.emit("开始新一轮轮询...")

                for addr in addresses:
                    if not self.running:
                        break
                    gas_name = get_gas_name(addr)
                    logger.info(f"--- 开始轮询设备地址 {addr} ({gas_name}) ---")

                    for i in range(read_count):
                        if not self.running:
                            break
                        try:
                            response = client.read_holding_registers(address=0, count=10, slave=addr)
                            if not response.isError() and len(response.registers) >= 10:
                                reg = response.registers
                                rule = reg[0]
                                conc_raw = reg[1]
                                state = reg[5]
                                temp_raw = reg[7]
                                humid_raw = reg[9]

                                parsed = parse_unit_and_decimal(rule)
                                decimals = parsed['decimals']
                                concentration = conc_raw / (10 ** decimals)
                                temperature = temp_raw / 10.0
                                humidity = humid_raw / 10.0 if humid_raw != 0xFFFF else 50.0  # 默认值
                                status_msg = parse_status(state)

                                # 发射数据信号
                                self.data_received.emit(gas_name, concentration, temperature, humidity)

                                logger.info(
                                    f"reg: {response.registers}, "
                                    # f"[{gas_name}] 浓度:{concentration}{parsed['unit']}, "
                                    # f"状态:{status_msg}, 温度:{temperature}℃, 湿度:{humidity}%"
                                )
                            else:
                                err_msg = f"设备 {addr} 请求失败: {response}"
                                logger.warning(err_msg)
                                self.error_occurred.emit(f"设备 {addr} 通信失败")

                        except Exception as e:
                            logger.error(f"读取设备 {addr} 失败: {e}")
                            self.error_occurred.emit(f"设备 {addr} 错误: {str(e)}")

                        if i < read_count - 1:
                            time.sleep(interval)

                    if not self.running:
                        break

                if self.running:
                    logger.info("本轮轮询结束，等待 2 秒...")
                    self.status_updated.emit("等待下一轮...")
                    time.sleep(2)

            except KeyboardInterrupt:
                logger.info("用户中断")
                break
            except Exception as e:
                logger.error(f"系统异常: {e}")
                self.error_occurred.emit(f"系统错误: {str(e)}")
                time.sleep(5)
            finally:
                client.close()

        logger.info("Modbus 轮询已停止")
        self.status_updated.emit("Modbus 轮询已停止")