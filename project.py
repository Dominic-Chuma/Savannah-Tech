import json
from pathlib import Path


# 1. First the data structure to old the final report is created...
finalReport= {}

# 2. The function that does the reading and comparison is created/defined..
def load_file ():
    """ This function reads the content of nearby JSON files, compares their contents 
    and comes up with a summarative report in the form of a response in JSON format"""

    # 2.1 The data structure to hold the contents in the two documents for comparison is created.
    compareList = []

    # 2.2 This section fetches all JSON files available in the directory, reads their contents and stores their content in memory
    #  ---------- BEGINNING -------------
    p = Path('.')
    for x in p.glob('**/*.json'):
        
        try:
            with open(str(x), 'r') as file:

                data = json.load(file)
                # Here checks are made to ensure that the content in the JSON file is a lis of resources
                if isinstance(data, list):
                    # If so, then add to the compare list
                    compareList.append(data)
                # if not, say a dictionary,
                elif isinstance(data, dict):
                    # Ensure that it is placed in a list, so that it becomes a list of resources.
                    small = []
                    small.append(data)
                    # Now that it is a list of resources it can now be added to te compare list for comparison
                    compareList.append(small)
                else: # If the above 2 conditions are not met, clear the compare list and indicate the invalidity of the JSON file
                    compareList.clear()
                    print("JSON file must be a list of resources or contain a dictionary")
                    break
                  
        except: # If no JSON file is found, the below notification is displayed and the process is halted...
            print("Error: No JSON file found....!")
            break

    #  ---------- ENDING -------------


    #  2.3 This section holds the logic that compares the contents of the JSON files and drafts a report, where there is a mismatch

    #  ---------- BEGINNING -------------

    # LOGIC 1 = The Exact Match Logic
    if (compareList[0][0] == compareList[1][0]):

        print(finalReport)
        
        return finalReport
    
    # LOGIC 2 = The Missing Logic
    elif len(compareList[0][0]) != len(compareList[1][0]):

        print(finalReport)
        
        return finalReport
    
    # LOGIC 3 = The Mismatch Logic
    elif (len(compareList[0][0]) == len(compareList[1][0])) and (compareList[0][0] != compareList[1][0]):
        
        # The data structure to hold the changes spotted in the two documents is created.
        changeLog = []
        # Loop through the Key of dictionaries
        for key in compareList[0][0]:
            if compareList[0][0].get(key) == compareList[1][0].get(key):
                pass
            else:
                someChange = dict(KeyName = str(key), CloudValue = str(compareList[0][0].get(key)), IacValue = str(compareList[1][0].get(key)))
                changeLog.append(someChange)


        # This subsection in section 2.3 prepares the report.

        # ======  START ======
        finalReport.update({"CloudResourceItem": compareList[0][0]})
        finalReport.update({"IacResourceItem": compareList[1][0]})
        finalReport.update({"State": "Modified"})
        finalReport.update({"ChangeLog": changeLog})
        # ======  END ======
        
        print(finalReport)

        # Include a return statement
        return finalReport
    
    #  ---------- ENDING -------------










load_file()