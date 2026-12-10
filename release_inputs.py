import sys
import time

import serial


def release(port, command):
    with serial.Serial(port, 115200, timeout=0.1, write_timeout=1) as connection:
        # Opening a port can restart the Arduino. Give it time to accept commands.
        time.sleep(2)
        if connection.write(command) != len(command):
            raise serial.SerialTimeoutException('Incomplete release command')
        deadline = time.monotonic() + 1
        while connection.out_waiting:
            if time.monotonic() >= deadline:
                raise serial.SerialTimeoutException('Release command still pending')
            time.sleep(0.01)


def main():
    exit_code = 0
    for port, command in (('COM11', b'$,L;'), ('COM10', b'$,R;')):
        try:
            release(port, command)
            print(f'{port}: release sent', flush=True)
        except OSError as exc:
            print(f'{port}: {exc}', file=sys.stderr, flush=True)
            exit_code = 1
    return exit_code


if __name__ == '__main__':
    sys.exit(main())
