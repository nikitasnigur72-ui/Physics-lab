import logging
import os
from datetime import datetime


initialized = False
loggers = None

def setup_loger():
    global initialized, loggers

    if initialized:
        return loggers

    initialized = True

    log_dir = 'logs'
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    log_file = os.path.join(log_dir, f'app_{datetime.now().strftime('%Y_%m_%d')}.log')

    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s | %(levelname)-8s | %(name)-15s | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

    loggers = {
        'app' : logging.getLogger('App'),
        'gas' : logging.getLogger('Gas'),
        'pendulum': logging.getLogger('Pendulum'),
        'menu': logging.getLogger('Menu'),
        'intro': logging.getLogger('Intro'),
        'error': logging.getLogger('Error')
    }

    loggers['app'].info('=' * 50)
    loggers['app'].info('ПРИЛОЖЕНИЕ ЗАПУЩЕНО')
    loggers['app'].info('Версия 1.0.0')
    loggers['app'].info('=' * 50)

    return loggers