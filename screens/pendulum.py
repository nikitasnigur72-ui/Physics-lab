import math

from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPainter, QColor
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QSlider, QComboBox, QHBoxLayout, QFrame, QPushButton , QLabel

#Стили приложения
from styles.lab_style import LAB_STYLE

#СИСТЕМА ЛОГИРОВАНИЯ
from logger import setup_loger

#Инициализация логгера
loggers = setup_loger()
log = loggers['pendulum']
error_log = loggers['error']

#задаём значения переменным
def create_pendulum():
    log.info('=' * 50)
    log.info('Инициализация экрана маятника')

    state = {
        'angle' : 0.8,
        'L' : 1.0,
        'velocity' : 0.0,
        'g' : 9.81,
        'dt' : 0.016,
        'radius' : 10,
        'is_updating': False
    }

    log.debug(f'Начальное состояние: угол={state['angle']:.2f} рад, '
              f'длина={state['L']} м, g={state['g']} м/с²')
    def paint_event(event):
        try:
            painter = QPainter(canvas)

            painter.fillRect(0, 0, canvas.width(), canvas.height(), QColor("black"))

            cx, cy = canvas.width() // 2, 80
            L_px = state['L'] * 220 #находим длину маятника

            x = cx + L_px * math.sin(state['angle'])#движение вправо-влево
            y = cy + L_px * math.cos(state['angle'])#движение вниз вверх

            painter.setPen(QColor("white"))
            painter.drawLine(cx, cy, int(x), int(y))#рисуем 'нить' маятника

            r = state['radius']

            painter.setBrush(QColor('cyan'))
            painter.drawEllipse(int(x) - state['radius'], int(y) - state['radius'], r * 2,r * 2) #рисуем сам маятник
        except Exception as e:
            error_log.error(f'Ошибка в paint_event: {e}',exc_info=True)


    #расчёт физических величин
    def update():
        if state['is_updating']:
            return

        state['is_updating'] = True

        try:
            acceleration = -(state['g']/state['L']) * math.sin(state['angle'])
            state['velocity'] += acceleration * state['dt']
            state['angle'] += state['velocity'] * state['dt']
            canvas.update()
        except Exception as e:
            error_log.error(f'Ошибка в update: {e}', exc_info=True)

        finally:
            state['is_updating'] = False

    #обработка текущего положения ползунка
    def change_length(value):
        log.debug('Попыка изменения длины')
        if state['is_updating']:
            log.debug('Таймер занят ,откладываем изменение длины')
            QTimer.singleShot(10, lambda: change_length(value))
            return
        state['L'] = value/100
        log.info('Длина изменена')

        length_label.setText(f'Длина маятника: {int(state['L'] * 100)}см')

    def change_radius(value):
        log.debug('Попыка изменения радиуса')
        if state['is_updating']:
            log.debug('Таймер занят ,откладываем изменение радиуса')
            QTimer.singleShot(10, lambda: change_radius(value))
            return
        state['radius'] = value
        log.info('Радиус изменён')

        radius_label.setText(f'Радиус маятника: {int(state['radius'])}см')

    def change_corner(value):
        log.debug('Попыка изменения угла')
        if state['is_updating']:
            log.debug('Таймер занят ,откладываем изменение угла')
            QTimer.singleShot(10, lambda: change_corner(value))
            return
        state['angle'] = value/100
        state['velocity'] = 0.0
        log.info('Угол изменён')

        corner_label.setText((f'Угол: {int(state['angle'] * 100)}°C'))

    def reset_button(value):
        if state['is_updating']:
            QTimer.singleShot(10, lambda: reset_button(value))
            return

        length_slider.blockSignals(True)
        radius_slider.blockSignals(True)
        corner_slider.blockSignals(True)

        try:
            state['angle'] = 0.8
            state['velocity'] = 0.0
            state['L'] = 1.0
            state['radius'] = 10

            length_slider.setValue(int(state['L'] * 100))
            radius_slider.setValue(state['radius'])
            corner_slider.setValue(int(state['angle'] * 100))
        finally:
            length_slider.blockSignals(False)
            radius_slider.blockSignals(False)
            corner_slider.blockSignals(False)
    #создаём словарь с названиями планет и их гравитацией
    def change_celestial_body(value):
        if state['is_updating']:
            QTimer.singleShot(10, lambda: change_celestial_body(value))
            return
        data = {
            'Земля': 9.81,
            'Луна': 1.62,
            'Марс': 3.71,
            'Венера': 8.87,
            'Меркурий': 3.7,
            'Юпитер': 24.79,
            'Сатурн': 10.44,
            'Уран': 8.69,
            'Нептун': 11.15,
            'Солнце': 274.0
        }
        state['g'] = data[value]

    window = QWidget()
    window.resize(800, 600)
    window.setWindowTitle('Physics Lab')
    window.setStyleSheet(LAB_STYLE)


    #создаём горизонтальный слой разметки
    main_layout = QHBoxLayout(window)
    main_layout.setContentsMargins(0,0,0,0)
    main_layout.setSpacing(0)

    panel = QFrame()
    panel.setFixedWidth(260)
    panel.setStyleSheet('background-color:{BG}')

    #создаём вертикальный слой разметки
    controls = QVBoxLayout(panel)
    controls.setContentsMargins(15,15,15,15)
    controls.setSpacing(12)

    canvas = QWidget()
    canvas.setStyleSheet('background-color: rgb(0,0,0);')

    main_label = QLabel('Маятник')
    main_label.setObjectName('title')
    side_label = QLabel('Физическая лаборатория')

    #создаём горизонтальный ползунок
    length_label = QLabel(f'Длина маятника: {int(state['L'] * 100)}см')
    length_slider = QSlider(Qt.Horizontal)
    length_slider.setRange(50,300)
    length_slider.setValue(int(state['L']*100))

    radius_label = QLabel(f'Радиус маятника: {int(state['radius'])}см')
    radius_slider = QSlider(Qt.Horizontal)
    radius_slider.setRange(5,40)
    radius_slider.setValue(state['radius'])

    corner_label = QLabel(f'Угол: {int(state['angle']) * 100}°C')
    corner_slider = QSlider(Qt.Horizontal)
    corner_slider.setRange(-150,150)
    corner_slider.setValue(int(state['angle']*100))

    #создаём выпадающий список
    combo = QComboBox()
    combo.addItems(['Земля', 'Луна', 'Марс','Венера','Меркурий','Юпитер','Сатурн','Уран','Нептун','Солнце'])
    com_label = QLabel('Небесные тела')


    reset_btn = QPushButton('reset')

    back_btn = QPushButton('← Назад')

    controls.addWidget(main_label)
    controls.addWidget(side_label)
    controls.addWidget(length_label)
    controls.addWidget(length_slider)
    controls.addWidget(radius_label)
    controls.addWidget(radius_slider)
    controls.addWidget(corner_label)
    controls.addWidget(corner_slider)
    controls.addWidget(com_label)
    controls.addWidget(combo)
    controls.addWidget(reset_btn)
    controls.addStretch()
    controls.addWidget(back_btn)


    main_layout.addWidget(panel)
    main_layout.addWidget(canvas,1)

    #создаём таймер
    timer = QTimer()
    timer.timeout.connect(update)
    timer.start(16)

    length_slider.valueChanged.connect(change_length)
    radius_slider.valueChanged.connect(change_radius)
    corner_slider.valueChanged.connect(change_corner)
    combo.currentTextChanged.connect(change_celestial_body)

    reset_btn.clicked.connect(reset_button)

    canvas.paintEvent = paint_event

    return window, timer , back_btn


