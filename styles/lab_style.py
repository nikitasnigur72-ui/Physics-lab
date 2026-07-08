from styles.tokens import *

LAB_STYLE = f'''
QLabel {{
    color: #94a3b8;
}}

QSlider::groove:horizontal {{      
    background-color: #7f7f7f;  
    height: 6px;                  
    border-radius: 3px;
}}

QSlider::sub-page:horizontal {{
    background-color: {PRIMARY}; 
    border-radius: 3px;
}}

QSlider::handle:horizontal {{
    background: {HOVER};     
    
     margin: -4px 0;
         
    width: 14px;                   
    height: 14px;      
             
    border: 4px;                  
    border-radius: 7px;           
}}
QSlider::handle:horizontal:hover {{
    background: #4c0db3;
}}
QComboBox {{
    background-color: {PRIMARY};
    color: {WHITE};

    border: 1px solid {HOVER};
    border-radius: 10px;

    padding-left: 12px;
    min-height: 34px;
}}

QComboBox:hover {{
    border: 1px solid {HOVER};
}}

QComboBox::drop-down {{
    border: none;
    width: 28px;
}}

QComboBox::down-arrow {{
    image: none;
}}

QComboBox QAbstractItemView {{
    background-color: {HOVER};
    color: {WHITE};

    border: 1px solid {BLACK};
    border-radius: 10px;

    outline: none;
}}

QComboBox QAbstractItemView::item {{
    min-height: 32px;

    padding-left: 12px;

    border: none;
    background: transparent;
}}

QComboBox QAbstractItemView::item:selected {{
    background-color: {PRIMARY};
    color: {BLACK};

    border-radius: 6px;
}}

QComboBox QAbstractItemView::item:hover {{
    background-color: {PRIMARY};
    color: {BLACK};
}}
'''

achivka = f'''
QLabel {{
    background: {ACH_BG};

    color: {WHITE};

    border: 2px solid {HOVER};
    border-radius: 10px;

    padding: 8px 12px;

    font-size: 13px;
    font-weight: 700;
}}
'''

