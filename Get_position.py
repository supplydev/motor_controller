# MK 9/14/2017- simple script to print current motor position in deg using copley.py - should be in the same directory as this file. 
# For example, "python Get_position.py" 
# Mostly intended for debug
import sys
import os
try:
	#use compley.py amp driver:
	import copley as Motor
	# MK 6/19/2017- simple copley.py amp driver (may need to be modified for a different COM port COM3=ttyS2)
	# Position is always in degrees
	# Set_Absolute_Position() sets absolute position relative to zero
	# Get_Position() returns absolute position relative to zero
	# Set_Position() sets relative position from current position	
except:
	print("Warning: Can't 'import copley as Motor'! Likely copley.py file not found or py serial module not installed or copley.py can't connect to the amp over serial port :") 
	print("Check that motor amp is on the same COM port as defined inside copley.py: amp = serial.Serial('/dev/ttyS2', 9600, timeout=0.1) #ttyS2 = COM3, ttyS3 = COM4, etc.")
	#amp = serial.Serial('/dev/ttyS2', 9600, timeout=0.1) #ttyS3 = COM4
	#raw_input("Press Enter to continue without motor automation or Ctrl-c to abort:")
	raw_input("Press Ctrl-c to abort:")
	

device = Motor.Table(os.environ['SERIAL_MOTOR'])

# Test the motor:
print(device.amp.name)
print("\nMotor position in degrees:")
print(device.Get_Position()) 

device.amp.close()  
print('DONE!')
