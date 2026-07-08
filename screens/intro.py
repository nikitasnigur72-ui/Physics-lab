from PyQt5.QtGui import QPainter, QColor
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt, QTimer
import random

CONNECT_DIST = 120 #Максимальная дистанция на которой частицы соединятся линией
MAX_CONNECTIONS = 3 #Лимит связи одной частицы

def create_intro():
    #Создаём окно
    window = QWidget()
    #Генерация списка из 80 частиц
    particles = [
        {
            #Случайные начальные кординаты на окне
            'x': random.randint(0, 900),
            'y': random.randint(0, 600),
            #Случайная скорость движения по осям X и Y
            'vx': random.uniform(-1, 1),
            'vy': random.uniform(-1, 1)
        }
        for _ in range(80)
    ]

    def update_particles():
        #Получаем текущую ширину и высоту окна
        w,h = window.width() , window.height()

        # Цикл обновления координат для каждой частицы
        for i in particles:
            i['x'] += i['vx']# Смещение по горизонтали
            i['y'] += i['vy']# Смещение по вертикали

            # Проверка столкновения с левой или правой границей окна
            if i['x'] < 0 or i['x'] > w:
                i['vx'] *= -1 #Меняем скорость на отрицателльную чтобы сделать отскок

            # Проверка столкновения с верхней или нижней границей окна
            if i['y'] < 0 or i['y'] > h:
                i['vy'] *= -1 #Меняем скорость на отрицателльную чтобы сделать отскок
        window.update()

    def paint_event(event):
        painter = QPainter(window)
        #
        painter.setRenderHint(QPainter.Antialiasing)
        #Заливка всего фона синим цветом
        painter.fillRect(0,0,window.width(),window.height() , QColor("#0b0f14"))

        # Вызов функций отрисовки
        draw_particles(painter)
        draw_lines(painter)

    def draw_particles(painter):
        painter.setBrush(QColor('#3E0688'))

        #Цикл для отрисовки каждой частицы
        for i in particles:
            painter.drawEllipse(int(i['x']), int(i['y']), 4, 4)

    def draw_lines(painter):
        #Перебираем все частицы
        for i in range(len(particles)):
            connections = 0
            particles1 = particles[i]
            #
            for g in range(i + 1, len(particles)):
                particles2 = particles[g]
                #Вычисление катетов
                cathetus1 = particles1['x'] - particles2['x']
                cathetus2 = particles1['y'] - particles2['y']

                #Проверка условия по теореме Пифагора
                if (cathetus1**2 + cathetus2**2) < CONNECT_DIST**2:
                    #Создаём линии прозрачность(в зависимости от расстояния до частицы
                    alpha = int(
                        255 * (
                                1 - (cathetus1**2 + cathetus2**2) /
                                (CONNECT_DIST * CONNECT_DIST)
                        )
                    )
                    painter.setPen(QColor(90, 48, 145, alpha))
                    #
                    painter.drawLine(int(particles1['x']), int(particles1['y']), int(particles2['x']), int(particles2['y']))

                    #Увеличиваем счетчик связей
                    connections += 1
                    #Если достигнут лимит линий для частицы прерываем цикл
                    if connections >= MAX_CONNECTIONS:
                        break

    #Вертикальный контейнер для элементов
    layout =  QVBoxLayout(window)

    #Главный заголовок
    title = QLabel('Physics Lab')
    #
    title.setObjectName('title')
    title.setAttribute(Qt.WA_TranslucentBackground)

    #Подзаголовок
    sub_title = QLabel('interactive simulation')
    sub_title.setAttribute(Qt.WA_TranslucentBackground)

    #Оттесняет текст вниз к центру
    layout.addStretch()
    layout.addWidget(title,alignment=Qt.AlignHCenter)
    layout.addWidget(sub_title,alignment=Qt.AlignHCenter)
    layout.addStretch()

    #Создаём таймер
    timer = QTimer()
    timer.timeout.connect(update_particles)
    timer.start(22)

    window.paintEvent = paint_event

    #Возврат созданного окна и таймера
    return window, timer