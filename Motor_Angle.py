# MK 8/25/2017- simple program to test the motor uses copley.py - should be in the same directory as this file. 
# Move the motor X deg relative to current position if arg is passed in (angle in degrees): 
# For example, "python Motor_Angle.py -5.0" should move the motor 5deg CW
# Mostly intended for debug; without arg passed in script just prints current position without rotating the motor
import sys
import os
try:
	#use compley.py amp driver:
	import copley 
	# MK 6/19/2017- simple copley.py amp driver (may need to be modified for a different COM port COM3=ttyS2)
	# Position is always in degrees
	# Set_Absolute_Position() sets absolute position relative to zero
	# Get_Position() returns absolute position relative to zero
	# Set_Position() sets relative position from current position	
except:
	print("Warning: Can't 'import copley as Motor'! Likely copley.py file not found or py serial module not installed or copley.py can't connect to the amp over serial port :") 
	print("Check that motor amp is on the same COM port as defined inside copley.py: amp = serial.Serial('/dev/ttyUSB2', 9600, timeout=0.1) #ttyS2 = COM3, ttyS3 = COM4, etc.")
	#amp = serial.Serial('/dev/ttyS2', 9600, timeout=0.1) #ttyS3 = COM4
	#raw_input("Press Enter to continue without motor automation or Ctrl-c to abort:")
	raw_input("Press Ctrl-c to abort:")
	
Motor = copley.Table(os.environ['SERIAL_MOTOR'])


# Test the motor:
print(Motor.amp.name)
#Motor.Go_Home()
print("\nMotor orientation printed in degrees (before/after rotation):")
print(Motor.Get_Position()) 
if len(sys.argv)>1:
	angle = float(sys.argv[1]) #get target position from script call
	Motor.Set_Position(angle)
else:	
	print("\nWarning: no angle arg passed in! Motor didn't move.")

#disable the drive after test:
#print(Motor.Disable_drive()) #disabling the drive can move the motor a bit, so why ever disable?
print(Motor.Get_Position()) 

#test homing
#Motor.Go_Home()
#print(Motor.Get_Position()) 
Motor.amp.close()  
print('DONE!')
