import requests 
import pandas as pd
import matplotlib.pyplot as plt

def weather1():
    for i,c in enumerate(cities, start=1    ):
                print(i,c)
                menu[i]=c
           
              
    choice = int(input("-------------------------\nEnter the number of the city: "))
    ch = menu[choice]
    lat,long = cities[ch]
    
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&hourly=temperature_2m,precipitation"
    response = requests.get(url)
    data = response.json()
              
    t = data["hourly"]["time"]
    temp = data["hourly"]["temperature_2m"]
    prec = data["hourly"]["precipitation"]
              
    df = pd.DataFrame({"Time": t,"Temperature":temp,"Precipitation":prec})
    subc = int(input("-------------------------------------\n1.Check Temperature\n2.Check Precipitation\n3.Check Both\n-------------------------------------\nEnter the action you want to perform: "))
    if subc==1:
       

        plt.plot(df["Time"],df["Temperature"], label="Temperature")
        plt.xlabel("Time")
        plt.ylabel("Temperature")
        plt.title("Temperature Graph")
        plt.legend()
        plt.xticks(df["Time"][::12],rotation=45)
        plt.show()
    elif subc==2:
        
        plt.plot(df["Time"],df["Precipitation"], label="Precipitation")
        plt.xlabel("Time")
        plt.ylabel("Precipitation")
        plt.title("Precipitation Graph")
        plt.legend()
        plt.xticks(df["Time"][::12],rotation=45)
        plt.show()
    elif subc==3:

        ax1=plt.gca()
        ax2=ax1.twinx()
        ax1.plot(df["Time"],df["Temperature"],label="Temperature")
        ax2.bar(df["Time"],df["Precipitation"],label="Precipitation", color="skyblue")
        ax1.set_ylabel("Temperature(°C)")
        ax2.set_ylabel("Precipitation(mm)")
        line1,label1 = ax1.get_legend_handles_labels()
        line2,label2 = ax2.get_legend_handles_labels()
        ax1.legend(line1+line2,label1+label2)
        #plt.plot(df["Time"],df["Temperature"], label="Temperature")
        #plt.bar(df["Time"],df["Precipitation"], label="Precipitation")
        #plt.xlabel("Time")
        #plt.ylabel("Temperature & Precipitation")
        #plt.legend()
        ax1.set_xticks(df["Time"][::12])
        ax1.set_xticklabels(df["Time"][::12],rotation=45)
        plt.show()

def weather2():
    for i,c in enumerate(cities, start=1):
            print(i,c)
            menu[i]=c

    s = (input("-----------------------------------\nEnter the numbers of the cities seperated by commas: "))
    slist = s.split(",")
    for ch in slist:
        sno = int(ch)
        
        c1 = menu[sno]
        lat,long = cities[c1]  
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&hourly=temperature_2m,precipitation"
        response = requests.get(url)
        data = response.json()    
        t = data["hourly"]["time"]
        temp = data["hourly"]["temperature_2m"]
        prec = data["hourly"]["precipitation"]
        df = pd.DataFrame({"Time": t,"Temperature":temp,"Precipitation":prec})
        alldata[c1]=df  

    subc = int(input("-------------------------------------\n1.Check Temperature\n2.Check Precipitation\n3.Check Both\n-------------------------------------\nEnter the action you want to perform: "))
    if subc==1:
        for city,data in alldata.items():
            plt.plot(data["Time"],data["Temperature"], label=city)
            timestamp = df["Time"]

        plt.xlabel("Time")
        plt.ylabel("Temperature")
        plt.xticks(timestamp[::12],rotation=45)
        plt.legend()
        plt.show()
    elif subc==2:
        for city,data in alldata.items():
            plt.plot(data["Time"],data["Precipitation"], label=city)
            timestamp = df["Time"]

        plt.xlabel("Time")
        plt.ylabel("Precipitation")
        plt.xticks(timestamp[::12],rotation=45)
        plt.legend()
        plt.show()
    elif subc==3:
        for city,data in alldata.items():
            plt.plot(data["Time"],data["Temperature"], label=city)
            timestamp = df["Time"]

        plt.xlabel("Time")
        plt.ylabel("Temperature")
        plt.xticks(timestamp[::12],rotation=45)
        plt.legend()
        #plt.show()
        plt.figure()
        for city,data in alldata.items():
            plt.plot(data["Time"],data["Precipitation"], label=city)
            timestamp = df["Time"]

        plt.xlabel("Time")
        plt.ylabel("Precipitation")
        plt.xticks(timestamp[::12],rotation=45)
        plt.legend()
        plt.show()

alldata={}

cities = {
    "Bengaluru": (12.9791, 77.5913),
    "New Delhi": (28.6600, 77.2300),
    "Mumbai": (19.0758, 72.8775),
    "Kolkata": (22.5675, 88.3700),
    "Chennai": (13.0825, 80.2750),  
    "Hyderabad": (17.3617, 78.4747),
    "Ahmedabad": (23.0219, 72.5797),
    "Pune": (18.5211, 73.8553),
    "Jaipur": (26.9150, 75.8200),
    "Lucknow": (26.8470, 80.9470)
}
menu = {}

firstchoice = int(input("-----------------------------------------------\n1.View the Weather for a particular city:\n2.Compare the weather for two or more cities.\n-----------------------------------------------\nEnter Action you want to perform: "))
if firstchoice == 1:
    weather1()
    
elif firstchoice==2:
    weather2()


         


