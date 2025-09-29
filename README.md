EXE для системного админа
Что надо администратору:
- Установить Python 3.9+ на свою машину (если ещё нет).
- Установить PyInstaller:
- pip install pyinstaller

В папке со скриптом выполнить:
pyinstaller --onefile attendance.py
После этого появится папка dist, внутри будет attendance.exe.

Скопировать attendance.exe сотруднику вместе с README.txt, где будет написано:

Инструкция:
1) Скопируйте файл input.xlsx в ту же папку, где находится attendance.exe.
2) Запустите attendance.exe двойным щелчком.
3) Следуйте инструкциям в окне.
Результат появится в этой же папке (result_all.xlsx или result_<устройство>.xlsx).


EXE Инструкция для пользователя:
1) Скопируйте файл input.xlsx в ту же папку, где находится attendance.exe.
2) Запустите attendance.exe двойным щелчком.
3) Следуйте инструкциям в окне.
Результат появится в этой же папке (result_all.xlsx или result_<устройство>.xlsx).

---

Python + BAT-файл
Что надо администратору:
- Установить Python 3.9+ и pip.

В той же папке со скриптом создать requirements.txt:
- pandas
- openpyxl
и установить зависимости:
pip install -r requirements.txt


Создать файл run.bat:
@echo off
python attendance.py
pause


Теперь сотрудник сможет просто дважды кликнуть run.bat, программа откроется в консоли, а в конце останется окно с результатом.


если ничего не помогло то
запуск в ручную через python attendance.py

