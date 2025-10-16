import tkinter as tk
import requests
import time
import threading
from PIL import Image, ImageTk, ImageSequence
from io import BytesIO

gif_label = None
def getWeather():
    label1.config(text="Loading...")
    # label2.config(text="")
    canvas.update()
    city = textField.get()
    label2.config(text="")
    api = "https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=06c921750b9a82d8f5d1294e1586276f"
    
    json_data = requests.get(api).json()                #data we got from api 
    if json_data.get("cod") != 200:
      label1.config(text="NO SUCH PLACE")
      showinggif('C:\\Users\\LENOVO\\Desktop\\weatherapp for app\\images\\obama-really-g30kik5tslgzzfw6.gif',150,160)
      
      return
      
    condition = json_data['weather'][0]['main']
    temp = int(json_data['main']['temp'] - 273.15)
    min_temp = int(json_data['main']['temp_min'] - 273.15)
    max_temp = int(json_data['main']['temp_max'] - 273.15)
    pressure = json_data['main']['pressure']
    humidity = json_data['main']['humidity']
    wind = json_data['wind']['speed']
    sunrise = time.strftime('%I:%M:%S', time.gmtime(json_data['sys']['sunrise'] - 21600))
    sunset = time.strftime('%I:%M:%S', time.gmtime(json_data['sys']['sunset'] - 21600))

    final_info = f"{condition}\n{temp}°C"
    final_data = (
        f"\nMin Temp: {min_temp}°C\n"
        f"Max Temp: {max_temp}°C\n"
        f"Pressure: {pressure} hPa\n"
        f"Humidity: {humidity}\n"
        f"Wind Speed: {wind} m/s\n"
        f"Sunrise: {sunrise}\n"
        f"Sunset: {sunset}"
    )
    label1.config(text = final_info)
    label2.config(text = final_data)
    if condition == "Clear":
        showinggif("C:\\Users\\LENOVO\\Desktop\\weatherapp for app\\images\\sun-15710_256.gif",150,150)
    elif condition == "Clouds":
        showinggif("C:\\Users\\LENOVO\\Desktop\\weatherapp for app\\images\\cloud.gif",150,150)

def getWeatherThread(event=None):
    threading.Thread(target=getWeather).start()                 #Wrap the function in a thread when triggered



def showinggif(url, width, height, side=None):
    global gif_label

    # Remove previous GIF if it exists
    if gif_label is not None:
        gif_label.destroy()
        gif_label = None

    try:
        img = Image.open(url)
        # Resize each frame
        frames = [
            ImageTk.PhotoImage(frame.copy().resize((width, height)))
            for frame in ImageSequence.Iterator(img)
        ]

        # Create new label and store globally
        gif_label = tk.Label(canvas)
        if side:
            gif_label.pack(pady=10, side=side)
        else:
            gif_label.pack(pady=10)

        # Animation function
        def animate(index=0):
            gif_label.config(image=frames[index])
            gif_label.image = frames[index]  # prevent garbage collection
            canvas.after(100, animate, (index + 1) % len(frames))

        animate()

    except Exception as e:
        print("Could not load GIF:", e)


canvas = tk.Tk()
canvas.geometry("600x500")
canvas.title("Weather App")
f = ("poppins", 12, "bold")
t = ("poppins", 20, "bold")

prompt_label = tk.Label(canvas, text="Enter City Name 🏙️", font=("poppins", 15, "bold"))
prompt_label.pack(pady=(20, 0))

textField = tk.Entry(canvas, justify='center', width = 20, font = t)
textField.pack(pady = 20)
textField.focus()
textField.bind('<Return>', getWeatherThread)
label1 = tk.Label(canvas, font=t)
label1.pack()
label2 = tk.Label(canvas, font=f)
label2.pack()
canvas.mainloop()
