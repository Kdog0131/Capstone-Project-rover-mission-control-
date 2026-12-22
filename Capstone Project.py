import math #Here I imported the math library so that the program can use its functions.

class current_position_estimates: #Here I made a class named current_position_estimates.
   
    def how_far_from_original_path(self, guessed_spot, real_spot): #Here I made a function named how_far_from_original_path
        return math.dist(guessed_spot, real_spot) #Here I have the method return the result of whatever the guessed_spot and real_spot variables are holding. I also have the math import use its dist function so that it handles the coordinate measurements.
 

position = current_position_estimates() #Here I create a variable named use and inside it I have it call the current_position_estimates class so that the class can be called and used anywhere in the program.

coordinates_to_calculate = position.how_far_from_original_path((10, 4), (13, 8)) #Here I made a variable named coordinates_to_calculate and inside it I have the use variable call the how_far_from_original_path method with the tuple coordinates (10, 4), (13, 8) in its argument.

print(coordinates_to_calculate) #Here I made a print statement that prints out the results of the coordinates_to_calculate variables calculation.

class wheel_turn_readings: #here I made a class named wheel_turn_readings
    def __init__(self, turn_time, wheel_movement): #Here I made a Method named __init__ with self, time, wheel_movement
        self.turn_time = turn_time #Here I have self initalize turn_time to itself.
        self.wheel_movement = wheel_movement #Here I have self initalize wheel_movement to itself.

reading = wheel_turn_readings("2:05 PM", 120) #Here I made a variable named reading and inside it I have it call the wheel_turn_reading class with the string "2:05 PM" and 120 in its argument.
print(reading.turn_time, reading.wheel_movement) #Here I made a print statement that prints out what the reading variable is storing.

class original_surveyed_path: #Here I made a class named original_surveyed_path
    def __init__(self, path_time, real_map_position): #Here I made a Method named __init__, with self, path_time and real_map_position in its parameters.
        self.path_time = path_time #Here I have self initalize path_time to itself.
        self.real_map_position = real_map_position #Here I have self initalize real_map_position

original_path = original_surveyed_path("6:04 PM", 320) #Here I made a variable named original_path and inside it I have it call the original_surveyed_path class with the string "6:04 PM" for the path time, and 320 for the real map position.
print(original_path.path_time, original_path.real_map_position) #Here I made a print statement that prints out what the original_path variable is storing.

class terrain_and_terrain_images: #Here I made a class named terrain_and_images
    def __init__(self, terrain_label, photo_filename): #Here I made a method named __init__, which has self, terrain_label, and photo_filename as its parameters.
        self.terrain_label = terrain_label #Here I have self initalise terrain_label to itself.
        self.photo_filename = photo_filename #Here I have self initalize photo_filename to itself.

Terrain_reading = terrain_and_terrain_images("Sand", "Mars terrain images") #Here I made a variable named Terrain_reading and inside it I have it call the terrain_and_terrain_images class with the strings
print(Terrain_reading.terrain_label, Terrain_reading.photo_filename)