import asyncio
from multiprocessing import Process

import run_scanner
from devices.ArduinoKeyBoard import ArduinoKB
from devices.ArduinoMouse import ArduinoMouse
from models.FarmIskazh import FarmIskazh
from screen_scanner.ScreenScanner import ScreenScanner
from utils.funcs import wait_until_not_pressed

if __name__ == '__main__':
    kb = ArduinoKB()
    mouse = ArduinoMouse()

    scanner = ScreenScanner(need_location=True)
    scanner.allocate_memory()
    p = Process(target=run_scanner.run_scanner_server, kwargs=dict(scanner=scanner), )
    p.start()

    wait_until_not_pressed('[')
    model = FarmIskazh(kb=kb, mouse=mouse, screen_scanner=scanner, trajectory_name='iskazh_ice', )
    asyncio.run(model.drop_items())
