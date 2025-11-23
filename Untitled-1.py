# with open("metro_data.txt", "r") as f:# will start with compiling the metra data from the text file
#     lines = f.readlines()  # lines will contain all the data of metro lines with times and stations

# metrodata = {}     # dict to hold metro stations as keys and list of tuples with end station and time as values
# interchange = {}   # dict to hold metro stations as keys and list of transfer stations as values

# for line in lines:
#     stripline = line.strip()
#     if len(stripline) == 0:
#         continue
#     if stripline[0] == "#":
#         continue
#     parts = stripline.split(",") 
#     line_name = parts[0].strip()         
#     start = parts[1].strip()
#     end = parts[2].strip()
#     time = int(parts[3].strip())           

#     if len(parts) >= 5:
#         transfer = parts[4].strip()
#     else:
#         transfer = "None"
#     if start not in metrodata:
#         metrodata[start] = []
#     metrodata[start].append((end, time,line_name)) #will append to the dict the subsequent and preceding stations with time taken

#     if end not in metrodata:
#         metrodata[end] = []
#     metrodata[end].append((start, time,line_name))
#     if transfer != "None":
#         if start not in interchange:
#             interchange[start] = []
#         interchange[start].append(transfer)#will append to the dict the interchange stations

#         if end not in interchange:
#             interchange[end] = []
#         interchange[end].append(transfer)
# def next_metro(t):  # t = "HH:MM"
#     h, m = t.split(":")
#     current = int(h)*60 + int(m)  # convert to minutes

#     start = 6*60   
#     end = 23*60   
#     if current < start:  # before 6 am → no metro
#         print("No metro service before 06:00")
#         return 
#     if current > end: # after 11 pm → no metro
#         print("No metro available after 23:00")
#         return
#     if (8*60 <= current <= 10*60) or (17*60 <= current <= 19*60):    # frequency
#         freq = 4   
#     else:
#         freq = 8   
#     diff = current - start
#     next_train = start + ((diff // freq) + 1) * freq

# #     if next_train > end:
# #         print("No metro available after 23:00")
# #         return
# #     nh = next_train // 60 # convert back to HH:MM
# #     nm = next_train % 60
# #     print(f"{nh:02d}:{nm:02d}")


# def time():
#     t=int(input())

#     if t<360 and t>1380:
#         return None
#     if (t>=480 and t<=600) or (t>=1020 and t<=1140):
#         freq=4
#     else:
#         freq=8

#     min_start=t-360
#     rem=min_start%freq

#     if rem==0:
#         return t
#     else:
#         return t+(freq-rem)
# print(time())

def time_to_min():
    travel_time=input()
    hours,min=travel_time.split(":")
    hours=int(hours)
    min=int(min)
    return (hours*60)+(min)

print(time_to_min())