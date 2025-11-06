import os
from motor_control import copley

serial_port = os.environ.get('MOTOR', '/dev/ttyUSB2')
motor = motor_control.Drive(serial_port)



def print_position():

    print(motor.amp.name)
    print("\nMotor position in degrees:")
    print(motor.Get_Position())

    motor.amp.close()
    print('DONE!')


def print_angle(angle):
    # Test the motor:
    print(motor.amp.name)
    # Motor.Go_Home()
    print("\nMotor orientation printed in degrees (before/after rotation):")
    print(motor.Get_Position())
    motor.set_position(angle)

    # disable the drive after test:
    # print(Motor.Disable_drive()) #disabling the drive can move the motor a bit, so why ever disable?
    print(motor.Get_Position())

    # test homing
    # Motor.Go_Home()
    # print(Motor.Get_Position())
    motor.amp.close()
    print('DONE!')


def set_current_position_to_home():
    # Move the motor X deg relative to current position if arg is passed in (angle in degrees):
    # For example, "python Motor_Angle.py -5.0" should move the motor 5deg CW
    # Mostly intended for debug; without arg passed in script just prints current position without rotating the motor
    # Test the motor:
    print(motor.amp.name)
    print(motor.Get_Position())
    motor.go_home()
    print("\nMotor home position in degrees (should be 0):")
    print(motor.Get_Position())

    motor.amp.close()
    print('DONE!')