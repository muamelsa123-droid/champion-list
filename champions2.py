#****************************************************************************************************
#
# Name: Muamel Al-Ebadi
# Course: COSC 2110 Computer Languages: Python
# Assignment: champion2.py
# Due Date: 02/26/2025
# Description: This program will display the winning team of each year and which year they won
#               then allow us to delete, update those team
# 
#
#****************************************************************************************************

def get_dict(team_list):
    team_dict = {}
    year = 1903 
    for team in team_list:
        if team != 'none':
            if team not in team_dict:
                team_dict[team] = set()
            team_dict[team].add(year)
            year += 1
        if year == 1904 or year == 1994:
            year += 1
    return team_dict

#****************************************************************************************************


def display(team_dict):
    tracker = 0
    for key, value in team_dict.items():
        print(key, value)
        tracker += 1
    if tracker + 1 % 8 == 0:
      print()

#****************************************************************************************************


def search_team(team_dict):
    team = input('Enter the team name: ')
    if team in team_dict:
        print(team, ' won in the years: ', sorted(team_dict[team]))
    else:
        print(team, ' has never won a World Series.')

#****************************************************************************************************

def delete_team(team_dict):
    team = input('Enter the team name to delete: ')
    if team in team_dict:
        del team_dict[team]
        print(team, ' has been deleted.')
    else:
        print(team, ' not found.')

#****************************************************************************************************

def update_team(team_dict):
    team = input('Enter the team to update: ')
    if team in team_dict:
        user_years = input('Enter new winning years (seperated by space): ')
        new_years = user_years.split()
        new_years = {int(year) for year in new_years}
        team_dict[team] = new_years
        print(team, ' has been updated')
    else:
        print(team, ' not found.')
        
#****************************************************************************************************

def main():
    try:
        infile = open('WorldSeriesWinners.txt', 'r')
        teamlist = [line.strip() for line in infile]
        
        team_dict = get_dict(teamlist)


        try:
            choice = 0
            while choice != 5:
                print('Menu Options:')
                print('1. Search Team')
                print('2. Display all teams and their winning years')
                print('3. Delete a team')
                print('4. Update a team')
                print('5. Quit')
                print ('-' * 40)
                choice = int(input('Enter your choice: '))
                if choice == 1:
                    search_team(team_dict)
                elif choice == 2:
                    display(team_dict)
                elif choice == 3:
                    delete_team(team_dict)
                elif choice == 4:
                    update_team(team_dict)
                elif choice == 5:
                    print('Goodbye!')
                else:
                    choice = int(input('Please enter a number between 1 and 5.'))
        except ValueError:
            choice = int(input('Please input a valid choice.'))
    except FileNotFoundError:
        print('File not found.')

if __name__ == '__main__':
    main()

#****************************************************************************************************

"""Menu Options:
1. Search Team
2. Display all teams and their winning years
3. Delete a team
4. Update a team
5. Quit
----------------------------------------
Enter your choice: 2
Boston Americans {1903}
New York Giants {1921, 1954, 1922, 1933, 1905}
Chicago White Sox {2005, 1906, 1917}
Chicago Cubs {1907, 1908}
Pittsburgh Pirates {1925, 1960, 1971, 1909, 1979}
Philadelphia Athletics {1929, 1930, 1910, 1911, 1913}
Boston Red Sox {2004, 2007, 1912, 1915, 1916, 1918}
Boston Braves {1914}
Cincinnati Reds {1990, 1940, 1975, 1976, 1919}
Cleveland Indians {1920, 1948}
New York Yankees {1923, 1927, 1928, 1932, 1936, 1937, 1938, 1939, 1941, 1943, 1947, 1949, 1950, 1951, 1952, 1953, 1956, 1958, 1961, 1962, 1977, 1978, 1996, 1998, 1999, 2000}
Washington Senators {1924}
St. Louis Cardinals {1926, 1931, 1964, 1934, 1967, 1942, 2006, 1944, 1946, 1982}
Detroit Tigers {1968, 1945, 1984, 1935}
Brooklyn Dodgers {1955}
Milwaukee Braves {1957}
Los Angeles Dodgers {1988, 1959, 1963, 1965, 1981}
Baltimore Orioles {1970, 1966, 1983}
New York Mets {1969, 1986}
Oakland Athletics {1989, 1972, 1973, 1974}
Philadelphia Phillies {2008, 1980}
Kansas City Royals {1985}
Minnesota Twins {1987, 1991}
Toronto Blue Jays {1992, 1993}
Atlanta Braves {1995}
Florida Marlins {2003, 1997}
Arizona Diamondbacks {2001}
Anaheim Angels {2002}
Menu Options:
1. Search Team
2. Display all teams and their winning years
3. Delete a team
4. Update a team
5. Quit
----------------------------------------
Enter your choice: 4
Enter the team to update: Anaheim Angels
Enter new winning years (seperated by space): 2003 2004
Anaheim Angels  has been updated
Menu Options:
1. Search Team
2. Display all teams and their winning years
3. Delete a team
4. Update a team
5. Quit
----------------------------------------
Enter your choice: 3
Enter the team name to delete: Anaheim Angels
Anaheim Angels  has been deleted.
Menu Options:
1. Search Team
2. Display all teams and their winning years
3. Delete a team
4. Update a team
5. Quit
----------------------------------------
Enter your choice: 2
Boston Americans {1903}
New York Giants {1921, 1954, 1922, 1933, 1905}
Chicago White Sox {2005, 1906, 1917}
Chicago Cubs {1907, 1908}
Pittsburgh Pirates {1925, 1960, 1971, 1909, 1979}
Philadelphia Athletics {1929, 1930, 1910, 1911, 1913}
Boston Red Sox {2004, 2007, 1912, 1915, 1916, 1918}
Boston Braves {1914}
Cincinnati Reds {1990, 1940, 1975, 1976, 1919}
Cleveland Indians {1920, 1948}
New York Yankees {1923, 1927, 1928, 1932, 1936, 1937, 1938, 1939, 1941, 1943, 1947, 1949, 1950, 1951, 1952, 1953, 1956, 1958, 1961, 1962, 1977, 1978, 1996, 1998, 1999, 2000}
Washington Senators {1924}
St. Louis Cardinals {1926, 1931, 1964, 1934, 1967, 1942, 2006, 1944, 1946, 1982}
Detroit Tigers {1968, 1945, 1984, 1935}
Brooklyn Dodgers {1955}
Milwaukee Braves {1957}
Los Angeles Dodgers {1988, 1959, 1963, 1965, 1981}
Baltimore Orioles {1970, 1966, 1983}
New York Mets {1969, 1986}
Oakland Athletics {1989, 1972, 1973, 1974}
Philadelphia Phillies {2008, 1980}
Kansas City Royals {1985}
Minnesota Twins {1987, 1991}
Toronto Blue Jays {1992, 1993}
Atlanta Braves {1995}
Florida Marlins {2003, 1997}
Arizona Diamondbacks {2001}
Menu Options:
1. Search Team
2. Display all teams and their winning years
3. Delete a team
4. Update a team
5. Quit
----------------------------------------
Enter your choice: 5
Goodbye!"""
