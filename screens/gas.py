import random

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter, QColor
from PyQt5.QtWidgets import QWidget, QPushButton, QHBoxLayout, QFrame, QVBoxLayout, QLabel, QSlider

from db.achievements_db import is_unlocked, unlock_achievement
#Стили приложения
from styles.lab_style import LAB_STYLE , achivka

import math

#СИСТЕМА ЛОГИРОВАНИЯ
from logger import setup_loger

from db.achievements_db import unlock_achievement , is_unlocked

#Инициализация логгера
loggers = setup_loger()
log = loggers['gas']
error_log = loggers['error']

#задаём значения переменным
def create_gas():

    state = {
        'temp' : 20,
        'particles_count' : 40,
        'radius' : 4,
        'pressure' : 0,
        'particles' : [],
        'frames' : 0,
        'physics_counter' : 0,
        'is_updating' : False
    }
    def init_particles():
        w,h = max(canvas.width(), 200) ,max(canvas.height(), 200)
        state['particles'].clear()

        T_Kelvin = state['temp'] + 273.15
        speed = math.sqrt(T_Kelvin) / 3

        for _ in range(state['particles_count']):
            state['particles'].append({
                "x": random.randint(state['radius'], w - state['radius']),
                "y": random.randint(state['radius'], h - state['radius']),
                "vx": random.uniform(-speed, speed),
                "vy": random.uniform(-speed, speed)
            })

    def paint_event(event):
        painter = QPainter(canvas)
        painter.fillRect(0,0,canvas.width(),canvas.height(),QColor('black'))

        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor('cyan'))

        for i in state['particles']:
            painter.drawEllipse(int(i['x']),int(i['y']),state['radius'],state['radius'])

    #расчёт физических величин
    def update_particles():
        w, h = window.width(), window.height()

        if state['is_updating']:
            return

        state['is_updating'] = True

        try:
            state['physics_counter'] += 1

            if state['physics_counter'] % 2 == 0:
                for i in state['particles']:
                    i['x'] += i['vx']
                    i['y'] += i['vy']
                    if i['x'] < 0 or i['x'] > w:
                        i['vx'] *= -1
                        state['pressure'] += abs(i['vx'])

                    if i['y'] < 0 or i['y'] > h:
                        i['vy'] *= -1
                        state['pressure'] += abs(i['vy'])

            state['frames'] += 1

            if state['frames'] == 60:
                state['pressure'] /= 30

                pressure_label.setText(f'Давление : {state['pressure']:.1f}')

                state['frames'] = 0
                state['pressure'] = 0

            canvas.update()
        finally:
            state['is_updating'] = False

    #Изменение температуры
    def change_temp(value):
        log.debug('Попыка изменения температуры')
        if state['is_updating']:
            log.debug('Таймер занят ,откладываем изменение температуры')
            QTimer.singleShot(10, lambda: change_temp(value))
            return

        old_temp = state['temp']
        state['temp'] = value

        if 90 <= value <= 100 and not is_unlocked('Кипящий чайник'):
            unlock_achievement('Кипящий чайник')
            show_achievement('Кипящий чайник')

        if 190 <= value <= 210 and not is_unlocked('Жидкий кристалл'):
            unlock_achievement('Жидкий кристалл')
            show_achievement('Жидкий кристалл')

        if 350 <= value <= 400 and not is_unlocked('Критическая точка'):
            unlock_achievement('Критическая точка')
            show_achievement('Критическая точка')

        log.info('Температура изменена')

        if old_temp + 273.15 == 0:
            return

        factor = math.sqrt((value + 273.15)/ old_temp + 273.15)

        for p in state['particles']:
            p['vx'] *= factor
            p['vy'] *= factor

        temp_label.setText(
            f'Температура : {value} °C'

        )
        init_particles()

    def change_particle_count(value):
        log.debug('Попыка изменения количества частиц')
        if state['is_updating']:
           log.debug('Таймер занят ,откладываем изменение количества частиц')
           QTimer.singleShot(10, lambda: change_particle_count(value))
           return
        state['particles_count'] = value

        if 190 <= value <= 210 and not is_unlocked('Управляемый хаос'):
            unlock_achievement('Управляемый хаос')
            show_achievement('Управляемый хаос')

        if 290 <= value <= 320 and not is_unlocked('Порог сингулярности'):
            unlock_achievement('Порог сингулярности')
            show_achievement('Порог сингулярности')

        if 450 <= value <= 500 and not is_unlocked('Абсолютный хаос'):
            unlock_achievement('Абсолютный хаос')
            show_achievement('Абсолютный хаос')

        current_len = len(state['particles'])
        log.info('Количество частиц изменён')

        if current_len > value:
            state['particles'] = state['particles'][:value]
        elif current_len < value:
            T = state['temp'] + 273.15
            speed = math.sqrt(T)

        for _ in range(value - current_len):
            state['particles'].append({
                "x": random.randint(state['radius'], canvas.width() - state['radius']),
                "y": random.randint(state['radius'], canvas.height() - state['radius']),
                "vx": random.uniform(-speed, speed),
                "vy": random.uniform(-speed, speed)
            })
        count_label.setText(f'Частицы:{value}')

        init_particles()

    def reset():
        if state['is_updating']:
           QTimer.singleShot(10,reset)
           return
        try:
            temp_slider.blockSignals(True)
            count_slider.blockSignals(True)
            state['temp'] = 20
            state['particles_count'] = 40
            state['pressure'] = 0
            state['frames'] = 0

            temp_slider.setValue(state['temp'])
            count_slider.setValue(state['particles_count'])

            temp_label.setText(f'Температура : {state["temp"]}°C')
            count_label.setText(f'Частицы : {state["particles_count"]}')
            pressure_label.setText(f'Давление : {state["pressure"]}')

            init_particles()

        finally:
            temp_slider.blockSignals(False)
            count_slider.blockSignals(False)

    def show_achievement(text):
        achievement_label.setText(f'Получена ачивка {text}')
        QTimer.singleShot(3000 , lambda: achievement_label.hide())
        achievement_label.show()

    window = QWidget()
    window.setStyleSheet(LAB_STYLE)

    # создаём горизонтальный слой разметки
    main_layout = QHBoxLayout(window)
    main_layout.setContentsMargins(0,0,0,0)
    main_layout.setSpacing(0)

    panel = QFrame()
    panel.setFixedWidth(260)

    # создаём вертикальный слой разметки
    controls = QVBoxLayout(panel)

    canvas = QWidget()
    canvas.setStyleSheet('background-color: rgb(0,0,0);')

    achievement_label = QLabel('', canvas)
    achievement_label.setStyleSheet(achivka)
    achievement_label.move(20,20)
    achievement_label.resize(400,50)
    achievement_label.hide()



    title = QLabel('Газ')
    title.setObjectName('title')

    sub_title = QLabel('Кинетическая теория')

    #создаём ползунки
    temp_label = QLabel(f'Температура: {state["temp"]}')
    temp_slider = QSlider(Qt.Horizontal)
    temp_slider.setRange(-50,500)
    temp_slider.setValue(state['temp'])

    count_label = QLabel(f'Частицы:{state["particles_count"]}')
    count_slider = QSlider(Qt.Horizontal)
    count_slider.setRange(10,500)
    count_slider.setValue(state['particles_count'])

    pressure_label = QLabel('Давление : 0')

    return_gas = QPushButton('← Назад', window)

    reset_btn = QPushButton('Сброс',window)

    # создаём таймер
    timer = QTimer(window)
    timer.timeout.connect(update_particles)
    timer.start(16)

    temp_slider.valueChanged.connect(change_temp)

    count_slider.valueChanged.connect(change_particle_count)

    controls.addWidget(title)
    controls.addWidget(sub_title)

    controls.addWidget(temp_label)
    controls.addWidget(temp_slider)

    controls.addWidget(count_label)
    controls.addWidget(count_slider)

    controls.addWidget(pressure_label)

    controls.addWidget(reset_btn)

    controls.addStretch()
    controls.addWidget(return_gas)

    main_layout.addWidget(panel)
    main_layout.addWidget(canvas,1)

    init_particles()

    reset_btn.clicked.connect(reset)
    canvas.paintEvent = paint_event

    return window , return_gas , timer