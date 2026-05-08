import pandas as pd
import os
import matplotlib.pyplot as plt



#for whole program

def show_main_menu():
    print('########## UFO Sightings Dashbord ##########')
    print('############################################')
    print('### 1. Sightings per county/city         ###')
    print('### 2. Reported Shapes and Colours       ###')
    #print('### 3. Date/Time of report               ###')
    print('### 3. Exit                              ###')
    print('############################################')
    print('############################################')

def main_menu_choice():
    show_main_menu()
    print('')
    choice = input('### Please select an option >> ')
    try:
        int(choice)
    except:
        os.system('cls')
        print('Error, Please select numerical option.')#checks for type errors
        main_menu_choice()
    else:
        if int(choice) < 1 or int(choice) > 3:
            os.system('cls')
            print('Error, Please select item within the range.')#checks fpr range errors
            main_menu_choice()
        else:
            return choice
    

def selection(a,b):
    t = True
    while t == True:
        print('#################')
        print('##select choice##')
        print('#################')
        print('## 1. ', a)
        print('## 2. ', b)
        print('#################')
        print('')
        choice = input('##Enter choice >> ')
        try:
            int(choice)
        except:
            os.system('cls')
            print('Error, please make numerical choice')#type error check
            t = True
        else:
            if int(choice) < 1 or int(choice) > 2:
                os.system('cls')
                print('Error, Please select choice within range')#range error check
            else:
                if choice == '1':
                    return a
                else:
                    return b


#for choice 1
#county
def get_countys():
    df = pd.read_csv('uk-ufo.csv')
    #get list of countys
    county_list = df['County'].unique()
    countys = []
    for i in county_list:
        countys.append(i)
    #print(countys)
    return countys 

def select_county(countys):
    t = True
    while t == True:
        print('##########################')
        print('##### Selcect County #####')
        print('##########################')
        count = 0
        for i in countys:
            count = count +1
            print('###', count,'.', i)
        print('##########################')
        print('')
        choice = input('###Please make selection >> ')
        try:
            int(choice)
        except:
            os.system('cls')
            print('Error, Please make numerical selection.')
            t = True
        else:
            if int(choice) < 1 or int(choice) > 22:
                os.system('cls')
                print('Error, Please enter option within the range.')
                t = True
            else:
                value = int(choice) - 1
                county = countys[value]
                return county
            
def ammount(county):
    df = pd.read_csv('uk-ufo.csv')
    county_count = 0
    total = 0
    for i in df['County']:
        total += 1
        if i == county:
            county_count += 1
    percentage = (int(county_count) / int(total)) * 100
    #written comparison
    print('There have been', county_count, 'UFO sightings in', county)
    print('That is aproximatly {}% of all sightings!'.format(int(percentage)))
    #comparison visual pie chart v
    y = [int(county_count), (int(total)- int(county_count))]
    my_labels = [county , '']
    my_colours = ['hotpink', 'black']
    plt.pie(y, labels= my_labels, colors=my_colours)
    plt.show()

#for citys

def get_citys():
    df = pd.read_csv('uk-ufo.csv')
    #get list of countys
    city_list = df['City'].unique()
    citys = []
    for i in city_list:
        citys.append(i)
    #print(countys)
    return citys   

def select_city(citys):
    t = True
    while t == True:
        print('##########################')
        print('###### Selcect City ######')
        print('##########################')
        count = 0
        for i in citys:
            count = count +1
            print('###', count,'.', i)
        print('##########################')
        print('')
        choice = input('###Please make selection >> ')
        try:
            int(choice)
        except:
            os.system('cls')
            print('Error, Please make numerical selection.')
            t = True
        else:
            if int(choice) < 1 or int(choice) > 22:
                os.system('cls')
                print('Error, Please enter option within the range.')
                t = True
            else:
                value = int(choice) - 1
                city = citys[value]
                return city
            
def ammount_city(city):
    df = pd.read_csv('uk-ufo.csv')
    city_count = 0
    total = 0
    for i in df['City']:
        total += 1
        if i == city:
            city_count += 1
    percentage = (int(city_count) / int(total)) * 100
    #written comparison
    print('There have been', city_count, 'UFO sightings in', city)
    print('That is aproximatly {}% of all sightings!'.format(int(percentage)))
    #comparison visual pie chart v
    y = [int(city_count), (int(total)- int(city_count))]
    my_labels = [city , '']
    my_colours = ['hotpink', 'black']
    plt.pie(y, labels= my_labels, colors=my_colours)
    plt.show()

#for choice 2
#for colour
def get_colour_list():
    df = pd.read_csv('uk-ufo.csv')
    colour_list = df['Colours Reported'].unique()
    colours = []
    for i in colour_list:
        colours.append(i)
    return colours

def get_colour_ammounts(colours):
    df = pd.read_csv('uk-ufo.csv')
    total = 0
    colour_ammounts = []
    for i in colours:
        total = df['Colours Reported'].value_counts().get(i, 0)
        colour_ammounts.append(int(total))  # keep as int, not str
        total = 0
    colours.pop(0) #had a weird empty value at start
    colour_ammounts.pop(0) #removes the weird empty value at start
    return colour_ammounts

def colour_graph(colours, ammounts):
    x = colours
    y = ammounts  # don't wrap in extra list
    plt.bar(x, y)
    plt.xlabel('Colour')
    plt.ylabel('Sightings')
    plt.title('UFO Sightings by Colour Reported')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()

#for shapes
def get_shapes_list():
    df = pd.read_csv('uk-ufo.csv')
    new_df = df.dropna()
    shape_list = new_df['Shape Reported'].unique()
    shapes = []
    for i in shape_list:
        shapes.append(i)
    #print(shapes) #for testing ['TRIANGLE', 'OTHER', 'OVAL', 'DISK', 'LIGHT', 'CIRCLE', 'CIGAR', 'CYLINDER', 'FIREBALL', 'SPHERE', nan, 'RECTANGLE', 'FORMATION', 'FLASH', 'CHEVRON', 'EGG', 'CONE', 'DIAMOND', 'VARIOUS', 'TEARDROP', 'CROSS', 'DELTA', 'ROUND', 'DOME', 'PYRAMID', 'CRESCENT', 'FLARE', 'HEXAGON']
    return shapes

def get_shape_ammounts(shapes):
    df = pd.read_csv('uk-ufo.csv')
    total = 0
    shape_ammounts = []
    for i in shapes:
        total = df['Shape Reported'].value_counts().get(i,0)
        shape_ammounts.append(int(total))
        total = 0
    #print(shape_ammounts) #for test [1889, 1402, 845, 2122, 2803, 1365, 617, 294, 1039, 1054, 0, 303, 434, 188, 248, 197, 60, 234, 333, 119, 36, 7, 2, 1, 1, 2, 1, 1]
    return shape_ammounts

def shape_graph(shapes, shape_ammounts):
    x = shapes
    y = shape_ammounts  
    plt.bar(x, y)
    plt.xlabel('Shape')
    plt.ylabel('Sightings')
    plt.title('UFO Sightings by Shape Reported')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


print('############################################')
print('########## Welcome to the UFO hub ##########')
print('############################################')
print('')
t = True
while t == True:
    choice = main_menu_choice()
    os.system('cls')
    if choice == '1':
        choice_2 = selection('county', 'city')
        if choice_2 == 'county':
            countys = get_countys()
            county = select_county(countys)
            os.system('cls')
            ammount(county)
        elif choice_2 == 'city':
            citys = get_citys()
            city = select_city(citys)
            ammount_city(city)
            t = True
    if choice == '2':
        os.system('cls')
        choice_2 = selection('colours', 'shapes')
        if choice_2 == 'colours':
            colours = get_colour_list()
            ammounts = get_colour_ammounts(colours)
            colour_graph(colours, ammounts)
        elif choice_2 == 'shapes':
            shapes = get_shapes_list()
            shape_ammounts = get_shape_ammounts(shapes)
            shape_graph(shapes, shape_ammounts)

        t = True
    # if choice == '3':
    #     print("area under constuction")
    #     t = True
    if choice == '3':
        os.system('cls')
        print("Thank you for using the UFO hub.")
        print('           Stay safe')
        print("          Don't Panic!")
        print('   May the force be with you')
        print('              and')
        print('     Live long and prosper.')
        exit()