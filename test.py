from pymodbus.client.serial import ModbusSerialClient
from pymodbus.exceptions import ModbusException
import time
import logging
from datetime import datetime

# ==================== 自定义气体映射 ====================
custom_gas_map = {
    1: "O2",
    2: "CO2",
    3: "CH4",
    4: "H2",
    5: "C2H4",
    6: "CH4O"  # 甲醇（Methanol）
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
        logging.StreamHandler()  # 同时输出到控制台
    ]
)
logger = logging.getLogger(__name__)


# ==================== 主轮询程序 ====================
def main():
    myport = 'COM6'  # 串口号
    # 初始化 Modbus 串口客户端
    client = ModbusSerialClient(port=myport, baudrate=9600, timeout=1, parity='N', stopbits=1, bytesize=8)
    addresses = range(1, 7)  # 设备地址 1~6
    read_count = 3  # 每个设备读取 3 次
    interval = 0.5  # 间隔 500ms

    logger.info("Modbus 轮询程序启动，目标设备地址: 1-6")

    while True:
        try:
            if not client.connect():
                logger.error("无法连接到串口 %s，5秒后重试..." % myport)
                time.sleep(5)
                continue

            logger.info("开始新一轮轮询")

            for addr in addresses:
                gas_type = get_gas_name(addr)
                logger.info(f"--- 开始轮询设备地址 {addr} ({gas_type}) ---")

                for i in range(read_count):
                    try:
                        # 读取保持寄存器 (0~9)
                        response = client.read_holding_registers(address=0, count=10, slave=addr)
                        if not response.isError():
                            reg = response.registers
                            if len(reg) < 10:
                                logger.warning(f"设备 {addr} 返回寄存器数量不足")
                                continue

                            # 解析数据
                            rule = reg[0]
                            conc_raw = reg[1]
                            low_raw = reg[2]
                            high_raw = reg[3]
                            range_raw = reg[4]
                            state = reg[5]
                            ad = reg[6]
                            temp_raw = reg[7]
                            gas_name = get_gas_name(addr)
                            humid_raw = reg[9]

                            # 解析单位和小数位
                            parsed = parse_unit_and_decimal(rule)
                            unit = parsed['unit']
                            decimals = parsed['decimals']

                            # 转换带小数的值
                            concentration = conc_raw / (10 ** decimals)
                            low_alarm = low_raw / (10 ** decimals)
                            high_alarm = high_raw / (10 ** decimals)
                            full_scale = range_raw / (10 ** decimals)
                            temperature = temp_raw / 10.0
                            humidity = humid_raw / 10.0 if humid_raw != 0xFFFF else None  # 0xFFFF 可能表示无效
                            status_msg = parse_status(state)

                            # 日志输出
                            logger.info(
                                f"[{gas_name}] 浓度:{concentration}{unit}, "
                                # f"量程:{full_scale}{unit}, "
                                # f"低报:{low_alarm}{unit}, 高报:{high_alarm}{unit}, "
                                f"状态:{status_msg}, "
                                f"温度:{temperature}℃, 湿度:{humidity}%"
                            )
                        else:
                            logger.warning(f"设备 {addr} 请求失败: {response}")

                    except ModbusException as e:
                        logger.error(f"Modbus 错误 (设备 {addr}, 第{i+1}次): {e}")
                    except Exception as e:
                        logger.error(f"未知错误 (设备 {addr}, 第{i+1}次): {e}")

                    # 每次读取后等待 500ms
                    if i < read_count - 1:  # 最后一次不等待
                        time.sleep(interval)

            logger.info("本轮轮询结束，等待 2 秒后开始下一轮...")
            time.sleep(2)  # 每轮轮询之间暂停 2 秒

        except KeyboardInterrupt:
            logger.info("用户中断程序，正在退出...")
            break
        except Exception as e:
            logger.error(f"系统级异常: {e}，等待 5 秒后重试...")
            time.sleep(5)
        finally:
            client.close()

    logger.info("Modbus 轮询程序已停止")


if __name__ == "__main__":
    main()