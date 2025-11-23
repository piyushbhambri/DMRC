def loading_data():
    with open("data.txt","r") as f:
        text_lines=f.read().strip().split("\n")
    return text_lines

data_lines=loading_data()

metro={}

for data in data_lines:
    data=data.strip()

    if data=="":
        continue
    if data.startswith("#"):
        continue

    part_data=data.split(",")
    print(part_data)

    clean_data=list(map(str.strip,data.split(",")))
    print(clean_data)

    line_name=clean_data[0]
    start_station=clean_data[1]
    end_station=clean_data[2]
    travel_time=clean_data[3]
    interchange=clean_data[4]
    inter_name=clean_data[5]

    travel_time=int(travel_time)

    metro_route={
        "start_station":start_station,
        "end_station":end_station,
        "time":travel_time,
        "interchange":interchange,
        "inter_name":inter_name
    }

    # ✅ FIXED INDENTATION (these lines must be inside the loop)
    if line_name not in metro:
        metro[line_name]=[]

    metro[line_name].append(metro_route)

print(metro)

def time_to_min():
    travel_time=input()
    hours,min=travel_time.split(":")
    hours=int(hours)
    min=int(min)
    travel_time = (hours*60)+(min)


    if travel_time<360 and travel_time>1380:
        return None
    if (travel_time>=480 and travel_time<=600) or (travel_time>=1020 and travel_time<=1140):
        freq=4
    else:
        freq=8

    min_start=travel_time-360
    rem=min_start%freq

    if rem==0:
        return travel_time
    else:
        return travel_time+(freq-rem)
print(time_to_min())



