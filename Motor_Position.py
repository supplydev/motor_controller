# MK 8/24/2017- simple program to test the motor uses copley.py - should be in the same directory as this file. 
# It can also be used to move the motor into position [1..8] if arg is passed in: 
# For example, "python Motor_Position.py 2" should move the motor into position 2 of shield mfg mode test (22.5deg CCW)
# without arg passed in, script will go through 8 test positions and return to 0deg
import sys
import os
Copley_AMP_installed = True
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
	print("Check that motor amp is on the same COM port as defined inside copley.py: amp = serial.Serial('/dev/ttyS2', 9600, timeout=0.1) #ttyS2 = COM3, ttyS3 = COM4, etc.")
	Copley_AMP_installed = False
	#raw_input("Press Enter to continue without motor automation or Ctrl-c to abort:")
	raw_input("Press Ctrl-c to abort:")

Motor = copley.Table(os.environ['SERIAL_MOTOR'])

def Turn_Motor(position):
	angle = 0.0
	pos = position

	#angle for position 1..8
	if pos == 1:
		angle = 7.5
	elif pos == 2:
		angle = 22.5
	elif pos == 3:	
		angle = 37.5
	elif pos == 4:	
		angle = 52.5
	elif pos == 5:	
		angle = -52.5
	elif pos == 6:	
		angle = -37.5
	elif pos == 7:	
		angle = -22.5
	elif pos == 8:	
		angle = -7.5
	else:	
		print("\n")	
	
	#Copley_AMP_installed = True

	# manually move the motor until Copley Controls Amp is installed:
	if True:
		if Copley_AMP_installed:
			#raw_input("Press Enter to automatically move into position %s(%sdeg):"%(pos,angle))
			Motor.Set_Absolute_Position(angle)
			angle = Motor.Get_Position()
		elif (pos>0):		
			raw_input("\nMove the turntable into position %s(%sdeg), then press Enter to continue:"%(pos,angle))
		
	return angle

	
# Test the motor:
print("Connected over "+Motor.amp.name)
#Motor.Go_Home() #set current position to 0 (without moving the motor)
print("\nMotor orientation:")

if len(sys.argv)>1:
	position = int(sys.argv[1]) #get target position from script call
	print"Current position before the move = "+str(Motor.Get_Position())+"deg"
	print "Position "+str(position)+" = str(Turn_Motor(position))+"deg"
else:	
	for pos in range(1,9):
		#print Turn_Motor(pos)
		print "Position "+str(pos)+" = "+str(Turn_Motor(pos))+"deg"
	# return to 0 position		
	Motor.Set_Absolute_Position(0)
	print"Return to zero, position = "+str(Motor.Get_Position())+"deg"
	
#disable the drive after test:
#print(Motor.Disable_drive()) #disabling the drive can move the motor a bit, so why ever disable?

Motor.amp.close()  
print('DONE!')
