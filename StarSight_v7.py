import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt 
try:
    old_data= pd.read_csv("Starsight_observations.csv")
    nights=old_data["Night"].to_list()
    dates= old_data["Date"].to_list()
    clouds=old_data["CloudCover"].to_list()
    moons=old_data["MoonBrightness"].to_list()
    scores=old_data["Score"].to_list()
    humidities=old_data["Humidity"].to_list()
    bortles=old_data["BortleScale"].to_list()
    transparencies=old_data["Transparency"].to_list()
    print("Previous Observations:")
    print(old_data.to_string(index=False))
    print()
except FileNotFoundError:
    nights=[]
    dates=[]
    clouds=[]
    moons=[]
    scores=[]
    humidities = []
    bortles = []
    transparencies = []
def get_date(prompt):

    while True:

        date = input(prompt)

        try:
            datetime.strptime(date, "%d-%m-%Y")
            return date

        except ValueError:
            print("Invalid date.")
            print("Please use DD-MM-YYYY format.")

def classify_night(score):

    if score >= 85:
        print("Excellent Observation Night")

    elif score >= 65:
        print("Good Observation Night")

    elif score >= 40:
        print("Average Observation Night")

    else:
        print("Poor Observation Night")

def get_transparency(prompt):

    while True:

        try:
            value = int(input(prompt))

            if 1 <= value <= 5:
                return value

            else:
                print("Invalid Input")
                print("Please enter a transparency value between 1 and 5")

        except ValueError:
            print("Invalid Input")
            print("Please enter a number, not text")

def get_bortle_scale(prompt):

    while True:

        try:
            value = int(input(prompt))

            if 1 <= value <= 9:
                return value

            else:
                print("Invalid Input")
                print("Please enter a Bortle value between 1 and 9")

        except ValueError:
            print("Invalid Input")
            print("Please enter a number, not text")

def get_percentage(prompt):
    while True:
        try:
            value=int(input(prompt))
            if 0<=value<=100:
                return value
            else: 
                print("Invalid Input")
                print("Please enter a value between 0 and 100") 
        except ValueError:
            print("Invalid Input")
            print("Please enter a number, not text")

def calculate_score(cloud_cover, moon_brightness, bortle, humidity, transparency):

    if cloud_cover >= 90:
        return 0

    bortle_penalty = (bortle - 1) / 8
    transparency_penalty = (5 - transparency) / 4

    score = 100
    score -= cloud_cover * 0.46
    score -= bortle_penalty * 100 * 0.24
    score -= moon_brightness * 0.18
    score -= transparency_penalty * 100 * 0.12

    if humidity >= 85:
        score -= 10

    if score < 0:
        score = 0

    return round(score, 1)

def recommend_target(cloud_cover, moon_brightness, humidity, bortle, transparency):

    if cloud_cover >= 90:
        print("Recommended Target: No Observation - Sky Covered")

    elif humidity >= 85:
        print("Recommended Target: Avoid Long Telescope Sessions - Dew Risk")

    elif bortle <= 3 and moon_brightness < 30 and transparency >= 4:
        print("Recommended Target: Galaxies, Nebulae and Deep-Sky Objects")

    elif bortle <= 5 and moon_brightness < 50 and transparency >= 3:
        print("Recommended Target: Star Clusters and Bright Nebulae")

    elif moon_brightness >= 70:
        print("Recommended Target: Moon, Jupiter, Saturn and Bright Planets")

    elif bortle >= 7:
        print("Recommended Target: Moon, Planets and Double Stars")

    else:
        print("Recommended Target: General Astronomy Observation")

while True:
    night=(len(dates)+1)
    print("Night", night)
    date = get_date("Enter Date (DD-MM-YYYY): ")
    cloud_cover=get_percentage("Enter cloud cover(%):")
    moon_brightness=get_percentage("Enter moon brightness(%):")
    humidity = get_percentage("Enter humidity (%): ")
    bortle = get_bortle_scale("Enter Bortle Scale (1-9): ")
    print("Transparency Scale")
    print("1 - Very Poor")
    print("2 - Poor")
    print("3 - Average")
    print("4 - Good")
    print("5 - Excellent")
    transparency = get_transparency("Enter transparency (1-5): ")
    score=calculate_score(cloud_cover, moon_brightness, bortle, humidity, transparency)
    scores.append(score)
    dates.append(date)
    clouds.append(cloud_cover)
    moons.append(moon_brightness)
    nights.append(night)
    humidities.append(humidity)
    bortles.append(bortle)
    transparencies.append(transparency)
    print("Observation score:",score)
    classify_night(score)
    recommend_target(cloud_cover, moon_brightness, humidity, bortle, transparency)
    print()
    answer=input("Stop?(y/n):")
    if answer=="y":
        break


data = pd.DataFrame({
"Night":nights,
"Date": dates,
"CloudCover": clouds,
"MoonBrightness": moons,
"Humidity": humidities,
"BortleScale": bortles,
"Transparency": transparencies,
"Score": scores
})
data.to_csv("starsight_observations.csv", index=False)

data["Month"] = pd.to_datetime(
    data["Date"],
    format="%d-%m-%Y"
    ).dt.month_name()
month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

data["Month"] = pd.Categorical(
    data["Month"],
    categories=month_order,
    ordered=True
)

def display_statistics(data):
    excellent=0
    average=0
    poor=0
    print()
    print("===StarSight Statistics===")
    print()
    print("Total Nights observed:", len(data))
    best_night=data.loc[data["Score"].idxmax()]
    print("Best Observation Night: Night", best_night["Night"])
    print("Date:", best_night["Date"])
    print("Score:", best_night["Score"])
    worst_night = data.loc[data["Score"].idxmin()]
    print()
    print("Worst Observation Night: Night", worst_night["Night"])
    print("Date:", worst_night["Date"])
    print("Score:", worst_night["Score"])
    print()
    cloudiest_night = data.loc[data["CloudCover"].idxmax()]
    print("Cloudiest Night: Night", cloudiest_night["Night"])
    print("Cloud Cover:", cloudiest_night["CloudCover"])
    print()
    brightest_moon = data.loc[data["MoonBrightness"].idxmax()]
    print("Brightest Moon Night: Night", brightest_moon["Night"])
    print("Moon Brightness:", brightest_moon["MoonBrightness"])
    print()
    average_score = data["Score"].mean()
    print("Average Observation Score:", round(average_score, 2))
    good = 0
    for score in data["Score"]:
        if score >= 85:
            excellent += 1
        elif score >= 65:
            good += 1
        elif score >= 40:
            average += 1
        else:
            poor += 1
    print("Excellent Nights:", excellent)
    print("Good Nights:", good)
    print("Average Nights:", average)
    print("Poor Nights:", poor)
    excellent_percent = (excellent / len(data)) * 100
    good_percent = (good / len(data)) * 100
    average_percent = (average / len(data)) * 100
    poor_percent = (poor / len(data)) * 100
    print()
    print("Observation Quality Breakdown")
    print("Excellent:", round(excellent_percent, 1), "%")
    print("Good:", round(good_percent, 1), "%")
    print("Average:", round(average_percent, 1), "%")
    print("Poor:", round(poor_percent, 1), "%")
    quality_counts = {
    "Excellent": excellent,
    "Good": good,
    "Average": average,
    "Poor": poor}
    most_common_quality = max(quality_counts, key=quality_counts.get)
    print("Most Common Observation Quality:", most_common_quality)

    monthly_scores = data.groupby("Month", observed=True)["Score"].mean()
    print()
    print("=== Monthly Statistics ===")
    print()
    print("Monthly Average Scores:")
    print(monthly_scores.round(2))
    best_month = monthly_scores.idxmax()
    best_month_score = monthly_scores.max()

    print()
    print("Best Month:", best_month)
    print("Average Score:", round(best_month_score, 2))

    worst_month = monthly_scores.idxmin()
    worst_month_score = monthly_scores.min()

    print()
    print("Worst Month:", worst_month)
    print("Average Score:", round(worst_month_score, 2))

    monthly_observations = data.groupby("Month", observed=True).size()

    print()
    print("Observations Per Month:")
    print(monthly_observations)
    best_environment = data.loc[data["Score"].idxmax()]
    print()
    print("Best Environmental Conditions:")
    print("Night:", best_environment["Night"])
    print("Date:", best_environment["Date"])
    print("Cloud Cover:", best_environment["CloudCover"], "%")
    print("Moon Brightness:", best_environment["MoonBrightness"], "%")
    print("Score:", best_environment["Score"])

display_statistics(data)

def create_line_graph(data, y_data, y_label, title, filename):
    plt.figure()
    plt.plot( data["Night"], y_data, marker="o")
    plt.xlabel("Observation Nights")
    plt.ylabel(y_label)
    plt.title(title)
    plt.grid(True)
    plt.savefig(filename)

create_line_graph(data, data["Score"], "Observation Score", "StarSight Observation Scores", "ObsScore_LG.png")
create_line_graph(data, data["CloudCover"], "Cloud Cover (%)", "Cloud Cover Graph", "CldCver_LG.png")
create_line_graph(data, data["MoonBrightness"], "Moon Brightness (%)", "Moon Brightness Graph", "MnBrght_LG.png")
create_line_graph(data, data["Humidity"],"Humidity (%)","Humidity Graph","Humidity_LG.png")
create_line_graph(data, data["BortleScale"],"Bortle Scale","Bortle Scale Graph","Bortle_LG.png")
create_line_graph(data, data["Transparency"],"Transparency (1-5)","Transparency Graph","Transparency_LG.png")

def create_comparison_graph(data):
    plt.figure()
    plt.plot(data["Night"], data["Score"], marker="o",label="Score")

    plt.plot(data["Night"],data["CloudCover"], marker="o",label="Cloud Cover")
    plt.plot(data["Night"],data["Transparency"] * 20,marker="o",label="Transparency (Scaled)")
    plt.plot(data["Night"], data["MoonBrightness"], marker="o", label="Moon Brightness")
    plt.plot(data["Night"], data["BortleScale"] * (100/9), marker="o", label="Bortle Scale (Scaled)")
    plt.plot(data["Night"], data["Humidity"], marker="o", label="Humidity")
    plt.xlabel("Observation Nights")
    plt.ylabel("Value")
    plt.title("StarSight Enviornmental Factors v/s Observation Score")
    plt.legend()
    plt.grid(True)
    plt.savefig("EnvFctr_LG.png")

create_comparison_graph(data)

def create_bar_graph(x_data, y_data, x_label, y_label, title, filename):
    plt.figure()
    plt.bar(x_data, y_data)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)
    plt.grid(True)
    plt.savefig(filename)

create_bar_graph(data["Night"],data["Score"],"Observation Nights","Observation Score",
"StarSight Observation Scores","ObsScore_BG.png")
monthly_scores = data.groupby("Month", observed=True)["Score"].mean()
create_bar_graph(
    monthly_scores.index,
    monthly_scores.values,
    "Month",
    "Average Observation Score",
    "StarSight Monthly Average Observation Scores",
    "Monthly_Avg_BG.png"
)
def create_histogram(x_data, x_label, title, filename):
    plt.figure()
    plt.hist( x_data)
    plt.xlabel(x_label)
    plt.ylabel("Frequency")
    plt.title(title)
    plt.grid(True)
    plt.savefig(filename)

create_histogram(data["Score"],"Score",  "Observation Score Distribution", "ObsScore_HIST.png" )
plt.show()