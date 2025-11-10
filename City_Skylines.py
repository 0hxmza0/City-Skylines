def create_city_grid(filename): #function defined for city grid which takes the filename as input
    with open(filename, 'r') as file:   # Opens the desired file in read mode and is kept in the variable of fie
        content = file.read().split()   #Reads all the content in the file and splits it into list of stings by whitespaces
        rows = int(content[0])  #converting the first element to an integer of the of the content list and kepts in the varibale of rows (header)
        cols = int(content[1])  #converting the second element to an integer of the of the content list and kepts in the varibale of cols   (header)
        offset = 2     #sets an offset variable to 2 to skip the first two elements which are the rows and columns in content

        city_grid = []  #creates an empty list sroed in the variable city_grid 
        for i in range(rows):   #loops the number of times of 'rows'and i will represent the index of the current row
            row = []    # Creating an empty list called 'row' for the current row's building heights
            for j in range(cols):   #loops the number of times of cols and j will represent the index of the current column
                index = offset + i * cols + j   #calculating the index in the 'content' list for the current building height and storing it in the variable 'index'
                row.append(int(content[index])) # Converts the string at of the calculated index to an integer and appends it to 'row' list
            city_grid.append(row)   # Appends the completed 'row' list to the 'city_grid'
    return city_grid    #returns the completed city grid


def display_city_grid(city_grid): # defining a function for display_city_grid which takes the 'city_grid' as input
    for row in city_grid:   #loops through each row in the city grid
        for i in range(len(row)):   # Loops through each element in the current 'row' to determine the length by using its index 'i' 
            if i == len(row) - 1:   # This it to check if the current element is the last element in the 'row'
                print(f"{row[i]:5}", end='') # Prints the last element formatted to take 5 spaces without needing a newline   
            else: #if its not the last element
                print(f"{row[i]:5} ", end='') # Prints the last element formatted to take 5 spaces without needing a newline   
        print() #prints an empty line to start printing the next elements


def find_skyscrapers(city_grid, height_threshold): #  Defining a funtion for find_skyscrapers taking 'city_grid' and 'height_threshold' as the input
    skyscrapers = [] #creating an empty list to store information about the skyscrapers in the variable 'skyscrappers'
    for row_index in range(len(city_grid)): #  Loops through the row index of the len of 'city_grid'
        for col_index in range(len(city_grid[row_index])):  # Loops through the column index of the current row index of the length of the city grid
            height = city_grid[row_index][col_index]  # Getting the building height at the current row and column index
            if height > height_threshold:   #checks if the current height is greater than the height threshold and if so
                skyscrapers.append([row_index, col_index, height]) # Then appends a list containing the row, column, and height to the list called 'skyscrapers'
    return skyscrapers #returns the complete list of skyscrapers of which the heights are greater than the threshold

def create_classification_grid(city_grid):  #defining a function of creating a classification grid with the city grid in the parameters
    classified_city_grid = []   #Creating an empty list and store it in a variable called classified_city_grid 
    for row in city_grid:   # loops through each row in city grid
        average_height = int(sum(row)/len(row)) #converting the result of the average height which is the sum of the rows divided by the length of rows to an integer
        classified = [] #creating an empty list which is going to store the current row's classification in a variable called 'classified' 
        for height in row: # loops through each height in the current row
            if height == average_height: #if the 'height' is equal to the 'average_height'
                classified.append(0) #then appends 0 to the classified list 
            elif height < average_height: #if the height is less than the average height
                classified.append(-1) #then it appends -1 to the classified list
            else: # if the height is greater than the average height
                classified.append(1) #then appends 1 to the classified list
        classified_city_grid.append(classified) #the final completed classified row is then appended to the classified_city_grid list
    return classified_city_grid #returns the classified_city_grid

def extract_columns(classified_grid):   #defining the function for extracting columns by using the classified grid as the input
    rows = len(classified_grid)  # Gets the number of rows in the 'classified_grid'
    cols = len(classified_grid[0]) # Gets the number of columns in the 'classified_grid'
    column = [] #creating an empty list to store the extracted columns in a varibale called column
    
    for col in range(cols): #loops through each col index
        current_col = [] # creating an empty list for storing the elements of the current column in 'current_col'
        for row in range(rows): # loops through each row index
            current_col.append(classified_grid[row][col]) #Appending the elements at the current row and column to 'current_col'
        column.append(current_col) # Appending the 'current_col' which is a complete column to the 'column' list
    return column #returns the list of extracted columns 
            
def is_same(columns):   #defining a function for if its same with using the input of columns
    for column in columns: # loops through each column in the list of columns
        first = column[0] # gets the first element of the current column
        all_same = True  # assume all elements are the same until proven otherwise
        for value in column:  # loops through each value in the current column
            if value != first: # if the current value is not equal to the first element of the column 
                all_same = False  # set all_same to False since a mismatch is found
        if all_same: # if all values in the column were the same
            return True #then if a match is found then it returns True which means at least one column has all same values
    return False # If the loops complete without finding a column where all values are the same then it returns False

def main():  #defining the main function
    filename = input("Enter filename: ")    #asks the user to input a filename and stores it in the variable of 'filename'
    city_grid = create_city_grid(filename) # it calls create_city_grid with 'filename' and stores the result in the variable 'city_grid'
    print() # prints an empty line 
    print("Metropolis Skyline Building Heights:") #print a header statement for the building heights
    display_city_grid(city_grid) # calls the display_city_grid to print the formatted 'city grid'
    print() #prints empty line
    height_threshold = int(input("Enter a height threshold: ")) #asks the user to input the height threshold converts it to an integer and then stores it in a variable called 'height_threshold'
    print() #prints an empty line
    print(f"Skyscrapers taller than {height_threshold}:") #prints the header for the height threshold
    skyscrapers = find_skyscrapers(city_grid, height_threshold) # calls find_skyscrapers and stores the final result in the variable 'skyscrapers'
    for building in skyscrapers: #loops through each building in the skyscrapers list 
        row, col, height = building # gets the 'row', 'col', and 'height' from the 'building' list
        print(f"Row: {row}, Column: {col}, Height: {height}m") # prints the row, column, and height of the current skyscraper
    classification = create_classification_grid(city_grid)  #calls the function create_classification_grid and stores the result in the variable 'classification'
    print() #prints empty line
    print("Classified Grid:") #prints the header of the classified grid
    print(classification) #prints the classification grid
    columns = extract_columns(classification) #calls the extract_columns function with classification in the parameter and stores the result in the variable 'columns'
    print() #prints empty line
    print("Columns:") #prints the header for the extacted columns
    print(columns) #prints the extracted columns
    appeal = is_same(columns) #calls the function is_same with columns in the parameter and stores it in the variable 'apppeal'
    if appeal: #if appeal is true
        print("Has visual appeal.") #then prints this statement
    else: #if its not true 
        print("Does not have a visual appeal.") #then prints this statement if false
main() #calls the main funtion to execute