import time
import serial
import argparse
import os

Motor_Full_Count = 2**20 #number of steps in 360deg rotation - veries per motor
#Motor_Full_Count = 4000 #number of steps in 360deg rotation - veries per motor

# do not modify:
Motor_Max_Speed = 0.05 #2.0/60.0 #2rpm#0.1  #in revolutions per second (10 sec to move the motor 360deg in this example) 
# convert Motor_Max_Speed from rev/sec to counts/sec (for example, 800 counts/sec in this example)
Counts_per_sec = Motor_Max_Speed * Motor_Full_Count * 10 #*10 is related to this amp programming model
Accel = Counts_per_sec/100 #0.133 #Counts_per_sec/3.0
Decel = Accel
Home_offset = 0 #in counts


def parse_args():
	parser = argparse.ArgumentParser()
	parser.add_argument('-p', '--position',
						dest='position',
						help='Gets the position of the rate table',
						action='store_true')
	parser.add_argument()

class Table(object):
	
	def __init__(self, serial_port):
		self.amp = serial.Serial(serial_port, 9600, timeout=0.1) #ttyS3 = COM4

	def Get_Position(self):
		# return position in degrees relative to Home_offset
		self.wait_for_motor_to_settle()
		self.amp.write("g r0x32\r") 	#Reads actual motor position from the drive
		resp = self.amp.readline()
		posstr = resp.split()
		pos = 360*(float(posstr[1])-int(Home_offset))/Motor_Full_Count
		pos = pos%360 
		if pos>180:
			pos = pos-360
		return pos

		
	def Set_Position(self, deg):
		# goes to new position in degrees (+ for CW, - for CCW) relative to current position
		if abs(deg)>180.0:
			err = "ERROR: Set_Position(%s) not allowed to move the motor beyond +/-180deg!"%deg
			print(err)
			return err
		# convert deg to count
		deg = float(deg%360)
		if deg>180:
			deg = deg-360
		count = Motor_Full_Count*deg/360
		#print(deg)
		self.amp.write("s r0xc8 256\r")  # 256 = relative move, 0 = abs  
		resp = self.amp.readline()       # read response
		#print(resp)  
		self.amp.write("s r0xca "+str(int(round(count)))+"\r") # program new position  
		resp = self.amp.readline()       # read response
		#print(resp)   
		self.amp.write("s r0xcb "+str(int(Counts_per_sec))+"\r") 
		resp = self.amp.readline()       # read response
		#print(resp)    
		self.amp.write("s r0xcc "+str(int(Accel))+"\r")  
		resp = self.amp.readline()       # read response
		#print(resp)   
		self.amp.write("s r0xcd "+str(int(Decel))+"\r") 
		resp = self.amp.readline()       # read response
		#print(resp) 
		self.amp.write("s r0x24 21\r")	# Enables the drive in programmed position mode
		resp = self.amp.readline()       # read response
		self.wait_for_motor_to_settle()
		#print("Move motor %sdeg:"%deg)
		self.amp.write("t 1\r")  		# execute the move
		resp = self.amp.readline()       # read response
		
		self.wait_for_motor_to_settle()
		return resp	
		
	def Set_Absolute_Position(self, deg):
		# goes to new position in degrees (+ for CW, - for CCW) relative to zero position
		if abs(deg)>60.0:
			err = "ERROR: Set_Absolute_Position(%s) not allowed to move the motor beyond +/-60deg!"%deg
			print(err)
			return err
		# convert deg to count
		deg = float(deg%360)
		if deg>180:
			deg = deg-360
		count = Motor_Full_Count*deg/360
		#print(deg)
		self.amp.write("s r0xc8 0\r")  # 256 = relative move, 0 = abs  
		resp = self.amp.readline()       # read response
		#print(resp)  
		self.amp.write("s r0xca "+str(int(round(count)))+"\r") # program new position  
		resp = self.amp.readline()       # read response
		#print(resp)   
		self.amp.write("s r0xcb "+str(int(Counts_per_sec))+"\r") 
		resp = self.amp.readline()       # read response
		#print(resp)    
		self.amp.write("s r0xcc "+str(int(Accel))+"\r")  
		resp = self.amp.readline()       # read response
		#print(resp)   
		self.amp.write("s r0xcd "+str(int(Decel))+"\r") 
		resp = self.amp.readline()       # read response
		#print(resp) 
		self.amp.write("s r0x24 21\r")	# Enables the drive in programmed position mode
		resp = self.amp.readline()       # read response
		self.wait_for_motor_to_settle()
		#print("Move motor %sdeg:"%deg)
		self.amp.write("t 1\r")  		# execute the move
		resp = self.amp.readline()       # read response
	
		self.wait_for_motor_to_settle()
		return resp	
			
	def motor_settled(self):
		stopped = False
		self.amp.write("g r0xa0\r") #bit 27 Set if trajectory is running or motor has not yet settled into position (within PositionTracking Error Limit) at the end of the move
		resp = self.amp.readline()
		#print(resp)	
		#remove v from reg value
		bit27str = resp.split()
		bit27 = int(bit27str[1])
		#if bit 27 == 0, then motor settled  
		bit27 = (bit27 & 0x08000000) >> 27
		#print(bit27)
		if bit27==0:
			stopped = True
		return stopped
		
	def wait_for_motor_to_settle(self):
		while not(self.motor_settled()):
			#print(" waiting for motor to settle")
			time.sleep(0.5)	
		return
		
	def Go_Home(self):
		self.amp.write("s r0xc4 "+str(int(Counts_per_sec))+"\r") # Sets the slow velocity X/10 counts/second
		resp = self.amp.readline()
	
		self.amp.write("s r0xc6 "+str(Home_offset)+"\r") #Sets the home offset to 0 counts.
		resp = self.amp.readline()
	
		self.amp.write("s r0x24 21\r")	# Enables the drive required forhoming
		resp = self.amp.readline()       # read response
		
		self.wait_for_motor_to_settle()
		self.amp.write("t 2\r") 	#Execute homing. Assumes all homing parameters have been previously set.
		resp = self.amp.readline()
		self.wait_for_motor_to_settle()
		return resp
		
	def Disable_Drive(self):
		self.amp.write("s r0x24 0\r") # Disable the drive.
		resp = self.amp.readline()
		return resp

def main():
	device = Table(os.environ['SERIAL_MOTOR'])
	args = parse_args()
	if args.position:
		print("\nMotor position in degrees:")
		print device.Get_Position()
		exit()
