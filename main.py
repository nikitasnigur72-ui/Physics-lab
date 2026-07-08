from db.achievements_db import init_db

init_db()

from PyQt5.QtWidgets import QStackedWidget, QApplication
import sys

#Импорт экранов приложения
from screens.pendulum import create_pendulum
from screens.menu import create_menu
from screens.intro import create_intro
from screens.gas import create_gas

#Стили приложения
from styles.global_style import APP_STYLE

#СИСТЕМА ЛОГИРОВАНИЯ
from logger import setup_loger

#Инициализация логгера
loggers = setup_loger()
log = loggers['app']
log.info('Запуск приложения Physics app')

#СОЗДАНИЕ ПРИЛОЖЕНИЯ
app = QApplication(sys.argv)
app.setStyleSheet(APP_STYLE)

#СТЕК ЭКРАНОВ
stack = QStackedWidget()
stack.setWindowTitle('Physics App')
stack.resize(900,600)

#СОЗДАНИЕ ЭКРАНОВ
menu , pendulum_btn, gas_btn , exit_btn = create_menu()
pendulum, pendulum_timer, pendulum_back_btn = create_pendulum()
intro , intro_timer = create_intro()
gas , gas_back_btn , gas_timer = create_gas()

stack.addWidget(menu)#0 - меню
stack.addWidget(pendulum)#1 - маятник
stack.addWidget(intro)#2 - интро
stack.addWidget(gas)#3 - газ

stack.setCurrentIndex(2)#стартовый экран - интро(2)

log.info('Экраны загружены в QStackedWidget')

#УПРАВЛЕНИЕ ТАЙМЕРАМИ
def stop_all():
    '''Остановка всех таймеров'''
    log.debug('Остановка всех таймеров')
    pendulum_timer.stop()
    intro_timer.stop()
    gas_timer.stop()

#НАВИГАЦИЯ
def go_pendulum():
    '''Переход на экран маятника'''
    pendulum_timer.start()
    stack.setCurrentIndex(1)

def go_menu():
    '''Переход на экран меню'''
    stop_all()
    QApplication.processEvents()
    stack.setCurrentIndex(0)

def go_gas():
    '''Переход на экран газа'''
    gas_timer.start()
    stack.setCurrentIndex(3)

def exit():
    QApplication.quit()

#ПОДКЛЮЧЕНИЕ КНОПОК
pendulum_btn.clicked.connect(go_pendulum)
pendulum_back_btn.clicked.connect(go_menu)

intro_timer.singleShot(4000,go_menu)

gas_btn.clicked.connect(go_gas)
gas_back_btn.clicked.connect(go_menu)
exit_btn.clicked.connect(exit)

stack.show()
log.info('Приложение запущено и отоборажается')

exit_code = app.exec_()

log.info(f'Завершение программы. ExitCode: {exit_code}')

sys.exit(exit_code)
