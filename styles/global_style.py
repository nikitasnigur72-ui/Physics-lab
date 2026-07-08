from styles.tokens import *

APP_STYLE =f"""
QWidget {{
    background:{BG};
}}
QPushButton{{
    background-color:{PRIMARY};
    color: white;
    
    border:none;
    border-radius:{BTN_RADIUS};
    
    padding:{BTN_PADDING_Y} {BTN_PADDING_X};
    font-size:{FONT_NORMAL};
}}
QPushButton:hover{{
    background-color:{HOVER};
}}
QPushButton:pressed{{
     background-color:{PRESSED};
}}

QLabel{{
    color:{TEXT};
    font-size:{FONT_SMALL};
}}

#title{{
     color:#FFF9E6;
     font-size:{FONT_TITLE};
     font-weight:bold;
}}
"""