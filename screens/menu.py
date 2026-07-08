from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt

#Стили приложения
from styles.tokens import *

#СИСТЕМА ЛОГИРОВАНИЯ
from logger import setup_loger

#Инициализация логгера
loggers = setup_loger()
log = loggers['menu']

def create_menu():
    log.info('=' * 50)
    log.info('Инициализация экрана меню')
    window = QWidget()
    layout = QVBoxLayout(window)
    layout.setAlignment(Qt.AlignTop)
    layout.setContentsMargins(0,TOP_MARGIN,0,0)

    # Создание кнопки для запуска маятника
    pendulum_btn = QPushButton('Открыть маятник')
    pendulum_btn.setFixedWidth(BTN_WIDTH)
    # Создание кнопки для запуска газа
    gas_btn = QPushButton('Открыть газ')
    gas_btn.setFixedWidth(BTN_WIDTH)

    exit_btn = QPushButton('Выйти')
    exit_btn.setFixedWidth(BTN_WIDTH)

    title = QLabel('Физическая лаборатория')
    title.setObjectName('title')

    layout.addWidget(title,alignment=Qt.AlignHCenter)
    layout.addSpacing(BLOCK_SPACING)
    layout.addWidget(pendulum_btn,alignment=Qt.AlignHCenter)
    layout.addSpacing(SMALL_SPACING)
    layout.addWidget(gas_btn,alignment=Qt.AlignHCenter)
    layout.addSpacing(SMALL_SPACING)
    layout.addWidget(exit_btn,alignment=Qt.AlignHCenter)
    log.info('Экран меню создан')

    return window , pendulum_btn , gas_btn, exit_btn
