import random
class Vacuum:
  def __init__(self, room, step, sensor, acuator): #May make a seperate class for Rooms and Dirt count
    self.room = room
# self.dirt = dirt
    self.step = step
    self.sensor = sensor #Used to determine if a room is dirty
    self.acuator = acuator #Used to clean a room if its dirty

class Room:
  def __init__(self, roomA, roomB, roomC, roomD):
    self.roomA = roomA
    self.roomB = roomB
    self.roomC = roomC
    self.roomD = roomD


#Note: If robo cleans room +10 points, -2 points if it moves to another room, -5 if dirt 'life' exceeds 50 steps in a row

def main():

  start_point = Vacuum("A", 0, False, False) #May change is sensor/acuator in diff class
  cur_room = start_point.room #Current Room

  performance = 0 #Used to keep track of robot performance

  roomA_track=roomB_track=roomC_track=roomD_track = 0 #Use these variables to track dirt 'life' before 50 steps
  roomA_count=roomB_count=roomC_count=roomD_count = False #going to keep track of dirt levels for each room
  start_dirt = Room(roomA_count, roomB_count, roomC_count, roomD_count) #Starting the dirt count levels to be 0 for each room / may delete later

  step = int(input("Enter how many times the program will run: ")) #How many times the program will loop
  room_list = ["A", "A", "A", "A", "A", "A", "B", "C", "D", "D"] #60% A, 10% B and C, 20% D = 100% - probability for dirt spawns
  rooms = ["A", "B", "C", "D"]
  for i in range(step):

    #Dirt Generator
    random_dirt = str(random.choice(room_list))
    if random_dirt == "A":
      roomA_count = True
    elif random_dirt == "B":
      roomB_count = True
    elif random_dirt == "C":
      roomC_count = True
    else:
      roomD_count = True

    dirt_tracker = Room(roomA_count, roomB_count, roomC_count, roomD_count) #Updating the Room status with dirt count

    #Room Generator
    random_room = str(random.choice(rooms)) #Picks a random item from the rooms
    vacuum_tracker = Vacuum(random_room, step, True, True) #Updates Vacuum status

    #Printing out current step status of the Vacuum
    print("TimeStep:", i, "\nDirt Update Status:", random_dirt, "\nRobot Location:", cur_room)

    #Robot Move Check
    if i == 0: #So we dont go from room A -> C at the first step since we just starting
      print("Starting in room", cur_room)
    elif cur_room == vacuum_tracker.room: #Tracks in robot is staying in the current room
      print("Already in room", cur_room + ". Staying here.")
    else: #Tracks if robot is moving to a different room
      print("Moving to room", vacuum_tracker.room, "from", cur_room + ".")
      performance -= 2
      cur_room = vacuum_tracker.room

    #Robot Clean Check
    if cur_room == "A" and roomA_count == True:
      roomA_count = False
      performance += 10
      print("Cleaning dirt.")
    elif cur_room == "B" and roomB_count == True:
      roomB_count = False
      performance += 10
      print("Cleaning dirt.")
    elif cur_room == "C" and roomC_count == True:
      roomC_count = False
      performance += 10
      print("Cleaning dirt.")
    elif cur_room == "D" and roomD_count == True:
      roomD_count = False
      performance += 10
      print("Cleaning dirt.")

    #Robot Fail Clean Check
    if roomA_count == True:
      roomA_track += 1
    else:
      roomA_track = 0

    if roomB_count == True:
      roomB_track += 1
    else:
      roomB_track = 0

    if roomC_count == True:
      roomC_track += 1
    else:
      roomC_track = 0

    if roomD_count == True:
      roomD_track += 1
    else:
      roomD_track = 0

    #Prolong dirt punish
    if roomA_track >= 50:
      performance -= 5
    if roomB_track >= 50:
      performance -= 5
    if roomC_track >= 50:
      performance -= 5
    if roomD_track >= 50:
      performance -= 5

    print("Performance measure after time step", i, ":", performance)
    print("Dirt Tracker Status:\nRoom A:", roomA_count, "\nRoom B:", roomB_count, "\nRoom C:", roomC_count, "\nRoom D", roomD_count)
    print("--------------------")

  #Count outside loop to determine room probability
  print("\nFinal Dirt Probability Status Tracker", "\nA:", roomA_track, "\nB:", roomB_track, "\nC:", roomC_track, "\nD:", roomD_track)

main()
