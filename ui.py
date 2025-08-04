# main.py

import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, QSpinBox, QPushButton, QStatusBar
)
from PyQt5.QtCore import Qt
from plot_widget import GasPlotWidget, TempPlotWidget, RhPlotWidget

class SensorGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("气体监控系统")
        self.resize(1400, 1400)

        # 主容器
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # 标题
        title_label = QLabel("多气体实时监控系统")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #333;")
        main_layout.addWidget(title_label)

        # 参数设置行
        ctrl_layout = QHBoxLayout()
        ctrl_layout.addWidget(QLabel("采样间隔 (秒):"))
        self.rate_spinbox = QSpinBox()
        self.rate_spinbox.setRange(1, 3600)
        self.rate_spinbox.setValue(5)
        self.set_rate_button = QPushButton("设置")
        ctrl_layout.addWidget(self.rate_spinbox)
        ctrl_layout.addWidget(self.set_rate_button)
        ctrl_layout.addStretch()
        main_layout.addLayout(ctrl_layout)

        # === 温湿度图表（放在最上面，一行两个）===
        temp_rh_layout = QHBoxLayout()
        self.temp_plot = TempPlotWidget()
        self.rh_plot = RhPlotWidget()
        temp_rh_layout.addWidget(self.temp_plot, stretch=1)  # 设置伸缩因子
        temp_rh_layout.addWidget(self.rh_plot, stretch=1)  # 设置伸缩因子
        main_layout.addLayout(temp_rh_layout, stretch=1)  # 占1份高度

        # === 气体图表（3x2 网格）===
        gas_layout = QGridLayout()
        gas_layout.setSpacing(10)
        self.gas_plots = {}
        gases = ['O2', 'CO2', 'CH4', 'H2', 'C2H4', 'CH3OH']
        colors = ['b', 'g', 'r', 'c', 'm', 'y']
        units = ['%VOL', 'ppm', 'ppm', 'ppm', 'ppm', 'ppm']

        for i, (gas, color, unit) in enumerate(zip(gases, colors, units)):
            row = i // 2  # 0,0  0,1  1,0  1,1  2,0  2,1
            col = i % 2
            plot = GasPlotWidget(gas, unit, color)
            self.gas_plots[gas] = plot
            gas_layout.addWidget(plot, row, col)

        main_layout.addLayout(gas_layout, stretch=2)  # 占2份高度，图表更大

        # 状态栏
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        self.statusbar.showMessage("系统启动，等待数据...")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SensorGUI()
    window.show()
    sys.exit(app.exec_())