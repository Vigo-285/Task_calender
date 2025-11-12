import tkinter as tk
import datetime


#creating main window

root = tk.Tk()
root.title("Milestone Monitor")
root.configure(bg="#d8f3dc")
root.geometry("1900x300")


#get today's date
today = datetime.date.today()

#for original day of the year
day_of_year = today.timetuple().tm_yday

print(today)
print(day_of_year)



#progress stages color
progress_stages= ['#b7efc5', '#6ede8a', '#25a244', '#1a7431', '#04471c']

#months names
months= ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']

#list to hold buttons
buttons=[]

#fun to create a row of buttons for a week
def create_row(week):
    for i in range(0, 12):
        month= tk.Label(root, text=months[i], font= ('helvetica', 10), bg='yellow'  )
        month.grid(row=0, column=(1+i)*4, padx= 1, pady= 1 )


#creating button for each days of the week 
    for i in range(1, 8):
        color_button =tk.Button(root, background="gray", height=0, width=1)
        color_button.bind("<Button-1>", change_button_color)
        color_button.grid(row=i, column=week, padx=4, pady= 2 )
        buttons.append(color_button)

#fun to change the color of button
def change_button_color(event):
    button = event.widget
    bg_color = button.cget('background')

    for index, item in enumerate(progress_stages):

        if bg_color == item and index < 4:
            button.configure(bg = progress_stages[index+1])
            break
        
        if bg_color not in progress_stages:
            button.configure(bg = progress_stages[0])


def save_buttons():
    with open('buttons_data.txt','w') as file:
        for button in buttons :
            bg_color = button.cget('background')
            file.write(bg_color+ '\n')
        root.destroy()    

#function to load button colors from file 
def load_buttons():
    colors = []
    try:
        with open('buttons_data.txt','r') as file:
            for line in file:
                bg_color = line.strip()
                colors.append(bg_color)
            return colors
    except FileNotFoundError:
        pass #do nothing if the file not found
    return colors

edit = False

#function to toggle edit mode
def Button_edit_on_off():
    global edit
    button_index = 0
    if not edit:
        for b in buttons:
            if button_index == day_of_year:
                button_index += 1
                bg_color = b.cget('background')
                if bg_color in progress_stages:
                    pass
                else:
                    b.configure(bg='#242522')
            else:
                b.configure(state='disabled')
                b.unbind('<Button-1>')
                button_index +=1
        edit = True 
    else:
        #disable edit mode
        for b in buttons:
            b.configure(state = 'normal')
            b.bind('<Button-1>',change_button_color)
        edit = False


# create rows of buttons
for i in range(1, 52):
    create_row(i)


#load existing button colors from file
existing_colors = load_buttons()

#apply existing colors to buttons
for button, colors in zip(buttons, existing_colors):
    button.configure(bg=colors)

#toggle edit button
Button_edit_on_off()

lable_less = tk.Label(root, text='less',font=('helvetica', 12), bg="#d8f3dc" )
lable_less.grid(row=10, column=0, padx=2, pady= 2)

for index, stage_color in enumerate(progress_stages):
    example_color = tk.Button(root, state='disabled',background= stage_color, width=1, height=0 )
    example_color.grid(row=10, column=index+1, padx=2, pady= 2)    

#button to exit and save
exit_button = tk.Button(root, command = save_buttons, text= 'exit and save',background="red")
exit_button.grid(row=9, column=54, pady= 2)

#button for edit mode
edit_button = tk.Button(root, command = Button_edit_on_off, text = 'edit', background='red')
edit_button.grid(row = 9, column = 53, padx=6, pady=2)



#this run the application
root.mainloop()