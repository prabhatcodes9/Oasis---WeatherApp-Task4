from tkinter import *
from tkinter import ttk
import requests

def data_get():
    city = city_name.get()
    API_KEY = "71e5fbc43d07b7a863b51ecc60b8dae9"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()
    w_label1.config(text=data['weather'][0]['main'])
    wb_label1.config(text=data['weather'][0]['description'])
    temp_label1.config(text=f"{data['main']['temp']} °C")
    per_label1.config(text=f"{data['main']['pressure']} hPa")


win = Tk()
win.title("Weather App")
win.logo = PhotoImage(file="cloud-sun.png")
win.iconphoto(False, win.logo)
win.config(bg="#87CEEB")
win.geometry("500x500")

name_label = Label(win, text="Weather App", font=("Arial", 40, "bold"), bg="#87CEEB", fg="black")
name_label.pack(padx=10, pady=20)

# List of Indian States and Union Territories

list_name = [
    # States (28)
    "Andhra Pradesh",
    "Arunachal Pradesh",
    "Assam",
    "Bihar",
    "Chhattisgarh",
    "Goa",
    "Gujarat",
    "Haryana",
    "Himachal Pradesh",
    "Jharkhand",
    "Karnataka",
    "Kerala",
    "Madhya Pradesh",
    "Maharashtra",
    "Manipur",
    "Meghalaya",
    "Mizoram",
    "Nagaland",
    "Odisha",
    "Punjab",
    "Rajasthan",
    "Sikkim",
    "Tamil Nadu",
    "Telangana",
    "Tripura",
    "Uttar Pradesh",
    "Uttarakhand",
    "West Bengal",

    # Union Territories (8)
    "Andaman and Nicobar Islands",
    "Chandigarh",
    "Dadra and Nagar Haveli and Daman and Diu",
    "Delhi",
    "Jammu and Kashmir",
    "Ladakh",
    "Lakshadweep",
    "Puducherry"
]
states_cities = {
    "Andhra Pradesh": ["Visakhapatnam", "Vijayawada", "Guntur", "Nellore", "Kurnool"],
    "Arunachal Pradesh": ["Itanagar", "Tawang", "Naharlagun", "Ziro"],
    "Assam": ["Guwahati", "Silchar", "Dibrugarh", "Jorhat", "Tezpur"],
    "Bihar": ["Patna", "Gaya", "Bhagalpur", "Muzaffarpur", "Darbhanga"],
    "Chhattisgarh": ["Raipur", "Bilaspur", "Korba", "Durg", "Rajnandgaon"],
    "Goa": ["Panaji", "Margao", "Vasco da Gama", "Mapusa"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Bhavnagar"],
    "Haryana": ["Gurugram", "Faridabad", "Panipat", "Ambala", "Hisar"],
    "Himachal Pradesh": ["Shimla", "Dharamshala", "Mandi", "Solan", "Kangra"],
    "Jharkhand": ["Ranchi", "Jamshedpur", "Dhanbad", "Bokaro", "Hazaribagh"],
    "Karnataka": ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru", "Belagavi"],
    "Kerala": ["Thiruvananthapuram", "Kochi", "Kozhikode", "Thrissur", "Kollam"],
    "Madhya Pradesh": ["Bhopal", "Indore", "Gwalior", "Jabalpur", "Ujjain"],
    "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Nashik", "Aurangabad"],
    "Manipur": ["Imphal", "Thoubal", "Bishnupur", "Ukhrul"],
    "Meghalaya": ["Shillong", "Tura", "Jowai"],
    "Mizoram": ["Aizawl", "Lunglei", "Serchhip"],
    "Nagaland": ["Kohima", "Dimapur", "Mokokchung", "Tuensang"],
    "Odisha": ["Bhubaneswar", "Cuttack", "Rourkela", "Puri", "Sambalpur"],
    "Punjab": ["Chandigarh", "Amritsar", "Ludhiana", "Jalandhar", "Patiala"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Kota", "Ajmer"],
    "Sikkim": ["Gangtok", "Namchi", "Geyzing", "Mangan"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Tiruchirappalli", "Salem"],
    "Telangana": ["Hyderabad", "Warangal", "Nizamabad", "Karimnagar"],
    "Tripura": ["Agartala", "Udaipur", "Dharmanagar"],
    "Uttar Pradesh": ["Lucknow", "Kanpur", "Noida", "Varanasi", "Agra", "Ghaziabad"],
    "Uttarakhand": ["Dehradun", "Haridwar", "Nainital", "Rishikesh", "Haldwani"],
    "West Bengal": ["Kolkata", "Howrah", "Durgapur", "Siliguri", "Asansol"],

    # Union Territories
    "Delhi": ["New Delhi", "Dwarka", "Rohini", "Saket", "Karol Bagh"],
    "Jammu and Kashmir": ["Srinagar", "Jammu", "Anantnag", "Baramulla"],
    "Ladakh": ["Leh", "Kargil"],
    "Puducherry": ["Puducherry", "Karaikal", "Mahe", "Yanam"],
    "Chandigarh": ["Chandigarh"],
    "Lakshadweep": ["Kavaratti"],
    "Andaman and Nicobar Islands": ["Port Blair", "Havelock", "Car Nicobar"],
    "Dadra and Nagar Haveli and Daman and Diu": ["Daman", "Diu", "Silvassa"]
}
com = ttk.Combobox(win, width=27, values=list_name, font=("Arial", 15))
com.set("Select State")

def clear_placeholder(event):
    if com.get() == "Select State":
        com.set("")
com.bind('<FocusIn>', clear_placeholder)
com.place(x=120, y=100)

original_list = list_name.copy()
def filter_states(event):
    typed_text = com.get()
    if typed_text == ""or typed_text == "Select State":
        com['values'] = original_list
        return
    filtered_list = []
    for item in original_list:
        if typed_text.lower() in item.lower():
            filtered_list.append(item)
    com['values'] = filtered_list
    com.event_generate('<Down>')
com.bind('<KeyRelease>', filter_states)

# List of Cities (Sample)
city_name = StringVar()
city_com = ttk.Combobox(win, width=27, values=[], font=("Arial", 15), textvariable=city_name)
city_com.set("Select City")
city_com.cities_list = []

def clear_city_placeholder(event):
    if city_com.get() == "Select City":
        city_com.set("")
city_com.bind('<FocusIn>', clear_city_placeholder)
city_com.place(x=120, y=150)

def filter_cities(event):
    typed_text = city_com.get()
    all_cities = city_com.cities_list
    if typed_text == "" or typed_text == "Select City":
        city_com['values'] = all_cities
        return
    filtered_list = [c for c in all_cities if typed_text.lower() in c.lower()]
    city_com['values'] = filtered_list
    city_com.event_generate('<Down>')
city_com.bind('<KeyRelease>', filter_cities)

def update_cities(event):
    selected_state = com.get()
    cities = states_cities.get(selected_state, [])
    city_com.cities_list = cities
    city_com['values'] = cities
    city_com.set("Select City")
com.bind('<<ComboboxSelected>>', update_cities)

w_label = Label(win, text="Weather Climate : ", font=("Arial", 16), bg="#87CEEB", fg="black")
w_label.place(x=80, y=300)

w_label1 = Label(win, text="", font=("Arial", 16), bg="#87CEEB", fg="black")
w_label1.place(x=280, y=300)

wb_label = Label(win, text="Weather Description : ", font=("Arial", 16), bg="#87CEEB", fg="black")
wb_label.place(x=80, y=330)

wb_label1 = Label(win, text="", font=("Arial", 16), bg="#87CEEB", fg="black")
wb_label1.place(x=280, y=330)

temp_label = Label(win, text="Temperature : ", font=("Arial", 16), bg="#87CEEB", fg="black")
temp_label.place(x=80, y=360)

temp_label1 = Label(win, text="", font=("Arial", 16), bg="#87CEEB", fg="black")
temp_label1.place(x=280, y=360)

per_label = Label(win, text="Pressure : ", font=("Arial", 16), bg="#87CEEB", fg="black")
per_label.place(x=80, y=390)

per_label1 = Label(win, text="", font=("Arial", 16), bg="#87CEEB", fg="black")
per_label1.place(x=280, y=390)

done_button = Button(win, text="Fetch", font=("Arial", 15, "bold"), bg="#FFA500", width=10, command=data_get)
done_button.place(x=200, y=200)

win.mainloop()