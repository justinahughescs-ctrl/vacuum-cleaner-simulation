import random
class Vacuum:
  def __init__(self, room, step):
    self.room = room
    self.step = step

class Room:
  def __init__(self, roomA, roomB, roomC, roomD):
    self.roomA = roomA
    self.roomB = roomB
    self.roomC = roomC
    self.roomD = roomD

#Note: If robo cleans room +10 points, -2 points for leaving a room, -5 for every step a room remains dirty (req 50 consecutive steps to be implemented)

def main():

  start_point = Vacuum("A", 0) #Setting the starting room
  cur_room = start_point.room #Current Room

  performance = 0 #Used to keep track of robot performance

  learnProbA=learnProbB=learnProbC=learnProbD = 0 #Cleaning probability trackers

  probA=probB=probC=probD = 0 #for final computed probability

  roomA_track=roomB_track=roomC_track=roomD_track = 0 #Use these variables to track dirt 'life' before 50 steps
  roomA_count=roomB_count=roomC_count=roomD_count = False #going to keep track of dirt levels for each room
  start_dirt = Room(roomA_count, roomB_count, roomC_count, roomD_count) #Starting the dirt count levels to be 0 for each room

  step = int(input("Enter how many times the program will run: ")) #How many times the program will loop
  room_list = ["A", "A", "A", "A", "A", "A", "B", "C", "D", "D"] #60% A, 10% B, 10% C, 20% D = 100% - probability for dirt spawns
  rooms = ["A", "B", "C", "D"] #List of rooms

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
    if i <= 50: #After 50 steps, the vacuum shifts towards probability
      random_room = str(random.choice(rooms)) #Picks a random item from the rooms
      vacuum_tracker = Vacuum(random_room, step) #Updates Vacuum status
    else: #Use to have probability determine the room
      random_room = (random.randint(1, 100))
      #Since probability is a decimal, times by 100 for a whole number
      new_A = round((probA * 100))
      new_B = round((probB * 100) + new_A)
      new_C = round((probC * 100) + new_B)
      new_D = round((probD * 100) + new_C)
# print("New A:", round(new_A), "New B:", round(new_B), "New C:", round(new_C), "New D:", round(new_D))
      if random_room <= new_A:
        vacuum_tracker = Vacuum("A", step)
      elif random_room <= new_B:
        vacuum_tracker = Vacuum("B", step)
      elif random_room <= new_C:
        vacuum_tracker = Vacuum("C", step)
      elif random_room <= new_D:
        vacuum_tracker = Vacuum("D", step)
      else: #Back up check, can delete later
        random_room = str(random.choice(rooms))
        vacuum_tracker = Vacuum(random_room, step)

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

    #Robot Clean Check | Sensors and Acuators
    if cur_room == "A" and roomA_count == True:
      roomA_count = False
      performance += 10
      learnProbA += 1
      print("Cleaning dirt.")
    elif cur_room == "B" and roomB_count == True:
      roomB_count = False
      performance += 10
      learnProbB += 1
      print("Cleaning dirt.")
    elif cur_room == "C" and roomC_count == True:
      roomC_count = False
      performance += 10
      learnProbC += 1
      print("Cleaning dirt.")
    elif cur_room == "D" and roomD_count == True:
      roomD_count = False
      performance += 10
      learnProbD += 1
      print("Cleaning dirt.")

    #Robot Fail Clean Check - Keeps track of how long dirt remains in a room, resets counter when cleaned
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
      performance -= 2
    if roomB_track >= 50:
      performance -= 2
    if roomC_track >= 50:
      performance -= 2
    if roomD_track >= 50:
      performance -= 2

    #Robot learns what room is the mostly likely to have dirt
    if i > 0 and (learnProbA + learnProbB + learnProbC + learnProbD) >= 1: #Prevents a divide by 0 error
      probA = learnProbA / (learnProbA + learnProbB + learnProbC + learnProbD) #gets probs of each room having dirt
      probB = learnProbB / (learnProbA + learnProbB + learnProbC + learnProbD)
      probC = learnProbC / (learnProbA + learnProbB + learnProbC + learnProbD)
      probD = learnProbD / (learnProbA + learnProbB + learnProbC + learnProbD)

#print("probs of a b c d: ", round(probA, 1), round(probB, 1), round(probC, 1), round(probD, 1)) #not sure how accurate these are

    print("Performance measure after time step", i, ":", performance)
    print("Dirt Tracker Status:\nRoom A:", roomA_count, "\nRoom B:", roomB_count, "\nRoom C:", roomC_count, "\nRoom D", roomD_count)
    print("--------------------")

  #Count outside loop to determine room probability
  print("\nFinal Dirt Life Tracker", "\nA:", roomA_track, "\nB:", roomB_track, "\nC:", roomC_track, "\nD:", roomD_track)

main()

