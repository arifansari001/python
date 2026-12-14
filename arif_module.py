import random

feet_in_miles = 5280
meters_in_kilometers = 1000
beatles = [" josh ", " krish "," karl "," Gotham "]

def get_file_ext(filename):
    return filename[filename.index(".") + 1 :]

def roll_dice(num):
    return random.randint(1, num)